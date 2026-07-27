---
title: "5. ProcLLM：子任务只有在 verifier 通过后才允许出队"
paper_id: "procllm"
latest_research_at: "2026-07-22 18:31"
scope: "agent-workbench-architecture-v1"
---

# 5. ProcLLM：子任务只有在 verifier 通过后才允许出队

> 本文由历史 HTML 研究报告转换而来；核验事实与工程推断以原始报告为准。

## 5. ProcLLM：子任务只有在 verifier 通过后才允许出队

Vincent Hsiao、Mark Roberts、Leslie Smith · AAMAS 2026 · A 类 · [官方 DOI](https://doi.org/10.65109/VEVZ5917) · [本地 PDF](../../papers/aamas2026-vevz5917/paper.pdf)

**论文结论。** ProcLLM 用 HTN task/method 表达程序性知识，并把文件环境划成只读 Request/ProblemSpec/ToolsSpec 与可写 Notes/Answer/Solver。Agent 的 read/write/append/verify 都是显式动作；当前任务只有 verifier 返回真时才从待办栈弹出，超过 horizon 则明确超时。

**核验事实。** 人工 HTN 显著改善 Travel 子任务：Nemotron-70B 在无任务网络时三个子任务得分约为 .023/0/0，加入人工任务网络后约为 .535/.419/.116；GPT-oss-120B 从全 0 提升到约 .814/.605/.395。论文也记录了反复读取 Request/ProblemSpec 直到超时、走捷径生成错误答案、因沙箱过弱而尝试安装依赖等失败。论文形式化中使用 MDP/policy/reward 描述，但没有进行强化学习训练，因此不触发本轮 RL 硬排除。

**工程推断。** “模型说完成”只是候选终态。每种工作流要声明 required artifacts、schema、semantic verifier 与最大步数；输出 manifest 连同任务终态原子提交。工具权限必须在执行层强制，不能依赖 prompt 告知 Agent 不要越界。

- **对应子系统：** 持久化工作流编排器、Artifact 网关、完成性验证器、工具沙箱。

- **具体故障：** Answer 不存在或错误却宣告完成；Agent 反复读取无进展直至静默终止；尝试安装包或写出允许路径。

- **架构原则：** 验证通过才出队；超时是显式失败终态；权限由工具层执行；任务状态与 Artifact manifest 原子提交。

- **实现建议：** HTN/状态机节点持久化 pending/running/verifying；required artifact 定义 path、schema、hash 与 verifier；每步记录 progress fingerprint，无变化达到阈值即中断并归因。

- **验证测试 / 不变量：** required artifact 不存在、schema/语义验证失败时任务绝不能离开 pending/verifying；达到最大 horizon 必须是 timeout 而非 success；所有写路径满足 allowlist；终态引用的 Artifact 哈希与 manifest 一致。

![ProcLLM 系统架构所在 PDF 页面](../../papers/aamas2026-vevz5917/assets/figure2-system-p5.webp)

> 任务网络、文件环境与显式验证动作。

![ProcLLM 实验结果所在 PDF 页面](../../papers/aamas2026-vevz5917/assets/figure4-results-p7.webp)

> 不同模型与任务网络条件下的完成表现。

## 调研记录

- 2026-07-22 18:31：[Agent 工作台架构论文雷达 · 2026-07-22 18:31](../../reports/2026-07-22/2026-07-22_18-31.html)（reports/2026-07-22/2026-07-22_18-31.html）
