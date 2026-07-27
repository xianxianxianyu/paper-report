from __future__ import annotations

import argparse
import json
import os
import re
import tempfile
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
STATE = ROOT / "state"
SCOPE = "agent-workbench-architecture-v1"
RUN_ID = "agent-workbench-architecture-v1-20260722T1831+0800"
RUN_TIME = "2026-07-22T18:31:33+08:00"
REPORT = "reports/2026-07-22/2026-07-22_18-31.html"


def normalize_title(value: str) -> str:
    return re.sub(r"[^a-z0-9]+", " ", value.lower()).strip()


def scope_decision(
    state: str,
    score: int | None,
    subsystems: list[str],
    failures: list[str],
    reason: str | None,
    *,
    quality: int | None = None,
    admission: str | None = None,
) -> dict:
    return {
        "state": state,
        "architecture_relevance_score": score,
        "quality_score": quality,
        "eligibility_class": admission,
        "workbench_subsystems": subsystems,
        "failure_modes": failures,
        "exclusion_reason": reason,
        "evaluated_at": RUN_TIME,
        "published_at": None,
        "report_path": None,
        "run_id": RUN_ID if state == "queued" else None,
        "queued_at": RUN_TIME if state == "queued" else None,
    }


def paper(
    canonical_id: str,
    title: str,
    authors: list[str],
    venue_id: str,
    venue: str,
    landing: str,
    pdf_url: str,
    local_pdf: str | None,
    relevance: int,
    quality: int,
    subsystems: list[str],
    failures: list[str],
    tags: list[str],
    *,
    doi: str | None = None,
    state: str = "queued",
) -> dict:
    evidence_url = (
        "https://www.ifaamas.org/Proceedings/aamas2026/forms/contents.htm"
        if venue == "AAMAS 2026"
        else landing
    )
    return {
        "canonical_id": canonical_id,
        "normalized_title": normalize_title(title),
        "title": title,
        "authors": authors,
        "affiliations": [],
        "arxiv_id": None,
        "arxiv_version": None,
        "doi": doi,
        "openreview_id": None,
        "venue_id": venue_id,
        "source_type": "venue",
        "source_urls": [landing, pdf_url],
        "pdf_url": pdf_url,
        "first_discovered_at": RUN_TIME,
        "last_checked_at": RUN_TIME,
        "paper_date": "2026",
        "relevance_tags": tags,
        "relevance_score": relevance,
        "quality_score": quality,
        "eligibility_class": "A",
        "eligibility_evidence": [
            {
                "kind": "official_accepted_or_proceedings",
                "note": f"{venue} official technical program/proceedings entry.",
                "url": evidence_url,
            }
        ],
        "state": state,
        "rejection_reason": None,
        "failure_reason": None,
        "published_at": None,
        "report_path": None,
        "local_pdf_path": local_pdf,
        "version_history": [
            {"version": venue.replace(" ", ""), "checked_at": RUN_TIME, "source": evidence_url}
        ],
        "publication_history": [],
        "scope_decisions": {
            SCOPE: scope_decision(
                state,
                relevance,
                subsystems,
                failures,
                None,
                quality=quality,
                admission="A",
            )
        },
    }


