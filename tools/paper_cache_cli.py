"""Atomically merge records into the paper-radar cache.

Reads a JSON object with a ``records`` array from stdin. New records must carry
the complete cache schema; existing records may be updated with partial fields.
"""

from __future__ import annotations

import json
import os
import sys
import tempfile
from datetime import datetime, timezone
from pathlib import Path


REQUIRED = {
    "canonical_id",
    "normalized_title",
    "title",
    "authors",
    "affiliations",
    "arxiv_id",
    "arxiv_version",
    "doi",
    "openreview_id",
    "venue_id",
    "source_type",
    "source_urls",
    "pdf_url",
    "first_discovered_at",
    "last_checked_at",
    "paper_date",
    "relevance_tags",
    "relevance_score",
    "quality_score",
    "eligibility_class",
    "eligibility_evidence",
    "state",
    "rejection_reason",
    "failure_reason",
    "published_at",
    "report_path",
    "local_pdf_path",
    "version_history",
}


def atomic_write(path: Path, data: object) -> None:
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
    if len(sys.argv) != 2:
        raise SystemExit("usage: paper_cache_cli.py CACHE_PATH")
    path = Path(sys.argv[1])
    payload = json.load(sys.stdin)
    with path.open("r", encoding="utf-8") as handle:
        cache = json.load(handle)

    records = cache.setdefault("records", {})
    added = 0
    updated = 0
    for incoming in payload.get("records", []):
        canonical_id = incoming.get("canonical_id")
        if not canonical_id:
            raise ValueError("record is missing canonical_id")
        if canonical_id in records:
            records[canonical_id].update(incoming)
            updated += 1
        else:
            missing = REQUIRED.difference(incoming)
            if missing:
                raise ValueError(
                    f"new record {canonical_id} is missing fields: {sorted(missing)}"
                )
            records[canonical_id] = incoming
            added += 1

    cache["updated_at"] = datetime.now(timezone.utc).astimezone().isoformat(
        timespec="seconds"
    )
    atomic_write(path, cache)
    print(f"added={added}")
    print(f"updated={updated}")
    print(f"records={len(records)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
