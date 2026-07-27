from __future__ import annotations

import json
import re
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


def main() -> None:
    arxiv_id = sys.argv[1]
    pattern = re.compile(sys.argv[2], re.I)
    max_chars = int(sys.argv[3]) if len(sys.argv) > 3 else 5000
    max_matches = int(sys.argv[4]) if len(sys.argv) > 4 else 20
    data = json.loads((ROOT / "state" / "pdf-text" / f"{arxiv_id}.json").read_text(encoding="utf-8"))
    matches = 0
    for page in data["pages"]:
        if pattern.search(page["text"]):
            print(f"\n===== PAGE {page['page']} =====\n")
            print(page["text"][:max_chars])
            matches += 1
            if matches >= max_matches:
                break


if __name__ == "__main__":
    main()
