from __future__ import annotations

import argparse
import json
import re
from pathlib import Path

from lxml import html


def clean_text(node) -> str:
    return " ".join(node.text_content().split())


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("cache")
    parser.add_argument("pages", nargs="+")
    parser.add_argument("--output")
    args = parser.parse_args()

    cache = json.loads(Path(args.cache).read_text(encoding="utf-8"))
    known = {
        record.get("arxiv_id")
        for record in cache.get("records", {}).values()
        if record.get("arxiv_id")
    }
    records: dict[str, dict] = {}

    for value in args.pages:
        path = Path(value)
        tree = html.fromstring(path.read_bytes())
        heading = tree.xpath(
            "string(//h3[contains(normalize-space(.), 'Showing new listings for')][1])"
        )
        listing_date = heading.replace("Showing new listings for", "").strip()
        dts = tree.xpath("//dl/dt")
        dds = tree.xpath("//dl/dd")
        for dt, dd in zip(dts, dds, strict=False):
            hrefs = dt.xpath(".//a[starts-with(@href, '/abs/')]/@href")
            if not hrefs:
                continue
            match = re.search(r"(\d{4}\.\d{5})", hrefs[0])
            if not match:
                continue
            arxiv_id = match.group(1)
            if arxiv_id in known:
                continue
            title_nodes = dd.xpath(".//div[contains(@class, 'list-title')]")
            author_nodes = dd.xpath(".//div[contains(@class, 'list-authors')]")
            abstract_nodes = dd.xpath(".//p[contains(@class, 'mathjax')]")
            subjects_nodes = dd.xpath(".//div[contains(@class, 'list-subjects')]")
            title = clean_text(title_nodes[0]).removeprefix("Title:").strip() if title_nodes else ""
            authors = [
                clean_text(node) for node in (author_nodes[0].xpath(".//a") if author_nodes else [])
            ]
            abstract = clean_text(abstract_nodes[0]) if abstract_nodes else ""
            subjects = clean_text(subjects_nodes[0]).removeprefix("Subjects:").strip() if subjects_nodes else ""
            record = records.setdefault(
                arxiv_id,
                {
                    "arxiv_id": arxiv_id,
                    "title": title,
                    "authors": authors,
                    "abstract": abstract,
                    "subjects": subjects,
                    "listing_date": listing_date,
                    "categories": [],
                },
            )
            category = path.name.removeprefix(".").removesuffix("-new.html")
            if category not in record["categories"]:
                record["categories"].append(category)

    payload = {
        "known_count": len(known),
        "new_count": len(records),
        "records": sorted(records.values(), key=lambda item: item["arxiv_id"]),
    }
    value = json.dumps(payload, ensure_ascii=False, indent=2)
    if args.output:
        Path(args.output).write_text(value + "\n", encoding="utf-8")
    else:
        print(value)


if __name__ == "__main__":
    main()