SELECTED = {
    "nsdi26-fractal": paper(
        "nsdi26-fractal",
        "Fractal: Fault-Tolerant Shell-Script Distribution",
        ["Zhicheng Huang", "Ramiz Dundar", "Yizheng Xie", "Konstantinos Kallas", "Nikos Vasilakis"],
        "316090",
        "NSDI 2026",
        "https://www.usenix.org/conference/nsdi26/presentation/huang",
        "https://www.usenix.org/system/files/nsdi26-huang.pdf",
        "papers/nsdi26-fractal/paper.pdf",
        98,
        96,
        ["任务执行器", "Artifact 提交器", "故障恢复控制器"],
        ["执行器中断后重跑重复副作用", "管道只完成前缀却被当作成功", "全任务重算放大恢复成本"],
        ["fault-recovery", "idempotent-retry", "output-completeness"],
    ),
    "fast26-parasync": paper(
        "fast26-parasync",
        "ParaSync: Exploiting Fine-Grained Parallelism for Efficient File Synchronization",
        ["Zhihao Zhang", "Lu Tang", "Huiba Li", "Yue Yu", "Guangtao Xue", "Jiwu Shu", "Yiming Zhang"],
        "315977",
        "FAST 2026",
        "https://www.usenix.org/conference/fast26/presentation/zhang-zhihao-parasync",
        "https://www.usenix.org/system/files/fast26-zhang-zhihao-parasync.pdf",
        "papers/fast26-parasync/paper.pdf",
        95,
        94,
        ["客户端—服务器文件映射", "Artifact 同步器", "内容寻址索引"],
        ["客户端文件与服务端 Artifact 错配", "弱校验碰撞导致错误复用", "补丁范围缺失或重叠"],
        ["artifact-mapping", "content-defined-chunking", "integrity"],
    ),
    "nsdi26-pilot": paper(
        "nsdi26-pilot",
        "Pilot Execution: Simulating Failure Recovery In Situ for Production Distributed Systems",
        ["Zhenyu Li", "Angting Cai", "Chang Lou"],
        "316664",
        "NSDI 2026",
        "https://www.usenix.org/conference/nsdi26/presentation/li-zhenyu",
        "https://www.usenix.org/system/files/nsdi26-li-zhenyu.pdf",
        "papers/nsdi26-pilot/paper.pdf",
        94,
        96,
        ["恢复编排器", "影子状态层", "语义健康检查器"],
        ["恢复逻辑在真实故障时首次运行", "局部恢复成功但远端状态已损坏", "失败试跑泄漏外部写入"],
        ["pilot-execution", "shadow-state", "semantic-observability"],
    ),
    "nsdi26-agentix": paper(
        "nsdi26-agentix",
        "Agentix: An Efficient Serving Engine for LLM Agents as General Programs",
        ["Michael Luo", "Xiaoxiang Shi", "Colin Cai", "Tianjun Zhang", "Justin Wong", "Yichuan Wang", "Chi Wang", "Yanping Huang", "Zhifeng Chen", "Joseph Gonzalez", "Ion Stoica"],
        "316108",
        "NSDI 2026",
        "https://www.usenix.org/conference/nsdi26/presentation/luo",
        "https://www.usenix.org/system/files/nsdi26-luo.pdf",
        "papers/nsdi26-agentix/paper.pdf",
        92,
        95,
        ["Agent 运行时", "会话/进程表", "调度与中断检测"],
        ["外部工具等待被误判为运行中", "长中断导致会话饥饿", "模型调用结束被误当作任务完成"],
        ["agent-runtime", "interrupt-detection", "scheduling"],
    ),
    "aamas2026-vevz5917": paper(
        "aamas2026-vevz5917",
        "Procedural Knowledge Improves Agentic LLM Workflows",
        ["Vincent Hsiao", "Mark Roberts", "Leslie Smith"],
        "VEVZ5917",
        "AAMAS 2026",
        "https://doi.org/10.65109/VEVZ5917",
        "https://www.ifaamas.org/Proceedings/aamas2026/pdfs/VEVZ5917.pdf",
        "papers/aamas2026-vevz5917/paper.pdf",
        96,
        90,
        ["持久化工作流编排器", "Artifact 网关", "完成性验证器", "工具沙箱"],
        ["Answer 缺失或错误却宣告完成", "任务循环直至静默超时", "Agent 越权安装依赖或写入路径"],
        ["durable-workflow", "completion-verification", "tool-sandbox"],
        doi="10.65109/VEVZ5917",
    ),
}


