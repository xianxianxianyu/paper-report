from __future__ import annotations

import argparse
import json
from pathlib import Path

from lxml import html
from PIL import Image
from pypdf import PdfReader


ROOT = Path(__file__).resolve().parents[1]
REQUIRED_SCOPE_FIELDS = {
    "state",
    "architecture_relevance_score",
    "quality_score",
    "eligibility_class",
    "workbench_subsystems",
    "failure_modes",
    "exclusion_reason",
    "evaluated_at",
    "published_at",
    "report_path",
    "run_id",
    "queued_at",
}


def read_json(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def main(manifest_path: Path, final: bool) -> None:
    manifest = read_json(manifest_path)
    scope = manifest["active_scope"]
    run_id = manifest["run_id"]
    selected = manifest["selected_ids"]
    cache = read_json(ROOT / "state/paper-cache.json")
    assert cache["schema_version"] >= 2 and cache["active_scope"] == scope
    records = cache["records"]

    titles: set[str] = set()
    dois: set[str] = set()
    counts: dict[str, int] = {}
    for canonical_id, record in records.items():
        decision = record.get("scope_decisions", {}).get(scope)
        assert decision is not None, f"missing scope decision: {canonical_id}"
        assert REQUIRED_SCOPE_FIELDS <= decision.keys(), f"incomplete scope decision: {canonical_id}"
        counts[decision["state"]] = counts.get(decision["state"], 0) + 1
        title = record["normalized_title"]
        assert title not in titles, f"duplicate normalized title: {title}"
        titles.add(title)
        if record.get("doi"):
            doi = record["doi"].lower()
            assert doi not in dois, f"duplicate DOI: {doi}"
            dois.add(doi)

    expected_state = "published" if final else "queued"
    admissions: dict[str, int] = {}
    for canonical_id in selected:
        record = records[canonical_id]
        decision = record["scope_decisions"][scope]
        assert decision["state"] == expected_state, (canonical_id, decision["state"])
        assert decision["architecture_relevance_score"] >= 75
        assert decision["quality_score"] >= 70
        admission = decision["eligibility_class"]
        assert admission in {"A", "B"}
        admissions[admission] = admissions.get(admission, 0) + 1
        pdf_path = ROOT / record["local_pdf_path"]
        pages = len(PdfReader(pdf_path).pages)
        assert pages > 0
        print(f"PDF {canonical_id}: {pages} pages")
    assert admissions == manifest["run_log"]["admission_counts"]

    report_path = ROOT / manifest["report_path"]
    report = html.fromstring(report_path.read_text(encoding="utf-8"))
    assert len(report.xpath("//article[contains(@class,'paper')]")) == len(selected)
    assert not report.xpath("//script")
    assert not [
        source
        for source in report.xpath("//img/@src")
        if source.startswith(("http:", "https:", "//"))
    ]
    labels = {
        text.strip()
        for text in report.xpath("//div[contains(@class,'mapping')]//dt/text()")
    }
    assert {
        "对应子系统",
        "具体故障",
        "架构原则",
        "实现建议",
        "验证测试 / 不变量",
    } <= labels
    for source in report.xpath("//img/@src"):
        image_path = (report_path.parent / source).resolve()
        assert image_path.exists(), source
        with Image.open(image_path) as image:
            assert image.width >= 1000 and image.height >= 1000
            print(f"IMAGE {image_path.relative_to(ROOT)}: {image.width}x{image.height}")

    index = html.fromstring((ROOT / "index.html").read_text(encoding="utf-8"))
    report_link = str(Path(manifest["report_path"])).replace("\\", "/")
    assert index.xpath(f"//a[@href='{report_link}']")

    if final:
        assert not any(
            record.get("scope_decisions", {}).get(scope, {}).get("state") == "queued"
            and record.get("scope_decisions", {}).get(scope, {}).get("run_id") == run_id
            for record in records.values()
        )
        seen = read_json(ROOT / "state/seen-papers.json")
        assert all(canonical_id in seen for canonical_id in selected)
        logs = [
            json.loads(line)
            for line in (ROOT / "state/run-log.jsonl").read_text(encoding="utf-8").splitlines()
            if line.strip()
        ]
        assert sum(entry.get("run_id") == run_id for entry in logs) == 1
    else:
        assert counts.get("queued", 0) >= len(selected)
    print(
        f"OK records={len(records)} counts={counts} admissions={admissions} final={final}"
    )


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("manifest")
    parser.add_argument("--final", action="store_true")
    args = parser.parse_args()
    main(Path(args.manifest), args.final)
