---
title: "4. Harness Evolution：模型固定，工作台版本仍能让质量回退"
paper_id: "4-harness-evolution-模型固定-工作台版本仍能让质量回退"
latest_research_at: "2026-07-23 13:41"
scope: "agent-workbench-architecture-v1"
---

# 4. Harness Evolution：模型固定，工作台版本仍能让质量回退

> 本文由历史 HTML 研究报告转换而来；核验事实与工程推断以原始报告为准。

## 4. Harness Evolution：模型固定，工作台版本仍能让质量回退

B 类  架构 94 · 质量 95  Ahmed E. Hassan · ACM Fellow  v2

**问题与背景。** 团队常把 Agent 质量变化归因于模型，但真正决定工具调用、上下文、确认、状态和持久化的是 harness。论文先分析 Gemini CLI、Codex、OpenCode、OpenHands CLI 与 Qwen Code 的快速演化，再固定模型，对 Qwen Code CLI 的 35 个连续版本做纵向实验。

**核心设计。** 35 个版本各在 50 个分层 SWE-bench Verified 任务上运行两次，底层 Qwen 模型与自托管推理环境保持不变。论文把提交变化映射到十组件参考架构：通信骨干、UI、orchestration/state machine、provider、tools、context management、security、extensibility 和 persistence 等，从而把行为回归定位到 harness 子系统，而不是模糊归因于模型。

**论文证据。** 在固定模型下，35 个版本的 bug resolve rate 没有显著上升；后期版本的 token 和工具调用在部分情况下超过早期两倍。两次运行的任务结果一致率为 87.7%。feature-heavy 发布与 resolve rate 正相关（ρ=0.438）但成本更高；fix-heavy 发布增加 token 消耗却没有带来 resolve 改善。

**局限与采用判断。** 深度纵向实验只覆盖 Qwen Code CLI，任务样本 50 个、发布样本 35 个，统计功效有限，不能直接推断所有工作台。它提供的是“必须建立 Agent-level release gate”的证据，而不是哪一个组件改动必然导致回归的因果结论。

- **对应子系统：** agent harness、orchestrator state machine、context manager、tool runtime、persistence、release gate

- **具体故障：** 升级工作台后同一模型出现成功率下降、成本翻倍或工具循环变化，但传统单元测试和构建仍全绿。

- **架构原则：** 模型版本与 harness 版本是两个独立发布变量；行为质量、资源成本和 Artifact 完成性都必须进入发布契约。

- **实现建议：** 为每次 harness 发布固定一组可重放任务，锁定模型/数据/工具镜像；按参考架构组件标注变更，并记录 success、expected-output completeness、token、tool calls 与 wall time。

- **验证测试 / 不变量：** 同模型基线下，关键任务 success 与 Artifact completeness 不得低于阈值，p95 token/tool-call 增幅不得越预算；回归必须能追到组件和发布版本。

![Coding Agent harness 参考架构](../../papers/2607.03691/assets/figure12-reference-architecture-p43.webp)

> Figure 12 / PDF 第 43 页：从通信骨干、orchestration 到工具、上下文、安全与持久化的工作台参考架构。© 原作者，仅用于本地研究评论。

![35 个 harness 版本质量结果](../../papers/2607.03691/assets/figure6-release-results-p19.webp)

> Figure 6 / PDF 第 19 页：35 个连续版本的质量并未随版本号单调改善。© 原作者，仅用于本地研究评论。

来源：[arXiv](https://arxiv.org/abs/2607.03691) · [Queen's University ACM Fellow 官方证据](https://www.cs.queensu.ca/news/2023/01/31/dr-ahmed-hassan-named-fellow-of-the-acm/) · [本地 PDF](../../papers/2607.03691/paper.pdf)

## 调研记录

- 2026-07-23 13:41：[Agent 工作台架构论文雷达 · 2026-07-23 13:41](../../reports/2026-07-23/2026-07-23_13-41.html)（reports/2026-07-23/2026-07-23_13-41.html）
