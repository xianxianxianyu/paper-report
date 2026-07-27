---
title: "Automatically Benchmarking LLM Code Agents through Agent-driven Annotation and Evaluation"
paper_id: "aamas2026-hjfb4234"
latest_research_at: "2026-07-23 18:07"
scope: "agent-workbench-architecture-v1"
---

# Automatically Benchmarking LLM Code Agents through Agent-driven Annotation and Evaluation

> 本文由历史 HTML 研究报告转换而来；核验事实与工程推断以原始报告为准。

#1 · PRDBench

### Automatically Benchmarking LLM Code Agents through Agent-driven Annotation and Evaluation

A 类

Lingyue Fu 等；上海交通大学、Meituan  AAMAS 2026 · Research Paper Track
2026-05-25  架构 97 / 质量 92

**准入：**A 类； AAMAS 2026 官方 proceedings 独立核验。 [来源](https://www.ifaamas.org/Proceedings/aamas2026/forms/contents.htm) · [准入证据](https://www.ifaamas.org/Proceedings/aamas2026/forms/contents.htm) · [本地 PDF](../../papers/aamas2026-hjfb4234/paper.pdf) · [代码 / 数据](https://github.com/AGI-Eval-Official/PRDBench)

核验事实： 论文把项目级编码任务从“给一段需求、看最终回答”改造成可执行的完成性契约：每个任务同时保留 PRD、criteria scheme、测试 Artifact 与参考实现，评估不只跑单元测试，还执行 shell 交互与文件内容、格式、目录结构比对。

论文设计： 核心流程先由 Agent 生成 scaffold 与 criteria scheme，再由人检查接口和预期输出，最后移除 scaffold，只保留需求与验收资产。EvalAgent 读取这些清单，调用文件、命令行、图像与 judge 工具，逐项产生结构化报告。这与工作台的“任务状态机 + Artifact manifest + 独立 verifier”几乎同构。

论文证据： 论文在 50 个真实 Python 项目、20 个领域、1,262 个评分点上测试多种 Agent。GPT-5 minimal agent 首轮平均通过率 55.81%，修复轮升至 60.15%；但 CodeX 从 56.23% 降至 50.24%，说明“获得错误报告后继续修改”并不天然单调改进。Agent-as-a-Judge 与人工在 282 个评分点上的一致率为 81.56%，文件比对项为 84.62%。

工程判断： 局限是 judge 仍可能错判，且基准集中于 Python；因此工程采用时，确定性检查应优先于模型判定。对已知问题 B，它给出的直接答案是：只有 manifest 中所有 required output 经存在性、格式、内容和可执行检查通过，任务状态才能从 running 进入 succeeded。

#### 对多 Agent 工作台的启示

- **对应子系统：** completion verifier、artifact manifest、tool sandbox、evaluation report store

- **具体故障：** Agent 中断或只写出部分文件，系统仍凭最终文本误报成功；修复轮破坏接口却继续推进状态。

- **架构原则：** 把“完成”定义为可执行 criteria scheme 的闭包，而不是模型停止生成；确定性检查先于 Agent-as-a-Judge。

- **实现建议：** 为每个任务生成 signed result manifest：required_artifacts、shell_assertions、file_comparisons、expected_hash/schema；独立 verifier 产出 immutable verification report 后才能提交成功。

- **验证测试 / 不变量：** task.status == succeeded ⇒ 每个 required_artifact 都有可解析对象、校验和、内容/结构断言与同一 run_id 的通过记录；验证失败不得覆盖最后一个已验证版本。

![Figure 1 / PDF 第 3 页：PRDBench 数据生产与人工检查闭环](../../papers/aamas2026-hjfb4234/assets/figure1-production-workflow-p3.webp)

> Figure 1 / PDF 第 3 页：PRDBench 数据生产与人工检查闭环。© 原作者，仅用于本地研究评论。

![Figure 3 + Table 3 / PDF 第 6 页：EvalAgent 工具链与主结果](../../papers/aamas2026-hjfb4234/assets/figure3-evaluation-results-p6.webp)

> Figure 3 + Table 3 / PDF 第 6 页：EvalAgent 工具链与主结果。© 原作者，仅用于本地研究评论。

## 调研记录

- 2026-07-23 18:07：[Agent 工作台架构论文雷达 · 2026-07-23 18:07](../../reports/2026-07-23/2026-07-23_18-07.html)（reports/2026-07-23/2026-07-23_18-07.html）
