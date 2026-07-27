---
title: "2. ARBITER：Agent 可以规划，但不能成为 Kubernetes principal"
paper_id: "arbiter"
latest_research_at: "2026-07-23 09:25"
scope: "agent-workbench-architecture-v1"
---

# 2. ARBITER：Agent 可以规划，但不能成为 Kubernetes principal

> 本文由历史 HTML 研究报告转换而来；核验事实与工程推断以原始报告为准。

## 2. ARBITER：Agent 可以规划，但不能成为 Kubernetes principal

Pooyan Habibi、Alberto Leon-Garcia · University of Toronto · 2026-07-21 · 预印本 · B 类 · [arXiv](https://arxiv.org/abs/2607.19182) · [B 类官方证据](https://www.ece.utoronto.ca/people/leon-garcia-a/) · [本地 PDF](../../papers/2607.19182/paper.pdf)

**论文结论。** ARBITER 把控制面拆为 telemetry、causal graph、reasoning plane 和 guarded execution。OpenTelemetry 与 Kubernetes 状态被压缩成有界 DiagnosisContext，确定性或 LLM planner 只能输出有限动作词表中的类型化 JSON；schema、deny-list、资源/中断预算、审批、并发限制、pre-state 捕获和回滚均在非 Agent 执行面完成。

**核验事实。** 在 4 节点集群、DeathStarBench 与 Online Boutique 上，坏镜像回归的 CPU-burn 与纯延迟两类实验共 10 次均选择 rollback_canary；HPA 要么扩容坏镜像，要么不触发。下游关键路径故障中，确定性 planner 和审批门控的 Sonnet 均在 5/5 复现实验中命中 home-timeline-service，而资源型 HPA 为 0/5。78 个记录的 Agent 响应都经过生产 validator，唯一越预算提案被拒；11 个恶意/畸形输入全部在执行前拦截。

**局限与采用判断。** 活体实验只有 4 节点，Agent 仅为 single-call planner，实际动作词表只有 scale/resize/evict/rollback 四类；observe-only、自动 canary 与完全自治未评估。它也明确不处理应用正确性、数据损坏和外部依赖故障。工作台应采用它的授权边界与 durable mutation envelope，而不是直接复制 Kubernetes 诊断策略。

- **对应子系统：** control plane、observability graph、policy validator、approval service、bounded executor、rollback controller。

- **具体故障：** Agent 根据不完整 trace 修改错误服务；越权执行任意 shell/API；并发补救互相冲突；执行后性能恶化却没有回滚。

- **架构原则：** 推理可替换，变更权不可替换；诊断证据与动作必须类型化；每个变更都有预算、pre-state、观察窗和回滚触发器。

- **实现建议：** 把 ToolCall 转为 PendingAction CR：包含 target、preconditions、expected effect、budget、approval、preState、observation_window；只有 executor service principal 可持有真实凭据。

- **验证测试 / 不变量：** Agent 原始文本永不直接触达执行 API；越词表/越预算/缺字段/目标与 trace 不一致均拒绝；任一执行必须可从 action record 重建证据、审批、pre-state 和结果。

![ARBITER 四平面架构](../../papers/2607.19182/assets/figure1-architecture-p4.webp)

> Figure 1 / PDF 第 4 页：推理面与 guarded execution 分权。

![ARBITER 保护执行状态机](../../papers/2607.19182/assets/figure4-state-machine-p7.webp)

> Figure 4 / PDF 第 7 页：验证、审批、执行、观察与回滚状态机。

![ARBITER 回滚实验结果](../../papers/2607.19182/assets/figure6-results-p10.webp)

> Figure 6 / PDF 第 10 页：坏镜像回归中选择回滚而不是扩容。

## 调研记录

- 2026-07-23 09:25：[Agent 工作台架构论文雷达 · 2026-07-23 09:25](../../reports/2026-07-23/2026-07-23_09-25.html)（reports/2026-07-23/2026-07-23_09-25.html）
