---
title: "5. µACP：把 Agent 通信压缩成可验证的有限协议"
paper_id: "5-acp-把-agent-通信压缩成可验证的有限协议"
latest_research_at: "2026-07-23 13:41"
scope: "agent-workbench-architecture-v1"
---

# 5. µACP：把 Agent 通信压缩成可验证的有限协议

> 本文由历史 HTML 研究报告转换而来；核验事实与工程推断以原始报告为准。

## 5. µACP：把 Agent 通信压缩成可验证的有限协议

A 类 · AAMAS 2026  架构 92 · 质量 86  Research Paper Track

**问题与背景。** Agent 工作台常让消息格式随实现扩张：请求、通知、工具结果、心跳和完成确认各自发明字段，重试后难以知道消息属于哪个会话，也缺少资源预算。µACP 试图用 PING、TELL、ASK、OBSERVE 四个 verb，加固定头、TLV options、sequence/correlation ID 与 QoS，覆盖有限状态、有限嵌套的 FIPA 协议。

**核心设计。** 论文用 labeled transition system 定义收发语义和资源扣减，给出 FIPA performative 到四 verb 的构造性编码。例如 REQUEST 被表示为带 correlation ID 的 ASK，完成后由 TELL(done) 回传；会话上下文和 QoS 放入 TLV。TLA+ 检查消息和资源不变量，Coq 证明资源有界与 crash-fault 条件下的 consensus safety。

**论文证据。** TLA+ 在 3–7 个 Agent、丢失与重复消息条件下探索约 10 6 –10 7 个状态未发现反例；论文报告 76% 的 Coq lemma 在 0.5 秒内完成。微基准给出 11/23 字节平均消息大小、0.74–1.78 微秒编解码，以及模拟中的 34 ms 中位端到端延迟。

**局限与采用判断。** 正式结论依赖有限状态、有限嵌套与 partial synchrony；证明只覆盖 crash fault，不覆盖 Byzantine fault、递归会话或动态 option。论文的部分大规模模拟结果缺少生产系统对照，不能直接作为吞吐容量承诺。适合采用的是协议 envelope 与可模型检查不变量，不是整套性能结论。

- **对应子系统：** agent message bus、orchestrator、resource governor、conversation state store

- **具体故障：** 重试/重复消息被计入错误任务，完成确认无法关联原请求；Agent 超预算后仍继续调用工具并污染共享状态。

- **架构原则：** 消息动词集合有限、会话标识稳定、资源变化显式；完成确认必须是原请求状态机中的合法转移。

- **实现建议：** 定义统一 envelope：`{message_id, conversation_id, attempt, verb, seq, qos, budget, payload_hash}`，在 state store 持久化去重键与最后合法转移；Artifact 完成另加 manifest hash。

- **验证测试 / 不变量：** 每个 message ID 最多生效一次；每个 done 都能追溯到唯一 ASK 和 attempt；资源计数永不为负，乱序/重复/丢包测试不得产生两个成功终态。

![µACP TLA+ 与 Coq 验证结果](../../papers/aamas2026-phrw6922/assets/formal-verification-p7.webp)

> Figures 1–2 / PDF 第 7 页：有限状态模型检查与 Coq lemma 验证时间。© 原作者，仅用于本地研究评论。

![µACP 协议仿真结果](../../papers/aamas2026-phrw6922/assets/performance-results-p8.webp)

> Figures 3–6 / PDF 第 8 页：队列、吞吐、协商、延迟与丢包仿真；应按论文局限保守解读。© 原作者，仅用于本地研究评论。

来源：[AAMAS 2026 官方 proceedings](https://www.ifaamas.org/Proceedings/aamas2026/forms/contents.htm) · [DOI](https://doi.org/10.65109/PHRW6922) · [本地 PDF](../../papers/aamas2026-phrw6922/paper.pdf)

## 调研记录

- 2026-07-23 13:41：[Agent 工作台架构论文雷达 · 2026-07-23 13:41](../../reports/2026-07-23/2026-07-23_13-41.html)（reports/2026-07-23/2026-07-23_13-41.html）
