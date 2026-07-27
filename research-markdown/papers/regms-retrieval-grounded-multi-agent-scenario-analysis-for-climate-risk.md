---
title: "ReGMS: Retrieval-Grounded Multi-Agent Scenario Analysis for Climate Risk"
paper_id: "regms-retrieval-grounded-multi-agent-scenario-analysis-for-climate-risk"
latest_research_at: "2026-07-22 17:35"
scope: "historical"
---

# ReGMS: Retrieval-Grounded Multi-Agent Scenario Analysis for Climate Risk

> 本文由历史 HTML 研究报告转换而来；核验事实与工程推断以原始报告为准。

82

## ReGMS: Retrieval-Grounded Multi-Agent Scenario Analysis for Climate Risk

A 类 · 垂直应用  气候风险  合规与溯源

**作者：**Yun Wing Kiang, King Hang Lam

**机构：**Department of ECE, The University of Hong Kong

**Venue：**AAMAS 2026 Research Paper Track

**DOI：**10.65109/RAVT8220

**准入：**A 类；IFAAMAS 正式 proceedings 与 DOI

**开放性：**未找到 arXiv 或公开代码

[官方 PDF](https://www.ifaamas.org/Proceedings/aamas2026/pdfs/RAVT8220.pdf)[DOI](https://doi.org/10.65109/RAVT8220)[本地 PDF](../../papers/aamas2026-ravt8220/paper.pdf)

**问题与方法。**ReGMS 面向 IFRS S2/TCFD 气候情景披露，把 Design、Transition、Physical、Standards、Assurance 等 Agent 串成固定 DAG。每个 Agent 从封闭的 NGFS、CMIP6/NEX-GDDP、标准条文语料中检索，关键变量被外部证据约束；Standards/Assurance 可 veto 并回退。系统使用 NGFS Phase V 的 Current Policies 与 Net Zero 2050，结合 APAC 区域的极端热/降水指标，生成 2020–2050 的转型、物理风险、缓解与适应叙事。

**已验证事实。**两种情景下，ReGMS 的碳价 RMSE 都为 0；Current Policies 的 hazard-adaptation Spearman ρ=0.87、gap=0.21，Single-LLM 为 0.45、0.32；Net Zero 中 ReGMS 为 0.87、0.01，而 Single-LLM 为 −0.63、1.11。MARL 版本对 hazard 对齐更好，但碳价 RMSE 为 0.9/1.3。ReGMS 的 mitigation 年增速为 1.25%/1.28%，能区分两种政策情景。论文明确说详细 ablation 因篇幅省略，合规与可追溯性也只做定性检查。

**作者主张。**作者认为专业分工、检索和 assurance loop 能同时保持外部路径一致性、物理风险响应与合规叙事，优于一个带检索的单 LLM。其“随机博弈收敛”实际被正文限定为固定顺序、确定性提示下有限步到达约束满足状态，并不是学习策略的理论收敛。

**独立判断与局限。**对企业 Agent 系统最有价值的是“数据证据→专业 Agent→标准检查→Assurance veto→引用链”这条 pipeline，不是分数本身。碳价 RMSE=0 是硬编码跟随 NGFS 的设计结果，Planner 与 Independent 同样为 0；2020–2045 的 hazard 数据缺失且不插值，使中短期物理风险证据很弱。仅两个情景、无代码、无数值合规基线、消融缺失，意味着 82 分已经包含对工程框架的价值，不能把它读成成熟的监管级工具。

![ReGMS 架构](../../papers/aamas2026-ravt8220/assets/figure1-architecture-p4.webp)

> Figure 1 所在页：检索、专业 Agent 与 Assurance 工作流。来源：IFAAMAS 官方 PDF，第 4 页。© 原作者，仅用于本地研究评论。

![ReGMS 结果表](../../papers/aamas2026-ravt8220/assets/table1-results-p8.webp)

> Table 1 所在页：两种 NGFS 情景的转型与物理风险指标。来源：IFAAMAS 官方 PDF，第 8 页。© 原作者，仅用于本地研究评论。

## 调研记录

- 2026-07-22 17:35：[多智能体论文雷达 · 2026-07-22 17:35](../../reports/2026-07-22/2026-07-22_17-35.html)（reports/2026-07-22/2026-07-22_17-35.html）
