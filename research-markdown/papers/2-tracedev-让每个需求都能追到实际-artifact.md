---
title: "2. TraceDev：让每个需求都能追到实际 Artifact"
paper_id: "2-tracedev-让每个需求都能追到实际-artifact"
latest_research_at: "2026-07-23 13:41"
scope: "agent-workbench-architecture-v1"
---

# 2. TraceDev：让每个需求都能追到实际 Artifact

> 本文由历史 HTML 研究报告转换而来；核验事实与工程推断以原始报告为准。

## 2. TraceDev：让每个需求都能追到实际 Artifact

A 类 · ISSTA 2026  架构 98 · 质量 94  2026-07-20

**问题与背景。** 多 Agent 软件生成常把需求、设计和代码分散在不同对话与文件中。即便最终目录里出现若干文件，也很难判断每个功能点是否有实现、对应设计是否仍一致、测试是否覆盖预期行为。TraceDev 以 requirement traceability 为核心，不把共享长上下文当作唯一记忆载体。

**核心设计。** 系统包含 Requirement Refiner、Designer、Developer、Tester 和 Validator 五个角色。Validator 维护异构 traceability graph，把 use case、功能点、类图、序列图、代码实体和测试结果连接起来，并把局部子图作为后续 Agent 的结构化上下文。工程上最值得借鉴的不是角色数量，而是“每个产物都有稳定逻辑节点，每条生成关系都可查询并重新验证”。

**论文证据。** 两个数据集共 125 个 use case；TraceDev 在 ETOUR 与 SMOS 上分别报告 53.63% 与 56.82% success rate。消融中去掉 Tester 后 success rate 降至 13.92%，即使生成代码行数几乎不变；去掉 Validator 后 success rate 为 28.37%。这说明“文件数量或代码规模看起来完整”无法替代执行与跨 Artifact 一致性检查。

**局限与采用判断。** 数据集偏传统需求工程，生成仓库规模有限；Validator 仍参与 LLM 交互，并非完全独立的确定性证明。论文没有验证 daemon 重启、版本冲突、远端 URI 到本地路径的物化或权限过期。工作台应把 trace graph 作为 Artifact manifest 的结构骨架，再补上哈希、版本、物化和权限状态。

- **对应子系统：** artifact store、traceability graph、completion verifier、shared context、client link resolver

- **具体故障：** 问题 A：服务器文件存在但客户端链接未绑定正确版本；问题 B：部分需求没有实际文件节点却仍进入成功状态。

- **架构原则：** 路径不是身份。使用稳定逻辑 ID 表示 Artifact，以显式边描述 requirement → design → code → test 的 provenance。

- **实现建议：** manifest 节点增加 `artifact_id/version/content_hash/server_uri/local_path/materialization_state`；客户端只通过 resolver 物化，任务完成前对 expected node 集合做闭包检查。

- **验证测试 / 不变量：** 每个已接受需求节点至少有一个可解析、哈希一致且测试通过的文件节点；随机抽样远端 Artifact 在客户端物化后字节哈希必须一致。

![TraceDev 多 Agent 架构](../../papers/2607.18886/assets/figure2-architecture-p6.webp)

> Figure 2 / PDF 第 6 页：五个角色围绕 traceability graph 交换结构化上下文。© 原作者，仅用于本地研究评论。

![TraceDev 消融结果](../../papers/2607.18886/assets/figure8-ablation-p16.webp)

> Figure 8 / PDF 第 16 页：代码规模接近不代表可执行完成，Tester 与 Validator 对完成性影响显著。© 原作者，仅用于本地研究评论。

来源：[arXiv](https://arxiv.org/abs/2607.18886) · [ISSTA 2026 官方 Research Papers 页面](https://conf.researchr.org/details/issta-2026/issta-2026-research-papers/80/TraceDev-A-Traceability-Driven-Multi-Agent-Framework-for-Requirement-to-Code-Develop) · [本地 PDF](../../papers/2607.18886/paper.pdf)

## 调研记录

- 2026-07-23 13:41：[Agent 工作台架构论文雷达 · 2026-07-23 13:41](../../reports/2026-07-23/2026-07-23_13-41.html)（reports/2026-07-23/2026-07-23_13-41.html）
