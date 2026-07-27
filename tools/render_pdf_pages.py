from __future__ import annotations

import sys
from pathlib import Path

import pypdfium2 as pdfium


ROOT = Path(__file__).resolve().parents[1]


def render(arxiv_id: str, page_number: int, label: str) -> None:
    pdf_path = ROOT / "papers" / arxiv_id / "paper.pdf"
    out_path = ROOT / "papers" / arxiv_id / "assets" / f"{label}-p{page_number}.webp"
    doc = pdfium.PdfDocument(str(pdf_path))
    page = doc[page_number - 1]
    image = page.render(scale=2.25).to_pil().convert("RGB")
    image.save(out_path, "WEBP", quality=88, method=6)
    print(f"{out_path.relative_to(ROOT)} {image.width}x{image.height} {out_path.stat().st_size}")


def main(args: list[str]) -> None:
    for spec in args:
        arxiv_id, page, label = spec.split(":", 2)
        render(arxiv_id, int(page), label)


if __name__ == "__main__":
    main(sys.argv[1:])
