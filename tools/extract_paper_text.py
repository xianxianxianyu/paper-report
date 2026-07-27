from __future__ import annotations

import json
import re
import sys
from pathlib import Path

from pypdf import PdfReader


ROOT = Path(__file__).resolve().parents[1]
OUT_DIR = ROOT / "state" / "pdf-text"


def clean(text: str) -> str:
    text = text.replace("\x00", " ")
    text = re.sub(r"[ \t]+", " ", text)
    text = re.sub(r"\n{3,}", "\n\n", text)
    return text.strip()


def extract(arxiv_id: str) -> dict:
    pdf = ROOT / "papers" / arxiv_id / "paper.pdf"
    reader = PdfReader(str(pdf))
    pages = []
    for index, page in enumerate(reader.pages, start=1):
        text = clean(page.extract_text() or "")
        captions = [
            line.strip()
            for line in text.splitlines()
            if re.match(r"^(Figure|Fig\.|Table)\s*\d+", line.strip(), re.I)
        ]
        pages.append({"page": index, "text": text, "captions": captions})
    return {"arxiv_id": arxiv_id, "page_count": len(pages), "pages": pages}


def main(ids: list[str]) -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    for arxiv_id in ids:
        data = extract(arxiv_id)
        path = OUT_DIR / f"{arxiv_id}.json"
        path.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
        caption_count = sum(len(page["captions"]) for page in data["pages"])
        print(f"{arxiv_id}: {data['page_count']} pages, {caption_count} caption lines")


if __name__ == "__main__":
    main(sys.argv[1:])
