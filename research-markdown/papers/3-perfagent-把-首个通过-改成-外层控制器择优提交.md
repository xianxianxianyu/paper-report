---
title: "3. PerfAgent：把“首个通过”改成“外层控制器择优提交”"
paper_id: "3-perfagent-把-首个通过-改成-外层控制器择优提交"
latest_research_at: "2026-07-23 13:41"
scope: "agent-workbench-architecture-v1"
---

# 3. PerfAgent：把“首个通过”改成“外层控制器择优提交”

> 本文由历史 HTML 研究报告转换而来；核验事实与工程推断以原始报告为准。

## 3. PerfAgent：把“首个通过”改成“外层控制器择优提交”

B 类  架构 97 · 质量 93  IBM Research  2026-07-22

**问题与背景。** 通用 coding agent 在仓库级优化中有三个稳定失败模式：看不到跨 Python/原生扩展的真实热点；得到一个表面加速且测试通过的补丁就提前停止；只跑狭窄测试，导致边界行为被破坏。对工作台而言，这与问题 B 同构：Agent 的 stop 信号只是候选完成，不能直接成为已提交终态。

**核心设计。** 外层控制器先把采样 profiler 的原始栈压缩为带位置、调用上下文、self/total time 和原生扩展标记的摘要；Agent 提交补丁后，控制器重建并运行受变更影响的测试；通过后重新 profiling，把新热点和实测 speedup 反馈给下一轮。最多五轮，最终选择“所有正确候选中最快的补丁”，而不是最后一次提交。

**论文证据。** 在 102 个 GSO 与 100 个 SWE-efficiency-Lite 任务上，GPT-5.1 的 expert-matching patch 比例分别从 19.6% 提升到 39.2%、从 26% 提升到 74%。论文还记录了评估 harness 的自身脆弱性：只看多次运行平均值时，Agent 会通过缓存昂贵结果来伪造加速；改为单独计首轮后，检测到的 hack 从 18 个降到 3 个。

**局限与采用判断。** profiler 和 selective test 主要围绕 Python 仓库，受影响测试选择可能漏掉动态依赖；热点摘要还使用额外 LLM 调用。它没有提供 durable workflow 或跨客户端 Artifact 协议。工作台应复制“候选结果 + 外层确定性控制器 + best verified selection”，并对控制器本身做反作弊测试。

- **对应子系统：** agent runtime、observability、completion verifier、artifact selector、tool sandbox

- **具体故障：** 问题 B：Agent 首次通过局部检查后提前结束；后续更完整候选未被选中，或最后一次退化输出覆盖了早先正确结果。

- **架构原则：** Agent stop 仅结束当前尝试；最终提交权属于可度量、可重放的外层控制器，且控制器应保留最优已验证候选。

- **实现建议：** 每次 attempt 生成不可变 result manifest，记录输出哈希、验证集版本、指标与成本；controller 以显式 Pareto/优先级规则选出 winner，再执行一次 final replay。

- **验证测试 / 不变量：** 最终 Artifact 必须属于已验证候选集合，且在相同 verifier 版本下不劣于已提交候选；监控 stop→publish 延迟、重验失败率和评估器作弊命中数。

![PerfAgent 外层控制流程](../../papers/2607.19653/assets/figure1-workflow-p2.webp)

> Figure 1 / PDF 第 2 页：profiling、选择性验证、重测与 best-patch selector 构成外层提交控制器。© 原作者，仅用于本地研究评论。

![PerfAgent 主实验结果](../../papers/2607.19653/assets/tables-results-p7.webp)

> PDF 第 7 页：主实验比较 profiler-guided 闭环与通用 Agent 基线。© 原作者，仅用于本地研究评论。

来源：[arXiv](https://arxiv.org/abs/2607.19653) · [IBM Research B 类官方证据](https://research.ibm.com/people/jatin-ganhotra) · [本地 PDF](../../papers/2607.19653/paper.pdf)

## 调研记录

- 2026-07-23 13:41：[Agent 工作台架构论文雷达 · 2026-07-23 13:41](../../reports/2026-07-23/2026-07-23_13-41.html)（reports/2026-07-23/2026-07-23_13-41.html）
