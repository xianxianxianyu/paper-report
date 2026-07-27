"""Append one validated JSON object to a JSONL run log with fsync."""

from __future__ import annotations

import json
import os
import sys
from pathlib import Path


def main() -> int:
    if len(sys.argv) != 2:
        raise SystemExit("usage: append_run_log.py LOG_PATH")
    path = Path(sys.argv[1])
    payload = json.load(sys.stdin)
    encoded = json.dumps(payload, ensure_ascii=False, separators=(",", ":")) + "\n"
    with path.open("a", encoding="utf-8", newline="\n") as handle:
        handle.write(encoded)
        handle.flush()
        os.fsync(handle.fileno())
    print(f"appended={path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
