"""Initialize paper-cache.json from the legacy seen-papers.json state.

The migration is deliberately conservative: fields that were not persisted by
legacy rounds remain empty instead of being reconstructed from guesses.
"""

from __future__ import annotations

import argparse
import json
import os
import re
import tempfile
import unicodedata
from datetime import datetime, timezone
from pathlib import Path


def normalized_title(title: str) -> str:
    text = unicodedata.normalize("NFKC", title).casefold()
    return " ".join(re.findall(r"[\w]+", text, flags=re.UNICODE))


def atomic_json_write(path: Path, data: object) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    fd, temporary_name = tempfile.mkstemp(
        prefix=f".{path.name}.", suffix=".tmp", dir=path.parent
    )
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as handle:
            json.dump(data, handle, ensure_ascii=False, indent=2)
            handle.write("\n")
            handle.flush()
            os.fsync(handle.fileno())
        os.replace(temporary_name, path)
    except Exception:
        try:
            os.unlink(temporary_name)
        except FileNotFoundError:
            pass
        raise


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--seen", type=Path, required=True)
    parser.add_argument("--cache", type=Path, required=True)
    args = parser.parse_args()

    if args.cache.exists():
        print(f"exists={args.cache}")
        return 0

    with args.seen.open("r", encoding="utf-8") as handle:
        legacy = json.load(handle)

    now = datetime.now(timezone.utc).astimezone().isoformat(timespec="seconds")
    records: dict[str, dict[str, object]] = {}
    for arxiv_id, item in legacy.items():
        title = item.get("title", "")
        canonical_id = f"arxiv:{arxiv_id}"
        latest_version = item.get("latest_processed_version")
        first_discovered = item.get("first_seen") or now
        source_urls = [
            f"https://arxiv.org/abs/{arxiv_id}",
            f"https://arxiv.org/pdf/{arxiv_id}",
        ]
        records[canonical_id] = {
            "canonical_id": canonical_id,
            "normalized_title": normalized_title(title),
            "title": title,
            "authors": [],
            "affiliations": [],
            "arxiv_id": arxiv_id,
            "arxiv_version": latest_version,
            "doi": None,
            "openreview_id": None,
            "venue_id": None,
            "source_type": "arxiv",
            "source_urls": source_urls,
            "pdf_url": source_urls[1],
            "first_discovered_at": first_discovered,
            "last_checked_at": now,
            "paper_date": item.get("first_submitted_utc"),
            "relevance_tags": [],
            "relevance_score": None,
            "quality_score": item.get("score"),
            "eligibility_class": "none",
            "eligibility_evidence": [
                {
                    "kind": "legacy_migration",
                    "note": "Legacy published record; structured A/B evidence was not persisted.",
                    "url": item.get("report_path"),
                }
            ],
            "state": "published",
            "rejection_reason": None,
            "failure_reason": None,
            "published_at": first_discovered,
            "report_path": item.get("report_path"),
            "local_pdf_path": item.get("local_path"),
            "version_history": [
                {
                    "version": version,
                    "checked_at": now,
                    "source": "seen-papers.json",
                }
                for version in item.get("processed_versions", [])
            ],
        }

    cache = {
        "schema_version": 1,
        "created_at": now,
        "updated_at": now,
        "migration": {
            "source": "state/seen-papers.json",
            "migrated_at": now,
            "published_records": len(records),
            "note": "Unknown legacy fields were preserved as empty values rather than inferred.",
        },
        "records": records,
    }
    atomic_json_write(args.cache, cache)
    print(f"created={args.cache}")
    print(f"records={len(records)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
