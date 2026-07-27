---
title: "GroupDebate: Enhancing the Efficiency of Multi-Agent Debate Using Group Discussion"
paper_id: "groupdebate-enhancing-the-efficiency-of-multi-agent-debate-using-group-discussion"
latest_research_at: "2026-07-22 17:35"
scope: "historical"
---

# GroupDebate: Enhancing the Efficiency of Multi-Agent Debate Using Group Discussion

> 本文由历史 HTML 研究报告转换而来；核验事实与工程推断以原始报告为准。

89

## GroupDebate: Enhancing the Efficiency of Multi-Agent Debate Using Group Discussion

A 类 · 推荐  多智能体辩论  Token 效率

**作者：**Tongxuan Liu 等 8 人

**机构：**USTC、JD.com、CASIA、Beihang University

**Venue：**AAMAS 2026 Research Paper Track

**DOI：**10.65109/DSDX8860

**准入：**A 类；IFAAMAS 正式 proceedings 与 DOI

**arXiv：**2409.14051

[官方 PDF](https://www.ifaamas.org/Proceedings/aamas2026/pdfs/DSDX8860.pdf)[DOI](https://doi.org/10.65109/DSDX8860)[arXiv](https://arxiv.org/abs/2409.14051)[本地 PDF](../../papers/aamas2026-dsdx8860/paper.pdf)

**问题与方法。**全连接多轮辩论会让每个 Agent 反复读取所有输出，token 近似随 Agent 与轮次的交叉项膨胀。GroupDebate 把 M 个 Agent 分为 N 组：先组内辩论，再把各组最后摘要放入共享池，下一阶段跨组读取摘要；同时“forget”旧轮细节。作者推导 token 复杂度从 MAD 的二次交互项，变为组内项与阶段间摘要项的折中，并用组数和阶段数控制成本。

**已验证事实。**AAMAS 正式版使用 GPT-3.5、GPT-4、DeepSeek-R1-Distill-Qwen-32B、DeepSeek-R1、DeepSeek-V3，在 Arithmetic、GSM8K、MMLU、MATH、GPQA 上做五次独立零样本实验。相同 5 Agent、3 轮下，正式版报告 token 最大降幅依次为 34.8%/45.2%/46.9%/39.3%/30.6%。例如 GPT-4 的 MMLU：GD 为 83.7%、13.0k token，MAD 为 79.0%、20.0k；DeepSeek-R1 的 GPQA：GD 63.0%、72.9k，MAD 62.0%、148.2k。6 Agent、4 轮的 MMLU 中，3+3 分组得到 76.1%、20.3k，未分组 MAD 为 68.8%、36.0k。

**证据边界。**arXiv 页面仍展示早期版本的更高“51.7% token 降幅、25% accuracy 提升”，而 AAMAS 正式 PDF 摘要和主结果改为最高 46.9% 与 21.9%。本报告只使用正式 proceedings 数字；这不是可互换的同一组结果。会议版未提供可核验代码仓库。

**独立判断与局限。**分组加摘要是简单有效的通信拓扑压缩，且作者自己发现超过 4 轮后精度会下降、更多组不总是更好，这比“多 Agent 必然更强”的叙事可信。局限是最优 N、阶段数 S 尚未解决，token 仍显著高于单 Agent CoT；任务集中在可自动评分的推理题，不能证明在软件工程、调研或真实分工中仍保留关键少数意见。没有代码也限制了 prompt、停止条件和成本口径的复核。

![GroupDebate 流程](../../papers/aamas2026-dsdx8860/assets/figure4-groupdebate-p4.webp)

> Figure 4 所在页：组内讨论、共享摘要池和跨组阶段。来源：IFAAMAS 官方 PDF，第 4 页。© 原作者，仅用于本地研究评论。

![GroupDebate 主结果](../../papers/aamas2026-dsdx8860/assets/table1-results-p6.webp)

> Table 1 所在页：五种模型/任务的精度与 token 成本。来源：IFAAMAS 官方 PDF，第 6 页。© 原作者，仅用于本地研究评论。

## 调研记录

- 2026-07-22 17:35：[多智能体论文雷达 · 2026-07-22 17:35](../../reports/2026-07-22/2026-07-22_17-35.html)（reports/2026-07-22/2026-07-22_17-35.html）
