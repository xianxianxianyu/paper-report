---
title: "D³MAS: Decompose, Deduce, and Distribute for Enhanced Knowledge Sharing in Multi-Agent Systems"
paper_id: "aamas2026-wqmu8577"
latest_research_at: "2026-07-24 14:41"
scope: "agent-workbench-architecture-v1"
---

# D³MAS: Decompose, Deduce, and Distribute for Enhanced Knowledge Sharing in Multi-Agent Systems

> 本文由历史 HTML 研究报告转换而来；核验事实与工程推断以原始报告为准。

#5 · D³MAS

### D³MAS: Decompose, Deduce, and Distribute for Enhanced Knowledge Sharing in Multi-Agent Systems

A 类

Heng Zhang 等；华南师范大学、上海交通大学、Columbia、UPenn、USTC、Michigan  AAMAS 2026 Research Paper · DOI 10.65109/WQMU8577
2026-05-25  架构 90 / 质量 89

**准入：**IFAAMAS 官方 AAMAS 2026 Research Paper Track proceedings 核验 A 类。 [来源](https://www.ifaamas.org/Proceedings/aamas2026/forms/contents.htm) · [准入证据](https://www.ifaamas.org/Proceedings/aamas2026/forms/contents.htm) · [本地 PDF](../../papers/aamas2026-wqmu8577/paper.pdf)

论文结论： 多 Agent 的冗余不只发生在消息层，任务拆分、推理和记忆检索彼此脱节会叠加重复劳动。论文测得协作通信中的平均知识重复率为 47.3%。

核心设计： D³MAS 用统一异构图连接 Decompose、Deduce、Distribute 三层。任务节点暴露依赖与分工，推理节点复用其他 Agent 的结论，分布式记忆按当前信息缺口返回最小充分知识；六类边承载上下行消息。

论文证据： 四个 benchmark 上准确率提高 8.7%–15.6%，知识冗余平均下降 46%；在 10%–30% 噪声记忆和随机 Agent 故障下保持约 80% 准确率，基线下降至约 45%。

工程推断： 这套图不应成为第二套任务事实源。工作台可把它实现为 event store 的派生投影：节点持稳定 ID 和 provenance，重建失败时从事件流重算。

#### 对多 Agent 工作台的启示

- **对应子系统：** orchestrator、task graph、shared memory、worker routing、observability projection

- **具体故障：** worker 重复处理同一子任务；共享记忆把噪声扩散到全局；单 Agent 失败导致依赖链静默断裂；图与真实任务状态漂移。

- **架构原则：** 统一任务、推理和记忆的依赖标识；按信息缺口分享最小充分上下文；协作图是可重建投影，event store 才是事实源。

- **实现建议：** 为 TaskNode、ReasoningNode、MemoryNode 分配稳定 ID，边记录 producer、input_event_seq、artifact_refs 和 supersedes；调度器按依赖就绪触发，失败节点显式传播 blocked/repair。

- **验证测试 / 不变量：** 同一 scope 内原子子任务只能有一个 active owner；每个 reasoning/memory 节点可追溯到输入事件和 Artifact；投影重建后的 node/edge digest 与在线图一致。监控重复率、孤儿边、阻塞传播延迟。

![Figure 2 / PDF 第 4 页：任务、推理、记忆三层异构图](../../papers/aamas2026-wqmu8577/assets/figure2-d3mas-framework-p4.webp)

> Figure 2 / PDF 第 4 页：任务、推理、记忆三层异构图。© 原作者，仅用于本地研究评论。

![Figures 4–7 / PDF 第 8 页：敏感性、故障鲁棒性、消融与成本结果](../../papers/aamas2026-wqmu8577/assets/figures4-7-d3mas-results-p8.webp)

> Figures 4–7 / PDF 第 8 页：敏感性、故障鲁棒性、消融与成本结果。© 原作者，仅用于本地研究评论。

## 调研记录

- 2026-07-24 14:41：[Agent 工作台架构论文雷达 · 2026-07-24 14:41](../../reports/2026-07-24/2026-07-24_14-41.html)（reports/2026-07-24/2026-07-24_14-41.html）