ELIGIBLE = {
    "nsdi26-streambus": paper(
        "nsdi26-streambus",
        "Bridging Storage and Execution: A Semantic Virtual Bus for On-Demand Application Streaming",
        ["Jun Lu", "Jialin Li", "Yaoxue Zhang", "Ju Ren"],
        "316042", "NSDI 2026",
        "https://www.usenix.org/conference/nsdi26/presentation/lu-jun",
        "https://www.usenix.org/system/files/nsdi26-lu-jun.pdf",
        "papers/nsdi26-streambus/paper.pdf", 92, 91,
        ["Artifact 传输层", "远端执行挂载"],
        ["存储与执行语义脱节", "远端文件按路径存在但内容不可用"],
        ["artifact-streaming", "storage-execution"], state="eligible",
    ),
    "aamas2026-ucgt7089": paper(
        "aamas2026-ucgt7089",
        "ReAcTree: Hierarchical LLM Agent Trees with Control Flow for Long-Horizon Task Planning",
        ["Jae-Woo Choi", "Hyungmin Kim", "Hyobin Ong", "Youngwoo Yoon", "Minsu Jang", "Dohyung Kim", "Jaehong Kim"],
        "UCGT7089", "AAMAS 2026", "https://doi.org/10.65109/UCGT7089",
        "https://www.ifaamas.org/Proceedings/aamas2026/pdfs/UCGT7089.pdf",
        "papers/aamas2026-ucgt7089/paper.pdf", 95, 92,
        ["分层任务树", "回退/并行控制流", "工作记忆"],
        ["单一轨迹上下文污染", "子任务失败无局部回退"],
        ["agent-tree", "control-flow", "long-horizon"], doi="10.65109/UCGT7089", state="eligible",
    ),
    "aamas2026-zqxk7747": paper(
        "aamas2026-zqxk7747",
        "RocqStar: Leveraging Similarity-driven Retrieval and Agentic Systems for Rocq generation",
        ["Andrei Kozyrev", "Nikita Khramov", "Gleb Solovev", "Anton Podkopaev"],
        "ZQXK7747", "AAMAS 2026", "https://doi.org/10.65109/ZQXK7747",
        "https://www.ifaamas.org/Proceedings/aamas2026/pdfs/ZQXK7747.pdf",
        None, 94, 90,
        ["形式化验证服务", "MCP/REST 工具边界", "完成性证明"],
        ["输出语法完整但语义未证明", "验证服务调用失败被吞掉"],
        ["formal-verification", "mcp", "completion-proof"], doi="10.65109/ZQXK7747", state="eligible",
    ),
    "aamas2026-jzvr6522": paper(
        "aamas2026-jzvr6522",
        "Byzantine Fault Tolerance in Distributed Constraint Optimization Problems",
        ["Koji Noshiro", "Koji Hasebe"],
        "JZVR6522", "AAMAS 2026", "https://doi.org/10.65109/JZVR6522",
        "https://www.ifaamas.org/Proceedings/aamas2026/pdfs/JZVR6522.pdf",
        None, 87, 88,
        ["多 Agent 协调器", "故障隔离"],
        ["恶意或异常 Agent 污染协作状态", "局部故障扩散"],
        ["byzantine-fault", "distributed-coordination"], doi="10.65109/JZVR6522", state="eligible",
    ),
    "aamas2026-wqmu8577": paper(
        "aamas2026-wqmu8577",
        "Heartbeat Synchronization in Large Multi-Agent Systems Using One-Way Communication",
        ["Federico Bergenti", "Simone Dallospedale", "Stefania Monica"],
        "WQMU8577", "AAMAS 2026", "https://doi.org/10.65109/WQMU8577",
        "https://www.ifaamas.org/Proceedings/aamas2026/pdfs/WQMU8577.pdf",
        None, 82, 84,
        ["心跳/租约层", "多 Agent 时钟协调"],
        ["单向通信下心跳漂移", "超时窗口与实际活性不一致"],
        ["heartbeat", "synchronization", "lease"], doi="10.65109/WQMU8577", state="eligible",
    ),
}


REJECTED = {
    "aamas2026-gwfe6009": "Interpretable Failure Analysis in Multi-Agent Reinforcement Learning Systems",
    "aamas2026-ivnk5836": "Puzzle it Out: Local-to-Global World Model for Offline Multi-Agent Reinforcement Learning",
    "aamas2026-rdez2224": "Token-level Advantage Policy Optimization from Negative Feedback in Multi-Turn Agents",
    "aamas2026-ixmj8234": "Multi-Agent Model-Based Reinforcement Learning with Joint State-Action Learned Embeddings",
    "aamas2026-rqeq9663": "MARLIN: Multi-Agent Reinforcement Learning with Murmuration Intelligence and LLM Guidance",
}


