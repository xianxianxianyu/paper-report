---
title: "3. PILOT：让恢复逻辑先在“影子世界”里失败"
paper_id: "pilot"
latest_research_at: "2026-07-22 18:31"
scope: "agent-workbench-architecture-v1"
---

# 3. PILOT：让恢复逻辑先在“影子世界”里失败

> 本文由历史 HTML 研究报告转换而来；核验事实与工程推断以原始报告为准。

## 3. PILOT：让恢复逻辑先在“影子世界”里失败

Zhenyu Li、Angting Cai、Chang Lou · NSDI 2026 · A 类 · [官方页面](https://www.usenix.org/conference/nsdi26/presentation/li-zhenyu) · [本地 PDF](../../papers/nsdi26-pilot/paper.pdf)

**论文结论。** PILOT 在生产系统原位模拟恢复流程：以 phantom threads 执行，跨 RPC 传播 pilot context，把写操作导向 shadow state，再通过错误、超时、资源和语义检查器判断恢复是否安全。通过后才允许真实恢复，否则中止并报告。

**核验事实。** 作者分析 8 个系统中的 75 个恢复失败，92% 的故障表现超出本地线程，37% 根因涉及状态管理，61% 属于自动恢复。PILOT 在五个生产级系统中检测到 20 个注入问题中的 17 个；对超过 10 秒的恢复增加 17.63% 延迟，并发现一个 HBase 问题。局部故障、长期累积故障以及没有语义 checker 的违规是明确局限。

**工程推断。** 工作台不能等到真实任务故障时才首次执行补偿代码。升级恢复策略、schema 或 connector 后，应把最近失败快照复制到隔离命名空间，跑一次不产生真实外部效果的 pilot，再批准恢复规则进入生产。

- **对应子系统：** 恢复编排器、影子状态层、跨服务 trace context、语义健康检查器。

- **具体故障：** 补偿逻辑修复本地状态却破坏远端 Artifact；试恢复发出真实邮件/提交；RPC 下游未识别测试上下文。

- **架构原则：** 恢复先验证后提交；影子写与真实读的可见性边界必须显式；技术健康与业务语义都要观测。

- **实现建议：** 提供 start/observe/wait-or-abort/report 生命周期；pilot context 跨 RPC/队列传播；所有 connector 支持 dry-run 或 shadow namespace，最终 commit 需语义 checker 通过。

- **验证测试 / 不变量：** pilot 执行前后真实外部状态哈希相同；任一 checker 失败则不得 commit；context 丢失即 fail closed；abort 后影子资源可枚举且全部回收。

![PILOT 架构图所在 PDF 页面](../../papers/nsdi26-pilot/assets/figure3-overview-p5.webp)

> Pilot context、phantom execution 与 shadow state。

![PILOT 故障检测结果所在 PDF 页面](../../papers/nsdi26-pilot/assets/table5-detection-p12.webp)

> 跨系统故障检测范围与遗漏边界。

## 调研记录

- 2026-07-22 18:31：[Agent 工作台架构论文雷达 · 2026-07-22 18:31](../../reports/2026-07-22/2026-07-22_18-31.html)（reports/2026-07-22/2026-07-22_18-31.html）
