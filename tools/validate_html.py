from __future__ import annotations

import sys
from pathlib import Path

from lxml import html


def validate(path: Path) -> bool:
    doc = html.fromstring(path.read_text(encoding="utf-8"))
    refs = doc.xpath("//@src | //@href")
    local = [
        ref
        for ref in refs
        if not ref.startswith(("http://", "https://", "#", "mailto:"))
    ]
    broken = [
        ref
        for ref in local
        if not (path.parent / ref.split("#", 1)[0]).resolve().exists()
    ]
    scripts = doc.xpath("//script")
    remote_assets = [
        ref
        for ref in doc.xpath(
            "//script/@src | //img/@src | //source/@src | "
            "//link[contains(concat(' ', normalize-space(@rel), ' '), ' stylesheet ')]/@href"
        )
        if ref.startswith(("http://", "https://", "//"))
    ]
    print(
        f"{path}: title={doc.xpath('string(//title)')!r}, "
        f"h2={len(doc.xpath('//h2'))}, images={len(doc.xpath('//img'))}, "
        f"body_chars={len(''.join(doc.xpath('//body//text()')))}, "
        f"scripts={len(scripts)}, remote_assets={remote_assets}, broken={broken}"
    )
    return not broken and not scripts and not remote_assets


if __name__ == "__main__":
    ok = all(validate(Path(arg)) for arg in sys.argv[1:])
    raise SystemExit(0 if ok else 1)
