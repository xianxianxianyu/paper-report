---
title: "3. RocqStar：完成不是“输出了一段文本”，而是 proof checker 接受"
paper_id: "rocqstar"
latest_research_at: "2026-07-23 09:25"
scope: "agent-workbench-architecture-v1"
---

# 3. RocqStar：完成不是“输出了一段文本”，而是 proof checker 接受

> 本文由历史 HTML 研究报告转换而来；核验事实与工程推断以原始报告为准。

## 3. RocqStar：完成不是“输出了一段文本”，而是 proof checker 接受

Andrei Kozyrev、Nikita Khramov、Gleb Solovev、Anton Podkopaev · JetBrains Research · AAMAS 2026 · A 类 · 架构 96 / 质量 90 · [官方 proceedings](https://www.ifaamas.org/Proceedings/aamas2026/forms/contents.htm) · [DOI](https://doi.org/10.65109/ZQXK7747) · [本地 PDF](../../papers/aamas2026-zqxk7747/paper.pdf)

**论文结论。** RocqStar 把证明任务拆为检索、计划、执行与反思。自注意力 retriever 选择相近证明；pro/con/judge 产生并筛选计划；executor 通过 MCP server 调用 proof checker、上下文检查与搜索工具。连续五次错误后 critic 读取当前证明状态并触发检索和 replanning；每个计划有 20 次工具调用预算，失败后由 summarizer 把原因交给下一计划。

**核验事实。** MCP 工具不仅返回“失败”，还返回错误位置、错误前的有效 proof prefix 和剩余目标，因此恢复可以从已证明前缀继续。系统把 CoqPilot 基准中成功证明的比例从 51% 提高到 60%；论文报告检索器最高带来 28% 相对提升，多 Agent debate 总体提高约 20%，在复杂定理上接近翻倍。正式 proceedings 与 DOI 提供 A 类证据。

**局限与采用判断。** 评估集只有 300 个 IMM 项目定理，Rocq 的确定性 checker 是一个比通用文件任务更强的 oracle；debate 的收益不能直接外推到所有 Agent 工作流。真正可复用的是：工具返回结构化“有效前缀 + 剩余目标”，终态由外部 checker 独占写入。

- **对应子系统：** orchestrator、MCP/tool gateway、verification service、checkpoint store、failure summarizer。

- **具体故障：** 文件语法正确但语义不成立；验证调用错误被吞掉；每次失败从头执行；工具预算耗尽却仍标记完成。

- **架构原则：** checker 是终态权威；失败响应必须携带可恢复前缀和未满足 obligation；预算耗尽是 failed/needs-attention，不是 success。

- **实现建议：** 为 Artifact validator 统一返回 accepted、valid_prefix、remaining_obligations、diagnostics；checkpoint 绑定输入版本，replanner 只能从有效前缀继续。

- **验证测试 / 不变量：** succeeded ⇒ remaining_obligations=0 且 validator_version/input_digest/output_digest 全部固定；注入 checker 超时或 5xx 时不得降级为成功。

![RocqStar Agent 与 MCP 工作流](../../papers/aamas2026-zqxk7747/assets/figure1-agentic-workflow-p5.webp)

> Figure 2 / PDF 第 5 页：检索、计划辩论、MCP 执行与 critic 回路。

![RocqStar 实验表](../../papers/aamas2026-zqxk7747/assets/tables-results-p6.webp)

> Tables 1–3 / PDF 第 6 页：检索、Agent pipeline 与 debate 消融。

## 调研记录

- 2026-07-23 09:25：[Agent 工作台架构论文雷达 · 2026-07-23 09:25](../../reports/2026-07-23/2026-07-23_09-25.html)（reports/2026-07-23/2026-07-23_09-25.html）
