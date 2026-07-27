---
title: "LEGOMem: Modular Procedural Memory for Multi-agent LLM Systems for Workflow Automation"
paper_id: "aamas2026-vlua1303"
latest_research_at: "2026-07-24 10:15"
scope: "agent-workbench-architecture-v1"
---

# LEGOMem: Modular Procedural Memory for Multi-agent LLM Systems for Workflow Automation

> 本文由历史 HTML 研究报告转换而来；核验事实与工程推断以原始报告为准。

#5 · LEGOMem

### LEGOMem: Modular Procedural Memory for Multi-agent LLM Systems for Workflow Automation

A 类

Dongge Han 等；Microsoft  AAMAS 2026 Extended Abstract · DOI 10.65109/VLUA1303
2026-05-25  架构 95 / 质量 86

**准入：**IFAAMAS 官方 proceedings 核验 A 类；全部作者为 Microsoft，同时满足 B。 [来源](https://www.ifaamas.org/Proceedings/aamas2026/forms/contents.htm) · [准入证据](https://www.ifaamas.org/Proceedings/aamas2026/forms/contents.htm) · [本地 PDF](../../papers/aamas2026-vlua1303/paper.pdf)

核验事实： LEGOMem 从成功执行轨迹提炼两级 procedural memory：给 orchestrator 的完整任务计划/推理，以及给专门 worker 的子任务行为和工具交互。记忆库按语义索引，推理时先帮助拆解和选 Agent，再把相关 subtask memory 分配给执行者。

论文设计： 它比较 vanilla、动态子任务检索和 query rewriting 三种策略，并把“记忆放哪儿”与“如何检索”分开消融。最稳定的结论不是某个检索器获胜，而是 orchestrator 与 task agents 同时获得角色匹配记忆，优于只给一侧。

论文证据： OfficeBench 上，LEGOMem 相对无记忆的 LLM、混合和小模型团队分别提升 12.61、12.72、13.38 个绝对成功率点；LLM-only overall 从 45.83% 到 58.44%。结果来自三个随机种子，但仅三页扩展摘要，缺少长期漂移、错误记忆和真实恢复实验。

工程判断： 工作台应把“成功轨迹”定义为已通过 completion contract 的事件流和 Artifact manifest，而不是 Agent 自写总结；否则会把误报成功沉淀为程序性记忆。记忆还应绑定 scope、工具版本、workspace revision 与过期策略。

#### 对多 Agent 工作台的启示

- **对应子系统：** orchestrator memory、worker memory、trajectory distiller、memory router

- **具体故障：** 恢复后重复规划；worker 获得局部经验但 orchestrator 委派错误；错误/过期轨迹污染相似任务。

- **架构原则：** 只从已验证成功轨迹提炼记忆；完整任务记忆给 orchestrator，子任务记忆按角色和上下文分发给 worker。

- **实现建议：** 在 finalize 后异步生成 ProcedureMemory(scope, task_fingerprint, tool_versions, workspace_revision, steps, artifact_manifest, verifier_receipt, expires_at)，检索时同时检查角色与兼容性。

- **验证测试 / 不变量：** 任何可注入 procedural memory 都必须引用可复核 verifier receipt；工具/schema/workspace 主版本不兼容时不得自动注入，过期记忆只能进入候选复核。

![Figure 1 / PDF 第 1 页：成功轨迹提炼与 orchestrator/worker 分层分配](../../papers/aamas2026-vlua1303/assets/figure1-legomem-architecture-p1.webp)

> Figure 1 / PDF 第 1 页：成功轨迹提炼与 orchestrator/worker 分层分配。© 原作者，仅用于本地研究评论。

![Tables 1–2 / PDF 第 2 页：三种团队与记忆放置消融](../../papers/aamas2026-vlua1303/assets/tables-memory-placement-p2.webp)

> Tables 1–2 / PDF 第 2 页：三种团队与记忆放置消融。© 原作者，仅用于本地研究评论。

## 调研记录

- 2026-07-24 10:15：[Agent 工作台架构论文雷达 · 2026-07-24 10:15](../../reports/2026-07-24/2026-07-24_10-15.html)（reports/2026-07-24/2026-07-24_10-15.html）
