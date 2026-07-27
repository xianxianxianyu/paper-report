---
title: "Byzantine Fault Tolerance in Distributed Constraint Optimization Problems"
paper_id: "aamas2026-jzvr6522"
latest_research_at: "2026-07-23 18:07"
scope: "agent-workbench-architecture-v1"
---

# Byzantine Fault Tolerance in Distributed Constraint Optimization Problems

> 本文由历史 HTML 研究报告转换而来；核验事实与工程推断以原始报告为准。

#3 · Repl-Max-Sum

### Byzantine Fault Tolerance in Distributed Constraint Optimization Problems

A 类

Koji Noshiro、Koji Hasebe；University of Tsukuba  AAMAS 2026 · Research Paper Track
2026-05-25  架构 87 / 质量 88

**准入：**A 类； AAMAS 2026 官方 proceedings 独立核验。 [来源](https://www.ifaamas.org/Proceedings/aamas2026/forms/contents.htm) · [准入证据](https://www.ifaamas.org/Proceedings/aamas2026/forms/contents.htm) · [本地 PDF](../../papers/aamas2026-jzvr6522/paper.pdf)

核验事实： 论文把异常 Agent 显式纳入 Fault-Tolerant DCOP，并证明：对任一 utility function，掌握该函数的正确副本必须超过一半，否则无法保证最优解。其 Repl-Max-Sum 不做通用 Byzantine consensus，而利用确定性计算、同步轮次和多数验证屏蔽伪造消息。

论文设计： 每个因子图节点配置至少 2k+1 个副本；接收方只接受同一轮、同一边上超过 k 个一致内容，再进入下一轮。这个结构适合工作台的高风险状态变更：推理 Agent 可以不可信，但写入 state store 或发布 Artifact 的决定必须由受约束的 verifier/replica quorum 确认。

论文证据： 在 24 Agent 图着色中，即使只有 2 个故障 Agent，标准 Max-Sum 至少 75% 实例出现 6 个以上约束违例；Repl-Max-Sum 的违例分布与无故障基线一致。带故障的 Max-Sum 在所有测试条件下都未在 1,000 轮内收敛，而副本方案以通信开销换取收敛和结果质量。

工程判断： 边界也很清楚：模型假设故障 Agent 不能直接操纵最终变量赋值，且消息最终送达、发送者可识别。落到工作台，应把副本多数用在不可逆提交和全局调度，而不是给每个普通工具调用都复制三遍；外部副作用仍需幂等键和补偿协议。

#### 对多 Agent 工作台的启示

- **对应子系统：** orchestrator replica set、message verifier、fault isolation layer

- **具体故障：** 异常 worker 发送伪造状态或重复结果，污染全局调度；少量故障让协调永不收敛却仍被当作运行中。

- **架构原则：** 把不可信推理与可信提交分权；确定性结果可用同轮多数一致性验证，低于 quorum 的消息不进入状态库。

- **实现建议：** 为高风险 transition 引入 proposal_id、round、sender_id、payload_hash；至少 2k+1 个独立 verifier 中取得 k+1 一致确认后，CAS 提交状态版本。

- **验证测试 / 不变量：** 任何 committed transition 都有同 proposal_id/round/payload_hash 的 quorum 证明；同一状态版本不能存在两个不同 payload_hash 的已提交记录。

![Figure 2 / PDF 第 4 页：Repl-Max-Sum 的副本与消息验证结构](../../papers/aamas2026-jzvr6522/assets/figure2-repl-max-sum-p4.webp)

> Figure 2 / PDF 第 4 页：Repl-Max-Sum 的副本与消息验证结构。© 原作者，仅用于本地研究评论。

![Figures 3–6 / PDF 第 7 页：约束违例与收敛结果](../../papers/aamas2026-jzvr6522/assets/figures3-6-results-p7.webp)

> Figures 3–6 / PDF 第 7 页：约束违例与收敛结果。© 原作者，仅用于本地研究评论。

## 调研记录

- 2026-07-23 18:07：[Agent 工作台架构论文雷达 · 2026-07-23 18:07](../../reports/2026-07-23/2026-07-23_18-07.html)（reports/2026-07-23/2026-07-23_18-07.html）
