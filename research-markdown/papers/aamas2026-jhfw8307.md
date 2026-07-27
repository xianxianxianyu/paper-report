---
title: "G2CP: A Graph-Grounded Communication Protocol for Verifiable and Efficient Multi-Agent Reasoning"
paper_id: "aamas2026-jhfw8307"
latest_research_at: "2026-07-24 10:15"
scope: "agent-workbench-architecture-v1"
---

# G2CP: A Graph-Grounded Communication Protocol for Verifiable and Efficient Multi-Agent Reasoning

> 本文由历史 HTML 研究报告转换而来；核验事实与工程推断以原始报告为准。

#4 · G²CP

### G2CP: A Graph-Grounded Communication Protocol for Verifiable and Efficient Multi-Agent Reasoning

A 类

Karim Ben Khaled、Davy Monticolo  AAMAS 2026 Extended Abstract · DOI 10.65109/JHFW8307
2026-05-25  架构 98 / 质量 91

**准入：**IFAAMAS 官方 AAMAS 2026 proceedings 独立核验 A 类；代码仓库本轮可访问。 [来源](https://www.ifaamas.org/Proceedings/aamas2026/forms/contents.htm) · [准入证据](https://www.ifaamas.org/Proceedings/aamas2026/forms/contents.htm) · [本地 PDF](../../papers/aamas2026-jhfw8307/paper.pdf) · [代码 / 数据](https://github.com/karim0bkh/G2CP_AAMAS)

核验事实： G²CP 用 typed graph operation 取代 Agent 间自由文本，每条消息包含 sender、receiver、performative、operation 与 conversation context。Traverse/Update 只操作稳定图 UID，Update 受 schema 与 RBAC 约束，结果携带 provenance。

论文设计： 每个 performative 创建 created→active→fulfilled/violated 的 social commitment；Confirm 必须带图证据。消息用 HMAC-SHA256 签名并写入追加式审计日志，LLM 只在用户边界做实体映射、意图分类和自然语言生成，内部协调可确定性重放。

论文证据： 在 367 节点、538 边的工业维护图上评估 521 个查询，G²CP 报告 F1 0.90、每查询 768 token、幻觉率 0.02；最强结构化基线为 0.74 F1，21 个专家案例中命中 19 个根因。样本规模和单域图仍限制泛化。

工程判断： 这是本轮最适合解决问题 A 的协议论文：客户端链接不应携带服务器物理路径，而应携带可签名、可回放的 logical artifact UID 与图边；同一 commitment 也能把“已完成”绑定到可核验产物证据，补上问题 B。

#### 对多 Agent 工作台的启示

- **对应子系统：** message protocol、shared knowledge graph、commitment state machine、audit log、link resolver

- **具体故障：** handoff 语义漂移；Artifact 只剩服务器路径；Agent 声称完成但没有 fulfillment 证据；消息篡改无法追踪。

- **架构原则：** 内部协调只传类型化操作和稳定 UID；每个请求形成有终态和证据的 commitment，日志可签名、可重放。

- **实现建议：** 消息统一为 Envelope(id, sender, receiver, performative, entity_uid, operation, precondition, evidence_refs, signature)；Artifact resolver 以 entity_uid+version+digest 映射 server object、本地副本和分享 URI。

- **验证测试 / 不变量：** 同一 entity_uid/version 的 digest 跨 resolver 一致；fulfilled commitment 必须引用存在且可验证的证据节点；任何 Update 都能从 append-only log 重放并通过 schema/RBAC。

![Figure 1 / Table 1 / PDF 第 2 页：G²CP 协议架构、审计与主结果](../../papers/aamas2026-jhfw8307/assets/figure1-g2cp-protocol-results-p2.webp)

> Figure 1 / Table 1 / PDF 第 2 页：G²CP 协议架构、审计与主结果。© 原作者，仅用于本地研究评论。

## 调研记录

- 2026-07-24 10:15：[Agent 工作台架构论文雷达 · 2026-07-24 10:15](../../reports/2026-07-24/2026-07-24_10-15.html)（reports/2026-07-24/2026-07-24_10-15.html）
