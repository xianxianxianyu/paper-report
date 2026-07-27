---
title: "Reputation as a Solution to Cooperation Collapse in LLM-based MASs"
paper_id: "reputation-as-a-solution-to-cooperation-collapse-in-llm-based-mass"
latest_research_at: "2026-07-22 17:35"
scope: "historical"
---

# Reputation as a Solution to Cooperation Collapse in LLM-based MASs

> 本文由历史 HTML 研究报告转换而来；核验事实与工程推断以原始报告为准。

93

## Reputation as a Solution to Cooperation Collapse in LLM-based MASs

A 类 · 强烈推荐  可靠性  Agent 社会

**作者：**Siyue Ren 等 8 人

**机构：**Northwestern Polytechnical University、Kyushu University、SCUT、Shanghai AI Laboratory 等

**Venue：**AAMAS 2026 Research Paper Track

**DOI：**10.65109/UEHN4980

**准入：**A 类；IFAAMAS 正式 proceedings 与 DOI

**arXiv：**2505.05029

[官方 PDF](https://www.ifaamas.org/Proceedings/aamas2026/pdfs/UEHN4980.pdf)[DOI](https://doi.org/10.65109/UEHN4980)[arXiv](https://arxiv.org/abs/2505.05029)[代码](https://github.com/RGB-0000FF/RepuNet)[本地 PDF](../../papers/aamas2026-uehn4980/paper.pdf)

**问题与方法。**RepuNet 处理的不是无利益冲突的“协调”，而是个体理性可能摧毁集体收益的合作困境。每个 Agent 保存自我信誉和同伴信誉，直接相遇或间接 gossip 触发 LLM 更新；信誉又控制未来连边、断边和伙伴选择。这个双层闭环把 Agent 行为和社会网络共同作为状态，而不是只在 prompt 中添加“请合作”。

**已验证事实。**实验使用 20 个 GPT-4o mini Agent，在 Prisoner’s Dilemma、自愿节能参与、投资信任三个场景各重复 5 次。完整 RepuNet 在最后五轮的合作/参与/履约率为 0.93±0.04、0.85±0.03、0.98±0.02；完全去掉 RepuNet 后为 0.09±0.07、0.19±0.06、0.17±0.08。只去掉信誉时降到 0.46/0.29/0.26，去掉 gossip 仍有 0.90/0.81/0.96，说明信誉状态与伙伴选择是主因，gossip 只是增益。论文还报告约 90% gossip 为正向。

**作者主张。**作者认为信誉使合作 Agent 形成簇、剥削者被社会隔离，并让个体为维护声誉自我约束。会议正文还称在三种 LLM 上做了稳健性检查，但具体附录仅在 arXiv 版，正式 9 页版本不足以独立复核全部跨模型结果。

**独立判断与局限。**可复现代码和强消融使它成为本轮最扎实的 LLM-Agent 可靠性论文之一；然而 20 个模拟 Agent、五次运行仍很小，信誉内容由同一类 LLM 生成和解释，未测试伪身份、串谋、诽谤、Sybil、信誉冷启动或跨任务迁移。生产系统要采用时，应把信誉视为可审计的受攻击状态，不能直接让自然语言 gossip 决定权限或交易。

![RepuNet 架构页](../../papers/aamas2026-uehn4980/assets/figure1-repunet-p2.webp)

> Figure 1 所在页：Agent 信誉与网络演化双层闭环。来源：IFAAMAS 官方 PDF，第 2 页。© 原作者，仅用于本地研究评论。

![RepuNet 消融结果](../../papers/aamas2026-uehn4980/assets/table1-ablation-p8.webp)

> Table 1 所在页：三个合作困境的核心消融。来源：IFAAMAS 官方 PDF，第 8 页。© 原作者，仅用于本地研究评论。

## 调研记录

- 2026-07-22 17:35：[多智能体论文雷达 · 2026-07-22 17:35](../../reports/2026-07-22/2026-07-22_17-35.html)（reports/2026-07-22/2026-07-22_17-35.html）
