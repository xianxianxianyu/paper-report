---
title: "1. RECEIPT：把 Agent 结果当“候选”，把可重放证据当“提交”"
paper_id: "receipt"
latest_research_at: "2026-07-23 09:25"
scope: "agent-workbench-architecture-v1"
---

# 1. RECEIPT：把 Agent 结果当“候选”，把可重放证据当“提交”

> 本文由历史 HTML 研究报告转换而来；核验事实与工程推断以原始报告为准。

## 1. RECEIPT：把 Agent 结果当“候选”，把可重放证据当“提交”

Muxi Lyu、Karen Shieh、Yiwei Hou、Hao Wang、Koushik Sen、David Wagner · UC Berkeley · 2026-07-20 · 预印本 · B 类 · [arXiv](https://arxiv.org/abs/2607.18575) · [B 类官方证据](https://vcresearch.berkeley.edu/faculty/david-wagner) · [本地 PDF](../../papers/2607.18575/paper.pdf)

**论文结论。** 白盒安全 Agent 可以修改源代码、数据库、浏览器状态或验证脚本，因此“Agent 运行了检查并说成功”并不构成可信完成。RECEIPT 将探索环境视为不可信，只允许 Agent 通过一个结构化 PoC 接口提交 attacker script、victim URL 和受限 victim actions；独立验证环境从干净快照启动，在攻击者与受害者角色分离的条件下重放，并以浏览器执行 sentinel 绑定最终判定。

**核验事实。** 论文覆盖 95 个真实开源 Web 应用。未知漏洞组中，RECEIPT 报告 30 个发现且全部为真阳性，其中 24 个此前未知、12 个已被维护者确认；相同 Agent 自判的 27 个报告只有 10 个真阳性，且仅 4 个无需人工修复即可重放。已知漏洞组的标注 CVE 恢复率为 36%，真实漏洞检测率为 49%。消融显示只增加浏览器判定反而会被操纵；环境隔离、PoC 约束、角色分离和 verdict binding 缺一不可。

**局限与采用判断。** 当前 verifier 针对 XSS、依赖 headless Chromium，只使用 Claude Code + Claude Opus 4.6；角色配置错误仍可产生错误结论，外部 WAF 等部署防御也未纳入。可迁移的不是 XSS 细节，而是“探索与验证隔离、单向结构化提交、干净环境重放、可观测完成信号”这一完成协议。

- **对应子系统：** Agent runtime、tool sandbox、artifact verifier、completion contract、provenance store。

- **具体故障：** Agent 中断后没有生成预期文件，却凭最后一条文本或退出码误报成功；Agent 在探索环境中临时造出文件或修改校验器，让自检通过。

- **架构原则：** 生成者不能批准自己的结果；探索状态不能直接进入验收；终态必须绑定独立重放得到的副作用证据与可复现 Artifact。

- **实现建议：** Agent 只写 staging manifest（逻辑 ID、预期哈希/大小、验证配方、权限角色）；verifier 在新 sandbox 中按 manifest 重放，生成 signed receipt 后，由事务一次性发布 Artifact 与 succeeded。

- **验证测试 / 不变量：** 没有 verifier receipt 的任务永远不能进入 succeeded；删除探索环境后仍能重放得到同一 Artifact 哈希；篡改文件、角色、验证脚本或副作用目标时必须 fail closed。

![RECEIPT 探索与验证隔离架构](../../papers/2607.18575/assets/figure3-architecture-p4.webp)

> Figure 3 / PDF 第 4 页：探索与验证只通过结构化 PoC 连接。

![RECEIPT 验证机制消融](../../papers/2607.18575/assets/table4-ablation-p9.webp)

> Table IV / PDF 第 9 页：单一机制不足，完整边界才达到零误报。

## 调研记录

- 2026-07-23 09:25：[Agent 工作台架构论文雷达 · 2026-07-23 09:25](../../reports/2026-07-23/2026-07-23_09-25.html)（reports/2026-07-23/2026-07-23_09-25.html）
