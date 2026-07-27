"""Atomically stage or finalize one architecture-radar round manifest."""

from __future__ import annotations

import argparse
import json
import os
import tempfile
from datetime import datetime, timedelta
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
STATE = ROOT / "state"


def read_json(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def atomic_json(path: Path, value: object) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    fd, temporary_name = tempfile.mkstemp(
        prefix=f".{path.name}.", suffix=".tmp", dir=path.parent
    )
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as handle:
            json.dump(value, handle, ensure_ascii=False, indent=2)
            handle.write("\n")
            handle.flush()
            os.fsync(handle.fileno())
        os.replace(temporary_name, path)
    except Exception:
        Path(temporary_name).unlink(missing_ok=True)
        raise


def parse_time(value: str) -> datetime:
    return datetime.fromisoformat(value)


def recover_stale_queued(cache: dict, scope: str, now: datetime) -> list[str]:
    recovered: list[str] = []
    cutoff = now - timedelta(hours=4)
    for canonical_id, record in cache.get("records", {}).items():
        decision = record.get("scope_decisions", {}).get(scope)
        if not decision or decision.get("state") != "queued":
            continue
        queued_at = decision.get("queued_at")
        if queued_at and parse_time(queued_at) > cutoff:
            continue
        decision.update({"state": "eligible", "run_id": None, "queued_at": None})
        record["state"] = "eligible"
        recovered.append(canonical_id)
    return recovered


def prepare(manifest: dict) -> None:
    scope = manifest["active_scope"]
    run_time = manifest["run_time"]
    run_id = manifest["run_id"]
    cache_path = STATE / "paper-cache.json"
    cache = read_json(cache_path)
    recovered = recover_stale_queued(cache, scope, parse_time(run_time))
    records = cache.setdefault("records", {})

    for incoming in manifest.get("records", []):
        canonical_id = incoming["canonical_id"]
        records[canonical_id] = incoming

    for canonical_id, update in manifest.get("record_updates", {}).items():
        record = records[canonical_id]
        decision_update = update.pop("scope_decision", None)
        record.update(update)
        if decision_update:
            record.setdefault("scope_decisions", {}).setdefault(scope, {}).update(decision_update)

    for canonical_id in manifest["selected_ids"]:
        record = records[canonical_id]
        decision = record["scope_decisions"][scope]
        record["state"] = "queued"
        decision.update(
            {
                "state": "queued",
                "evaluated_at": run_time,
                "published_at": None,
                "report_path": None,
                "run_id": run_id,
                "queued_at": run_time,
            }
        )

    cache.update(
        {
            "schema_version": max(2, cache.get("schema_version", 0)),
            "active_scope": scope,
            "updated_at": run_time,
        }
    )
    atomic_json(cache_path, cache)

    venue_path = STATE / "venue-scan-state.json"
    venue = read_json(venue_path)
    venue.update({"schema_version": max(2, venue.get("schema_version", 0)), "active_scope": scope, "updated_at": run_time})
    venue.setdefault("scope_decisions", {})[scope] = manifest["scan_state"]
    atomic_json(venue_path, venue)
    print(f"prepared run={run_id} records={len(records)} recovered={recovered}")


def finalize(manifest: dict) -> None:
    scope = manifest["active_scope"]
    run_time = manifest["run_time"]
    run_id = manifest["run_id"]
    report_path = manifest["report_path"]
    cache_path = STATE / "paper-cache.json"
    cache = read_json(cache_path)
    records = cache["records"]

    required = [ROOT / report_path, ROOT / "index.html"]
    required.extend(ROOT / records[canonical_id]["local_pdf_path"] for canonical_id in manifest["selected_ids"])
    missing = [str(path.relative_to(ROOT)) for path in required if not path.exists()]
    if missing:
        raise SystemExit(f"cannot finalize; missing artifacts: {missing}")

    for canonical_id in manifest["selected_ids"]:
        record = records[canonical_id]
        decision = record["scope_decisions"][scope]
        if decision.get("state") != "queued" or decision.get("run_id") != run_id:
            raise SystemExit(f"cannot finalize {canonical_id}; not queued by {run_id}")
        record.update({"state": "published", "published_at": run_time, "report_path": report_path})
        history = record.setdefault("publication_history", [])
        if not any(
            item.get("scope") == scope and item.get("report_path") == report_path
            for item in history
        ):
            history.append(
                {"scope": scope, "published_at": run_time, "report_path": report_path}
            )
        decision.update(
            {"state": "published", "published_at": run_time, "report_path": report_path}
        )
    cache["updated_at"] = run_time
    atomic_json(cache_path, cache)

    seen_path = STATE / "seen-papers.json"
    seen = read_json(seen_path)
    for canonical_id in manifest["selected_ids"]:
        record = records[canonical_id]
        version = record.get("arxiv_version") or record["version_history"][-1]["version"]
        seen[canonical_id] = {
            "title": record["title"],
            "processed_versions": [version],
            "latest_processed_version": version,
            "first_submitted_utc": record.get("paper_date"),
            "current_version_utc": record.get("paper_date"),
            "first_seen": run_time,
            "score": record["quality_score"],
            "local_path": record["local_pdf_path"],
            "report_path": report_path,
            "doi": record.get("doi"),
            "venue_id": record.get("venue_id"),
            "source_type": record["source_type"],
            "active_scope": scope,
        }
    atomic_json(seen_path, seen)

    log_path = STATE / "run-log.jsonl"
    entries = [
        json.loads(line)
        for line in log_path.read_text(encoding="utf-8").splitlines()
        if line.strip()
    ]
    existing = [entry for entry in entries if entry.get("run_id") == run_id]
    if existing:
        if existing[0].get("report_path") != report_path:
            raise SystemExit(f"conflicting run log already contains {run_id}")
    else:
        entries.append(manifest["run_log"])
    fd, temporary_name = tempfile.mkstemp(prefix=".run-log.", suffix=".tmp", dir=log_path.parent)
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as handle:
            for entry in entries:
                handle.write(json.dumps(entry, ensure_ascii=False, separators=(",", ":")) + "\n")
            handle.flush()
            os.fsync(handle.fileno())
        os.replace(temporary_name, log_path)
    except Exception:
        Path(temporary_name).unlink(missing_ok=True)
        raise
    print(f"finalized run={run_id} seen={len(seen)} log_entries={len(entries)}")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("mode", choices=("prepare", "finalize"))
    parser.add_argument("manifest")
    args = parser.parse_args()
    manifest = read_json(Path(args.manifest))
    prepare(manifest) if args.mode == "prepare" else finalize(manifest)


if __name__ == "__main__":
    main()