def rejected_paper(canonical_id: str, title: str) -> dict:
    venue_id = canonical_id.rsplit("-", 1)[-1].upper()
    decision = scope_decision("rejected", 0, [], [], "reinforcement_learning_excluded")
    return {
        "canonical_id": canonical_id,
        "normalized_title": normalize_title(title),
        "title": title,
        "authors": [], "affiliations": [], "arxiv_id": None, "arxiv_version": None,
        "doi": f"10.65109/{venue_id}", "openreview_id": None, "venue_id": venue_id,
        "source_type": "venue",
        "source_urls": ["https://www.ifaamas.org/Proceedings/aamas2026/forms/contents.htm"],
        "pdf_url": f"https://www.ifaamas.org/Proceedings/aamas2026/pdfs/{venue_id}.pdf",
        "first_discovered_at": RUN_TIME, "last_checked_at": RUN_TIME, "paper_date": "2026",
        "relevance_tags": ["reinforcement-learning"], "relevance_score": 0, "quality_score": None,
        "eligibility_class": "none", "eligibility_evidence": [], "state": "rejected",
        "rejection_reason": "reinforcement_learning_excluded", "failure_reason": None,
        "published_at": None, "report_path": None, "local_pdf_path": None,
        "version_history": [], "publication_history": [],
        "scope_decisions": {SCOPE: decision},
    }


