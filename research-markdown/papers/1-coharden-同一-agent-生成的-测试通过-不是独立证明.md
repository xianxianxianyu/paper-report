---
title: "1. CoHarden：同一 Agent 生成的“测试通过”不是独立证明"
paper_id: "1-coharden-同一-agent-生成的-测试通过-不是独立证明"
latest_research_at: "2026-07-23 13:41"
scope: "agent-workbench-architecture-v1"
---

# 1. CoHarden：同一 Agent 生成的“测试通过”不是独立证明

> 本文由历史 HTML 研究报告转换而来；核验事实与工程推断以原始报告为准。

## 1. CoHarden：同一 Agent 生成的“测试通过”不是独立证明

B 类  架构 99 · 质量 95  Microsoft  2026-07-22

**问题与背景。** 自动修复常用 fail-to-pass（F→P）作为完成信号：测试在旧代码失败、在修复后通过。但论文发现，宽松测试只重现表面症状，仍可能放过错误修复；更危险的是测试和修复由同一轨迹共同生成时，两者会共享同一个错误解释。166 个未解决实例中有 80 个出现“自生成测试能在 golden fix 通过、但自生成修复仍错误”，联合失败率是错误独立假设下的 1.87 倍。

**核心设计。** CoHarden 先让 Agent 在禁止修改源码的条件下生成只捕捉可观察故障的测试，再进入最多五轮的 hardening。每轮针对当前修复生成四类变异补丁，每类三份；Temporal Matrix 同时比较新旧测试对变异补丁的接受情况，标记 Agree-pass、Laxity、Rigor 与 Agree-fail，再把结构化反例反馈给 Agent。终态不是一次 F→P，而是测试—修复对不再允许已知 Lax 回归。

**论文证据。** 在 SWE-bench Verified 与 SWT-bench 交集上，CoHarden 达到 69.4% Resolved 和 78.9% F→P；相对同模型的 OpenHands+COGEN，Resolved 提升 8.0 个百分点。去掉 lax-init 后 Resolved 降至 62.4%，去掉 hardening 后降至 61.0%；后者仍有 82.6% F→P，恰好说明“测试通过率更高”可以与真实修复率背离。

**局限与采用判断。** 证据集中在代码修复，hardening 依赖变异算子和可执行测试环境，五轮循环也增加成本；它没有处理 daemon 重启、跨服务副作用或客户端文件物化。工作台应采用它的“验证器独立性与反例收敛”原则，而不是把完整 CoHarden 流程套到所有任务。

- **对应子系统：** completion verifier、Artifact manifest、clean replay sandbox、workflow state machine

- **具体故障：** 问题 B：Agent 同时生成错误文件和宽松验证脚本，两者自洽通过后误报成功。

- **架构原则：** 产物生成者与完成判定必须分权；同一轨迹内生成的验证器只能提供候选证据，不能独立授权终态。

- **实现建议：** 提交候选时固化 `{expected_outputs, path, content_hash, producer_run, verifier_version}`；在干净 checkout 中由独立服务重放，并对关键 Artifact 运行反例/变异检查，通过后才原子发布。

- **验证测试 / 不变量：** `state=success ⇒ manifest 完整 ∧ clean_replay=pass ∧ no_lax_counterexample ∧ 所有文件哈希匹配`；监控“自验通过但独立验证失败率”。

![CoHarden 两阶段 hardening 流程](../../papers/2607.19843/assets/figure3-pipeline-p6.webp)

> Figure 3 / PDF 第 6 页：先独立生成故障见证，再用变异池与 Temporal Matrix 加固测试—修复对。© 原作者，仅用于本地研究评论。

![CoHarden 消融结果](../../papers/2607.19843/assets/ablation-results-p9.webp)

> Table 5 / Figure 4 / PDF 第 9 页：高 F→P 并不自动带来高 Resolved，lax-init 与 hardening 缺一不可。© 原作者，仅用于本地研究评论。

来源：[arXiv](https://arxiv.org/abs/2607.19843) · [项目页](https://aka.ms/CoHarden) · [B 类官方证据](https://www.microsoft.com/en-us/research/people/saravar/) · [本地 PDF](../../papers/2607.19843/paper.pdf)

## 调研记录

- 2026-07-23 13:41：[Agent 工作台架构论文雷达 · 2026-07-23 13:41](../../reports/2026-07-23/2026-07-23_13-41.html)（reports/2026-07-23/2026-07-23_13-41.html）
