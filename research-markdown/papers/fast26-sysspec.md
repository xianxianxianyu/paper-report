---
title: "Sharpen the Spec, Cut the Code: A Case for Generative File System with SYSSPEC"
paper_id: "fast26-sysspec"
latest_research_at: "2026-07-24 14:41"
scope: "agent-workbench-architecture-v1"
---

# Sharpen the Spec, Cut the Code: A Case for Generative File System with SYSSPEC

> 本文由历史 HTML 研究报告转换而来；核验事实与工程推断以原始报告为准。

#1 · SYSSPEC

### Sharpen the Spec, Cut the Code: A Case for Generative File System with SYSSPEC

A 类

Qingyuan Liu 等；上海交通大学  FAST 2026 · Best Paper · Distinguished Artifact Award
2026-02-24  架构 100 / 质量 99

**准入：**USENIX FAST 2026 官方页面核验；同时获 Best Paper 与 Distinguished Artifact Award，代码页本轮返回 HTTP 200。 [来源](https://www.usenix.org/conference/fast26/presentation/liu-qingyuan) · [准入证据](https://www.usenix.org/conference/fast26/presentation/liu-qingyuan) · [本地 PDF](../../papers/fast26-sysspec/paper.pdf) · [代码 / 数据](https://github.com/LLMNativeOS/specfs-ae)

论文结论： 自然语言提示不足以约束文件系统这类长期演化的软件；SYSSPEC 用功能前置/后置条件和不变量、模块 rely-guarantee 接口、并发锁与顺序规范替代含混提示。

核心设计： SpecCompiler 先生成逻辑再补并发，SpecValidator 独立验证并以错误反馈重试，SpecAssistant 帮助编写规范；演化通过作用于规范的 DAG patch 传播到实现，避免局部补丁绕开旧不变量。

论文证据： 生成的 SPECFS 在数百项回归测试上达到与手写基线相当的正确性，并集成 10 个 Ext4 真实特性；论文还报告延迟分配 patch 使 xv6 编译场景的数据写入量下降 99.9%。

工程推断： 它不能直接证明任意工作台产物正确，但给出了问题 B 最可迁移的完成协议：Agent 输出只是候选，只有规格、清单、测试和不变量全部通过并原子发布后，任务才能变成 success。

#### 对多 Agent 工作台的启示

- **对应子系统：** completion contract、artifact store、transactional publisher、独立 validator、orchestrator

- **具体故障：** Agent 中断后文件缺失却误报成功；局部修补破坏旧约束；崩溃留下半提交版本或孤儿 Artifact。

- **架构原则：** 以机器可读规格和 patch DAG 为事实源；生成者与验证者分离；发布是一次可回滚的事务，不是聊天终止动作。

- **实现建议：** 定义 ArtifactSpec(expected_files, schemas, hashes, tests, preconditions, postconditions, invariants)，先在 staging 生成，独立验证器签发 receipt 后再 CAS/原子提升为可见版本。

- **验证测试 / 不变量：** published ⇒ manifest 闭包完整、每个对象 hash 匹配、所有测试/不变量通过；commit 前崩溃仍可读取旧版本且不存在无主对象。注入漏文件、坏 hash、验证器超时和提交中断，误成功率必须为 0。

![Figure 4 / PDF 第 6 页：规格、三类 Agent 与生成/验证闭环](../../papers/fast26-sysspec/assets/figure4-sysspec-overview-p6.webp)

> Figure 4 / PDF 第 6 页：规格、三类 Agent 与生成/验证闭环。© 原作者，仅用于本地研究评论。

![Figures 8–10 / PDF 第 12 页：patch DAG、生成准确率与验证结果](../../papers/fast26-sysspec/assets/figures8-10-sysspec-validation-p12.webp)

> Figures 8–10 / PDF 第 12 页：patch DAG、生成准确率与验证结果。© 原作者，仅用于本地研究评论。

## 调研记录

- 2026-07-24 14:41：[Agent 工作台架构论文雷达 · 2026-07-24 14:41](../../reports/2026-07-24/2026-07-24_14-41.html)（reports/2026-07-24/2026-07-24_14-41.html）
