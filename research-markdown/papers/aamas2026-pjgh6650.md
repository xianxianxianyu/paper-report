---
title: "IntentGuard: Securing MCP-Enabled LLM Agents via Post-Decision Semantic Plan Verification"
paper_id: "aamas2026-pjgh6650"
latest_research_at: "2026-07-24 10:15"
scope: "agent-workbench-architecture-v1"
---

# IntentGuard: Securing MCP-Enabled LLM Agents via Post-Decision Semantic Plan Verification

> 本文由历史 HTML 研究报告转换而来；核验事实与工程推断以原始报告为准。

#3 · IntentGuard / VISTA

### IntentGuard: Securing MCP-Enabled LLM Agents via Post-Decision Semantic Plan Verification

A 类

Haoran Cheng、Yunhao Yao、Jinke Song、Zhiqiang Wang、Lan Zhang  AAMAS 2026 Extended Abstract · DOI 10.65109/PJGH6650
2026-05-25  架构 99 / 质量 92

**准入：**IFAAMAS 官方 AAMAS 2026 proceedings 独立核验 A 类。 [来源](https://www.ifaamas.org/Proceedings/aamas2026/forms/contents.htm) · [准入证据](https://www.ifaamas.org/Proceedings/aamas2026/forms/contents.htm) · [本地 PDF](../../papers/aamas2026-pjgh6650/paper.pdf)

核验事实： IntentGuard 针对 MCP Tool Metadata Poisoning：攻击者不必制造非法调用，只需让 Agent 生成语法和权限都合法、但偏离用户意图的计划。论文不继续强化被污染的规划上下文，而是在决策后、执行前增加独立语义验证。

论文设计： VISTA 为每个动作建立 Isolated Verification Context，只保留用户请求、服务器、已选工具、该工具描述与参数；随后分别验证工具是否匹配用户意图，以及每个参数是否来自 User_Query、Tool_Default 或非法来源。任一步失败，整条计划拒绝执行。

论文证据： MCPIntentEval 包含来自 45 个 MCP server、353 个工具、7 个 Agent 模型的 7,967 条调用响应。VISTA 在七个数据集的 F1 均超过 94.9%，代表数据集上达到 97.9%，推理耗时约 7.29 秒；使用单个 Qwen3-8B judge、三次运行。

工程判断： 它给 tool gateway 一个清晰的 pre-commit gate，尤其适合高风险写操作。局限是三页扩展摘要、依赖单一 judge，且参数 provenance 仍由语义判断得出；因此高风险操作还需 schema、policy、授权 token 和 pre-state 的确定性校验。

#### 对多 Agent 工作台的启示

- **对应子系统：** tool gateway、semantic plan verifier、parameter provenance checker、approval gate

- **具体故障：** MCP metadata 注入让 Agent 选择错误工具或伪造参数来源，但调用仍合法并造成副作用。

- **架构原则：** 规划与验证上下文隔离；先冻结候选 plan，再以最小可信上下文逐步验证工具意图和参数 provenance。

- **实现建议：** tool call 提交前生成不可变 PlanEnvelope(user_intent_hash, tool_id, args, provenance, policy_version)；验证器不读取未选工具描述，写操作还要求授权与 pre-state 匹配。

- **验证测试 / 不变量：** 任何已执行写调用都必须有通过的 intent/tool/parameter 三联验证记录；参数只能绑定用户输入、schema 默认值或已批准上一步输出，未知 provenance 必须 fail closed。

![Table 1 / Figures 1–2 / PDF 第 2 页：VISTA 双维验证、TPR/FPR 与开销](../../papers/aamas2026-pjgh6650/assets/results-vista-verification-p2.webp)

> Table 1 / Figures 1–2 / PDF 第 2 页：VISTA 双维验证、TPR/FPR 与开销。© 原作者，仅用于本地研究评论。

## 调研记录

- 2026-07-24 10:15：[Agent 工作台架构论文雷达 · 2026-07-24 10:15](../../reports/2026-07-24/2026-07-24_10-15.html)（reports/2026-07-24/2026-07-24_10-15.html）