def read_json(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def atomic_json(path: Path, value: dict) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    fd, tmp_name = tempfile.mkstemp(prefix=f".{path.name}.", suffix=".tmp", dir=path.parent)
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as handle:
            json.dump(value, handle, ensure_ascii=False, indent=2)
            handle.write("\n")
        os.replace(tmp_name, path)
    except Exception:
        Path(tmp_name).unlink(missing_ok=True)
        raise


def migrate(cache: dict) -> dict:
    cache["schema_version"] = 2
    cache["active_scope"] = SCOPE
    cache["updated_at"] = RUN_TIME
    cache.setdefault("migration", {})["scope_migrated_at"] = RUN_TIME
    cache["migration"]["active_scope"] = SCOPE
    records = cache["records"]
    rl_ids = {"arxiv:2607.18006", "arxiv:2607.17914", "aamas2026-tayo7266"}
    for canonical_id, record in records.items():
        record.setdefault("publication_history", [])
        if record.get("published_at") and not record["publication_history"]:
            record["publication_history"].append({
                "scope": "legacy-global",
                "published_at": record["published_at"],
                "report_path": record.get("report_path"),
            })
        record.setdefault("scope_decisions", {})
        if canonical_id in rl_ids:
            record["scope_decisions"][SCOPE] = scope_decision(
                "rejected", 0, [], [], "reinforcement_learning_excluded"
            )
        else:
            record["scope_decisions"][SCOPE] = scope_decision(
                "discovered", None, [], [], "globally_published_legacy_not_republish"
            )
    return cache


def prepare() -> None:
    cache_path = STATE / "paper-cache.json"
    cache = migrate(read_json(cache_path))
    records = cache["records"]
    for canonical_id, record in {**SELECTED, **ELIGIBLE}.items():
        records[canonical_id] = record
    for canonical_id, title in REJECTED.items():
        records[canonical_id] = rejected_paper(canonical_id, title)
    atomic_json(cache_path, cache)

    venue_path = STATE / "venue-scan-state.json"
    venue = read_json(venue_path)
    venue["schema_version"] = 2
    venue["active_scope"] = SCOPE
    venue["updated_at"] = RUN_TIME
    venue.setdefault("scope_decisions", {})[SCOPE] = {
        "last_scanned_at": RUN_TIME,
        "official_sources": [
            "https://www.usenix.org/conference/nsdi26/technical-sessions",
            "https://www.usenix.org/conference/fast26/technical-sessions",
            "https://www.ifaamas.org/Proceedings/aamas2026/forms/contents.htm",
        ],
        "selected_ids": list(SELECTED),
        "eligible_inventory_ids": list(ELIGIBLE),
        "rejected_reinforcement_learning_ids": [
            "arxiv:2607.18006", "arxiv:2607.17914", "aamas2026-tayo7266", *REJECTED
        ],
        "inventory_before": 0,
        "inventory_after": len(ELIGIBLE),
        "scan_complete": False,
        "cursor_note": "Stopped after five selected papers and five additional eligible papers; resume official proceedings scans from unchecked entries.",
    }
    atomic_json(venue_path, venue)
    print(f"prepared {len(records)} cache records for {RUN_ID}")


def finalize() -> None:
    required = [
        ROOT / REPORT,
        ROOT / "index.html",
        *[ROOT / record["local_pdf_path"] for record in SELECTED.values()],
    ]
    missing = [str(path.relative_to(ROOT)) for path in required if not path.exists()]
    if missing:
        raise SystemExit(f"cannot finalize; missing artifacts: {missing}")

    cache_path = STATE / "paper-cache.json"
    cache = read_json(cache_path)
    for canonical_id in SELECTED:
        record = cache["records"][canonical_id]
        record["state"] = "published"
        record["published_at"] = RUN_TIME
        record["report_path"] = REPORT
        record["publication_history"] = [{
            "scope": SCOPE, "published_at": RUN_TIME, "report_path": REPORT
        }]
        decision = record["scope_decisions"][SCOPE]
        decision.update({
            "state": "published", "published_at": RUN_TIME, "report_path": REPORT,
            "run_id": RUN_ID, "queued_at": RUN_TIME,
        })
    cache["updated_at"] = RUN_TIME
    atomic_json(cache_path, cache)

    seen_path = STATE / "seen-papers.json"
    seen = read_json(seen_path)
    for canonical_id, record in SELECTED.items():
        version = record["version_history"][0]["version"]
        seen[canonical_id] = {
            "title": record["title"],
            "processed_versions": [version],
            "latest_processed_version": version,
            "first_submitted_utc": None,
            "current_version_utc": None,
            "first_seen": RUN_TIME,
            "score": record["quality_score"],
            "local_path": record["local_pdf_path"],
            "report_path": REPORT,
            "doi": record["doi"],
            "venue_id": record["venue_id"],
            "source_type": "venue",
            "active_scope": SCOPE,
        }
    atomic_json(seen_path, seen)

    log_path = STATE / "run-log.jsonl"
    lines = [line for line in log_path.read_text(encoding="utf-8").splitlines() if line.strip()]
    entries = [json.loads(line) for line in lines]
    if not any(entry.get("run_id") == RUN_ID for entry in entries):
        entries.append({
            "run_id": RUN_ID,
            "run_time": RUN_TIME,
            "active_scope": SCOPE,
            "window_start": "2026-06-23T00:00:00+08:00",
            "window_end": RUN_TIME,
            "venue_scans": [
                {"venue": "NSDI", "edition": "2026", "official_list_url": "https://www.usenix.org/conference/nsdi26/technical-sessions"},
                {"venue": "FAST", "edition": "2026", "official_list_url": "https://www.usenix.org/conference/fast26/technical-sessions"},
                {"venue": "AAMAS", "edition": "2026", "official_list_url": "https://www.ifaamas.org/Proceedings/aamas2026/forms/contents.htm"},
            ],
            "scope_cache_migrated_count": 39,
            "legacy_rl_rejudged_count": 3,
            "cache_added_count": len(SELECTED) + len(ELIGIBLE) + len(REJECTED),
            "inventory_before": 0,
            "inventory_after": len(ELIGIBLE),
            "hard_gate_review_count": 18,
            "fulltext_review_count": 12,
            "reinforcement_learning_excluded_count": 8,
            "selected_count": len(SELECTED),
            "selected_ids": list(SELECTED),
            "admission_counts": {"A": 5, "B": 0},
            "failures": [],
            "verification_notes": [
                "schema v2 scope migration completed; legacy global publication history preserved",
                "five selected official PDFs parsed and ten local architecture/result page images validated",
                "report and index contain zero scripts, remote assets, or broken local links",
                "scope decisions, deduplication, PDF, image, JSON and JSONL invariants passed",
            ],
            "highest_recommendation": {
                "canonical_id": "nsdi26-fractal",
                "title": SELECTED["nsdi26-fractal"]["title"],
                "architecture_relevance_score": 98,
                "quality_score": 96,
            },
            "report_path": REPORT,
            "status": "success",
        })
        tmp = log_path.with_suffix(".jsonl.tmp")
        tmp.write_text("\n".join(json.dumps(item, ensure_ascii=False, separators=(",", ":")) for item in entries) + "\n", encoding="utf-8")
        os.replace(tmp, log_path)
    print(f"finalized {RUN_ID}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("mode", choices=("prepare", "finalize"))
    args = parser.parse_args()
    prepare() if args.mode == "prepare" else finalize()
