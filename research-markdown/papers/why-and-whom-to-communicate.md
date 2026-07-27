---
title: "Why and Whom to Communicate?"
paper_id: "why-and-whom-to-communicate"
latest_research_at: "2026-07-22 17:35"
scope: "historical"
---

# Why and Whom to Communicate?

> 本文由历史 HTML 研究报告转换而来；核验事实与工程推断以原始报告为准。

94

## Why and Whom to Communicate?

A 类 · 最高推荐  MARL  通信成本

**作者：**Yi-Yu Lin, Jiahao Zhang, Xiao-Jun Zeng

**机构：**University of Manchester；Huawei Technologies

**Venue：**AAMAS 2026 Research Paper Track

**DOI：**10.65109/TAYO7266

**准入：**A 类；IFAAMAS 正式 proceedings 与 DOI

**日期：**2026-05-25

[官方 PDF](https://www.ifaamas.org/Proceedings/aamas2026/pdfs/TAYO7266.pdf)[DOI](https://doi.org/10.65109/TAYO7266)[本地 PDF](../../papers/aamas2026-tayo7266/paper.pdf)

**问题与方法。**现有多智能体通信常以固定拓扑、门控阈值、预算或 reward penalty 控制开销，但它们没有真正回答“这一条消息为什么值得发”。COBE 把团队回报和通信占用设为两个一等目标：通信策略预测发送意图的长期收益与成本，在当前 on-policy batch 上构造经验 Pareto front，再用曲率选择 knee point，动态决定给谁发、何时发。Actor、集中式 critic 与离散通信门通过 PPO、GAE 和 straight-through Gumbel-Sigmoid 联合训练。

**已验证事实。**论文在 Cooperative Navigation、Predator-Prey 和 Traffic Junction 上对比 CommFormer、IC3Net、I2C、MAGIC、TarMAC 五个开放基线。COBE 在 CN 取得 −6.2±0.6 reward、39%±1.9% 通信，I2C 为 −7.3±1.2、66%±5.7%；在 PP 为 −7.2±0.7、38%±2.1%，I2C 为 −9.5±1.0、72%±2.5%。Traffic Junction medium/hard 分别只用 33%/36% 通信，reward 为 −2.8/−3.7。相同约 40% 通信下，双目标 COBE 的 CN reward −6.2，固定预算版本为 −7.8，说明改进不只是“少发消息”。

**作者主张。**作者把曲率 knee point 解释为单位通信成本带来最大边际价值的位置，并主张这消除了人工调权重/预算。消融支持该方向：在 PP 中，中位点启发式以 47% 通信取得 −7.3，COBE 以 38% 取得 −7.2；但“无需调参”仍是相对说法，模型、训练和前沿估计本身仍有设计选择。

**独立判断与局限。**这是本轮最清晰的通信控制原语，可迁移到带网络费、延迟或隐私成本的 Agent 平台。但三个环境都较小且结构简单，通信成本被归一化为同质有向边比例，没有真实带宽、延迟、丢包、异构消息大小或 critic 失真；论文也未给出可核验代码仓库。它证明的是合成 MARL 环境中的优良前沿，不是生产 Agent 网络的即插即用策略。

![COBE 架构页](../../papers/aamas2026-tayo7266/assets/figure1-cobe-p3.webp)

> Figure 1 所在页：COBE 架构与通信目标形成。来源：IFAAMAS 官方 PDF，第 3 页。© 原作者，仅用于本地研究评论。

![COBE 主结果页](../../papers/aamas2026-tayo7266/assets/table1-results-p6.webp)

> Table 1 所在页：三类环境 reward 与 Comm% 主结果。来源：IFAAMAS 官方 PDF，第 6 页。© 原作者，仅用于本地研究评论。

## 调研记录

- 2026-07-22 17:35：[多智能体论文雷达 · 2026-07-22 17:35](../../reports/2026-07-22/2026-07-22_17-35.html)（reports/2026-07-22/2026-07-22_17-35.html）
