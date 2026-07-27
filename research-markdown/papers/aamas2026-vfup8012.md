---
title: "Heartbeat Synchronization in Large Multi-Agent Systems Using One-Way Communication"
paper_id: "aamas2026-vfup8012"
latest_research_at: "2026-07-23 18:07"
scope: "agent-workbench-architecture-v1"
---

# Heartbeat Synchronization in Large Multi-Agent Systems Using One-Way Communication

> 本文由历史 HTML 研究报告转换而来；核验事实与工程推断以原始报告为准。

#4 · One-way Heartbeat

### Heartbeat Synchronization in Large Multi-Agent Systems Using One-Way Communication

A 类

Federico Bergenti 等；Parma / Ferrara / Modena  AAMAS 2026 · Research Paper Track
2026-05-25  架构 88 / 质量 87

**准入：**A 类； AAMAS 2026 官方 proceedings 独立核验。 [来源](https://www.ifaamas.org/Proceedings/aamas2026/forms/contents.htm) · [准入证据](https://www.ifaamas.org/Proceedings/aamas2026/forms/contents.htm) · [本地 PDF](../../papers/aamas2026-vfup8012/paper.pdf)

核验事实： 论文提出完全去中心化、单向消息的心跳同步协议。发送方发出当前状态后立即更新自身，接收方收到后再更新；不等待 reply，因此从协议结构上消除了双方互等和 reply-timeout 丢弃交互的问题。

论文设计： 协议用一个可调参数 δ 与每 Agent 平均发送率 ν̂ 决定整体闪烁周期，给出闭式关系 T=π/(δν̂)。这对工作台的价值不在“所有 worker 同时打点”，而在把活性信号设计为单向、非阻塞、可预测的 lease 观测流，避免监控链本身反过来阻塞执行链。

论文证据： 作者在 100、500、1,000 Agent 的自建模拟器上验证：不同 δ 下测得周期接近理论值，标准差很低，闪烁持续时间均低于周期的 10%。不过实验假设 Agent 数固定、任意两 Agent 可通信、消息飞行时间可忽略，且尚未覆盖故障和异构发送率。

工程判断： 因此工程推断必须保守：它不能直接替代生产 lease/failure detector，但支持一个明确方向——心跳发送不等待 ack，接收端根据 monotonic sequence、观察窗口和任务状态判断活性；最终 orphan 判定仍由中心状态库或仲裁器完成。

#### 对多 Agent 工作台的启示

- **对应子系统：** lease/heartbeat layer、worker liveness monitor、message bus

- **具体故障：** 请求—响应式心跳互相等待或超时风暴；大规模 worker 的监控链阻塞业务链，孤儿任务长期未被识别。

- **架构原则：** 活性信号单向、非阻塞；发送成功不等于任务健康，健康由接收端对序列和时间窗口独立判断。

- **实现建议：** worker 周期写入 heartbeat(task_id, worker_id, seq, observed_state, monotonic_ts) 后立即返回；monitor 维护滑动窗口并在 lease_expired 后触发 reconcile，而非同步 RPC 探活。

- **验证测试 / 不变量：** 同一 worker 的 seq 单调递增；running 任务若超过 N 个观察周期无新 seq，必须进入 suspect/orphaned 并产生一次幂等对账事件，不能无限停留 running。

![Figure 1 / PDF 第 4 页：100 Agent 的心跳值、离散度与闪烁数量](../../papers/aamas2026-vfup8012/assets/figure1-heartbeat-p4.webp)

> Figure 1 / PDF 第 4 页：100 Agent 的心跳值、离散度与闪烁数量。© 原作者，仅用于本地研究评论。

![Table 1 / PDF 第 8 页：100–1,000 Agent 的周期精度与持续时间](../../papers/aamas2026-vfup8012/assets/table1-results-p8.webp)

> Table 1 / PDF 第 8 页：100–1,000 Agent 的周期精度与持续时间。© 原作者，仅用于本地研究评论。

## 调研记录

- 2026-07-23 18:07：[Agent 工作台架构论文雷达 · 2026-07-23 18:07](../../reports/2026-07-23/2026-07-23_18-07.html)（reports/2026-07-23/2026-07-23_18-07.html）
