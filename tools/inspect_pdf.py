from __future__ import annotations

import argparse
from pathlib import Path

from pypdf import PdfReader


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("pdfs", nargs="+")
    parser.add_argument("--pages", type=int, default=1)
    parser.add_argument("--chars", type=int, default=5000)
    args = parser.parse_args()

    for value in args.pdfs:
        path = Path(value)
        reader = PdfReader(str(path))
        text = "\n".join(
            reader.pages[index].extract_text() or ""
            for index in range(min(args.pages, len(reader.pages)))
        )
        print(f"===== {path.stem} ({len(reader.pages)} pages) =====")
        print(" ".join(text.split())[: args.chars])


if __name__ == "__main__":
    main()
