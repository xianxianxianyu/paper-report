---
title: "Parallelized Planning-Acting for Multi-Agent LLM Systems in Minecraft"
paper_id: "parallelized-planning-acting-for-multi-agent-llm-systems-in-minecraft"
latest_research_at: "2026-07-22 17:35"
scope: "historical"
---

# Parallelized Planning-Acting for Multi-Agent LLM Systems in Minecraft

> 本文由历史 HTML 研究报告转换而来；核验事实与工程推断以原始报告为准。

91

## Parallelized Planning-Acting for Multi-Agent LLM Systems in Minecraft

A 类 · 推荐  具身协作  运行时架构

**作者：**Yaoru Li, Shunyu Liu, Tongya Zheng, Li Sun, Mingli Song

**机构：**Zhejiang University、NTU、Hangzhou City University

**Venue：**AAMAS 2026 Research Paper Track

**DOI：**10.65109/EXAJ9853

**准入：**A 类；IFAAMAS 正式 proceedings 与 DOI

**arXiv：**2503.03505

[官方 PDF](https://www.ifaamas.org/Proceedings/aamas2026/pdfs/EXAJ9853.pdf)[DOI](https://doi.org/10.65109/EXAJ9853)[arXiv](https://arxiv.org/abs/2503.03505)[官方仓库](https://github.com/zju-vipa/odyssey)[本地 PDF](../../papers/aamas2026-exaj9853/paper.pdf)

**问题与方法。**许多 LLM Agent 先计划、再执行，LLM 延迟期间环境继续变化。该系统为每个 Agent 拆出 planning thread 和 acting thread：规划线程读取观察、团队聊天与当前动作，把最新提案写入单槽 action buffer；执行线程运行技能，并接受由 LLM 发出的 interrupt/restart。集中式 memory 每秒更新观察、聊天与动作史，手工 DAG 技能库则递归处理采集和合成依赖，覆盖 790 多种物品。

**已验证事实。**在 8 个资源采集任务上，3 Agent 相对单 Agent 把 Diamond Armor 平均时间从 28.3±6.1 分钟降到 13.7±4.1，Transport System 从 37.8±12.6 降到 22.0±10.1。Boss combat 每个设置 12 次：Ender Dragon 在 3/5/10/20 Agent 下成功率为 0%/41.7%/91.7%/100%；Wither 为 41.7%/75%/100%/100%。递归分解消融后，石器、铁器、钻石任务成功率均降为 0。视觉观察在 10 Agent 时明显更差，例如 Wither 从文本的 100% 降至 66.7%，Ender Dragon 从 91.7% 降至 50%。

**作者主张。**作者把 PVP 中的优势归因于中断机制可即时换目标、回血和沟通，并认为规划—执行重叠可隐藏 LLM 延迟。官方 GitHub 仓库明确宣布已开放与该论文对齐的 Multi-Agent Framework 和技能库，当前仓库有实质安装与任务说明。

**独立判断与局限。**双线程、可抢占执行、最新值覆盖队列是可迁移的 Agent runtime 模式；但实验只使用 Qwen-Plus/Qwen-VL-Plus，且高层技能 DAG 自动承担了大量规划工作。资源与 boss 结果混合了多 Agent、并行调度、集中记忆和强手工技能库的贡献，缺少与最新 Minecraft MAS 的完整等预算对比。集中式 memory 与共享服务器在更大规模也可能成为一致性和吞吐瓶颈。

![并行规划执行架构](../../papers/aamas2026-exaj9853/assets/figure1-architecture-p3.webp)

> Figure 1 所在页：双线程、action buffer、集中记忆和技能 DAG。来源：IFAAMAS 官方 PDF，第 3 页。© 原作者，仅用于本地研究评论。

![Boss 战结果](../../papers/aamas2026-exaj9853/assets/table2-boss-results-p7.webp)

> Table 2 所在页：三类 Boss、不同 Agent 数的 12 次试验。来源：IFAAMAS 官方 PDF，第 7 页。© 原作者，仅用于本地研究评论。

## 调研记录

- 2026-07-22 17:35：[多智能体论文雷达 · 2026-07-22 17:35](../../reports/2026-07-22/2026-07-22_17-35.html)（reports/2026-07-22/2026-07-22_17-35.html）
