"""Atomically merge compatibility entries into seen-papers.json."""

from __future__ import annotations

import json
import os
import sys
import tempfile
from pathlib import Path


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
        raise SystemExit("usage: seen_papers_cli.py SEEN_PATH")
    path = Path(sys.argv[1])
    with path.open("r", encoding="utf-8") as handle:
        seen = json.load(handle)
    payload = json.load(sys.stdin)
    added = 0
    for key, record in payload.get("records", {}).items():
        if key in seen:
            raise ValueError(f"compatibility key already exists: {key}")
        seen[key] = record
        added += 1
    atomic_write(path, seen)
    print(f"added={added}")
    print(f"records={len(seen)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
