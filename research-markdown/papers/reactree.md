---
title: "4. ReAcTree：把长任务拆成可单独失败和回退的子树"
paper_id: "reactree"
latest_research_at: "2026-07-23 09:25"
scope: "agent-workbench-architecture-v1"
---

# 4. ReAcTree：把长任务拆成可单独失败和回退的子树

> 本文由历史 HTML 研究报告转换而来；核验事实与工程推断以原始报告为准。

## 4. ReAcTree：把长任务拆成可单独失败和回退的子树

Jae-Woo Choi 等 · ETRI / UST · AAMAS 2026 · A 类 · 架构 95 / 质量 92 · [官方 proceedings](https://www.ifaamas.org/Proceedings/aamas2026/forms/contents.htm) · [DOI](https://doi.org/10.65109/UCGT7089) · [本地 PDF](../../papers/aamas2026-ucgt7089/paper.pdf)

**论文结论。** ReAcTree 不用一条不断膨胀的 ReAct 轨迹处理整个长任务，而是动态生成 agent tree。Agent node 负责一个局部 subgoal，并可继续展开；control-flow node 提供 sequence、fallback 与 parallel。episodic memory 按 subgoal 检索示例，working memory 只共享环境事实，从结构上隔离局部失败和上下文污染。

**核验事实。** 在 WAH-NL 上，Qwen 2.5 72B 的 ReAcTree+WM goal success 为 61%，ReAct+WM 为 31%。代价是同为 70B 时平均运行时间由 109.1 秒升至 198.6 秒、决策步数由 60.1 升至 75.2。39 个失败中，搜索 13、执行 12、歧义 10、错误展开 4；因此任务树没有自动解决探索不足、幻觉和错误分解。

**局限与采用判断。** 实验是具身模拟器中的自然语言动作，没有验证 daemon 重启后的持久恢复、跨服务事务、取消语义或真实 Artifact 提交。工作台采用时必须把树从 prompt 内结构升级为持久化状态机，并为每个 node 增加输入版本、租约、重试策略和输出证明。

- **对应子系统：** orchestrator、task DAG/state store、working memory、scheduler、fallback controller。

- **具体故障：** 单一轨迹被早期错误污染；一个子任务失败导致整轮重跑；并行子任务状态丢失；父任务在子输出缺失时提前完成。

- **架构原则：** 局部目标、局部上下文、局部重试；父节点完成由 control-flow 语义和所有必需子节点的 receipt 决定。

- **实现建议：** 持久化 node_id、parent_id、control_type、input_digest、lease、attempt、checkpoint、output_manifest；fallback 只在结构化 failure class 命中时转移。

- **验证测试 / 不变量：** sequence 不得跳过前驱；parallel 父节点只有全部 required child 提交后完成；进程在任意 node 中断后，恢复不得重复已确认副作用。

![ReAcTree 分层 Agent 树](../../papers/aamas2026-ucgt7089/assets/figure1-agent-tree-p2.webp)

> Figure 1 / PDF 第 2 页：Agent node 与 sequence/fallback/parallel 控制节点。

![ReAcTree 失败分类](../../papers/aamas2026-ucgt7089/assets/figure4-failures-p8.webp)

> Figure 4 / PDF 第 8 页：搜索与执行仍是主要失败源。

## 调研记录

- 2026-07-23 09:25：[Agent 工作台架构论文雷达 · 2026-07-23 09:25](../../reports/2026-07-23/2026-07-23_09-25.html)（reports/2026-07-23/2026-07-23_09-25.html）
