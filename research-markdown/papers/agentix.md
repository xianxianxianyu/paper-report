---
title: "4. Agentix：外部中断是运行时状态，不是“Agent 还在想”"
paper_id: "agentix"
latest_research_at: "2026-07-22 18:31"
scope: "agent-workbench-architecture-v1"
---

# 4. Agentix：外部中断是运行时状态，不是“Agent 还在想”

> 本文由历史 HTML 研究报告转换而来；核验事实与工程推断以原始报告为准。

## 4. Agentix：外部中断是运行时状态，不是“Agent 还在想”

Michael Luo 等 · NSDI 2026 · A 类 · [官方页面](https://www.usenix.org/conference/nsdi26/presentation/luo) · [本地 PDF](../../papers/nsdi26-agentix/paper.pdf)

**论文结论。** Agentix 把 Agent 程序表示为动态 DAG，LLM 调用与外部中断交错执行。全局 process table 记录 service、waiting、engine、thread 以及近期调用到达/完成信息，PLAS/ATLAS 调度器兼顾关键路径、局部性和防饥饿。近期调用完成时间可暴露长时间外部中断。

**核验事实。** 论文报告相对 vLLM 的吞吐提升为 4–15×，相对优化过的 serving engines 为 2–5×，跨引擎调度最高约 1.5×。但研究边界是 LLM serving：工具或人工中断本身的时长不在优化范围内，也没有验证文件副作用、Artifact 完成性或整个任务的终态。

**工程推断。** 工作台可以借鉴 process table，但不能把“最后一次模型调用完成”当成任务完成。运行态至少应拆为 running、waiting_external、attention_required、recovering、verifying、succeeded/failed；心跳证明执行主体还活着，租约证明它仍拥有推进权，终态证明输出已验证，三者不可混用。

- **对应子系统：** Agent 运行时、会话/进程表、调度器、任务中断与注意力检测。

- **具体故障：** 工具等待被误判为模型仍运行；长中断占住调度资源；模型调用结束后工作台提前显示成功。

- **架构原则：** 程序状态与引擎状态分离；外部等待是一等状态；心跳、租约与完成证据各自独立。

- **实现建议：** 为每个 root task 持久化 PID/session、动态 DAG、critical path、last progress 与 wait reason；租约到期触发接管，而非直接判失败；只有 verifier 可写 succeeded。

- **验证测试 / 不变量：** 每个 running 任务都有稳定 session 与唯一有效租约；长外部中断必须转为 waiting/attention 而非 success；process entry 只有在终态与 Artifact manifest 同时提交后才能回收。

![Agentix 架构图所在 PDF 页面](../../papers/nsdi26-agentix/assets/figure8-architecture-p7.webp)

> 动态 Agent 程序、进程表与服务引擎关系。

![Agentix 性能结果所在 PDF 页面](../../papers/nsdi26-agentix/assets/figure12-results-p11.webp)

> 吞吐、时延与调度策略实验。

## 调研记录

- 2026-07-22 18:31：[Agent 工作台架构论文雷达 · 2026-07-22 18:31](../../reports/2026-07-22/2026-07-22_18-31.html)（reports/2026-07-22/2026-07-22_18-31.html）
