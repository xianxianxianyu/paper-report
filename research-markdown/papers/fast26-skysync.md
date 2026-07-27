---
title: "SkySync: Accelerating File Synchronization with Collaborative Delta Generation"
paper_id: "fast26-skysync"
latest_research_at: "2026-07-24 14:41"
scope: "agent-workbench-architecture-v1"
---

# SkySync: Accelerating File Synchronization with Collaborative Delta Generation

> 本文由历史 HTML 研究报告转换而来；核验事实与工程推断以原始报告为准。

#2 · SkySync

### SkySync: Accelerating File Synchronization with Collaborative Delta Generation

A 类

Zhihao Zhang 等；厦门大学、阿里云、上海交通大学、清华大学  FAST 2026
2026-02-24  架构 98 / 质量 96

**准入：**USENIX FAST 2026 官方技术会议页面与 proceedings PDF 核验 A 类；论文未列专用开源仓库。 [来源](https://www.usenix.org/conference/fast26/presentation/zhang-zhihao) · [准入证据](https://www.usenix.org/conference/fast26/presentation/zhang-zhihao) · [本地 PDF](../../papers/fast26-skysync/paper.pdf)

论文结论： 跨云文件同步的大头并非网络，而是客户端和服务端重复计算 chunk checksum。SkySync 复用文件系统、块设备或存储系统已有的完整性元数据来生成 delta。

核心设计： 客户端与服务端先通过 HTTP 协议协商 checksum 列表、matching tokens 与 literal bytes；固定块和内容定义块各有一套增强版 rsync/dsync 路径，存储层 metadata extractor 与同步模块解耦。

论文证据： 两台阿里云跨数据中心主机间 RTT 35ms、500Mbps，五组 25.4–221.3GB 数据集；客户端比基线快 1.2–2.0 倍，服务器计算开销最高下降 89.3%，整体同步快 1.1–2.0 倍且网络流量相当。

工程推断： checksum 能证明字节一致，却不能单独解决稳定身份、权限或链接有效期。问题 A 需要在 delta 协议外再包一层 logical Artifact ID、版本和 capability manifest。

#### 对多 Agent 工作台的启示

- **对应子系统：** client sync、artifact store、sync protocol、integrity verifier、transfer cache、link resolver

- **具体故障：** 服务器文件存在，但客户端拿到旧版、残缺副本或已过期物理路径；两端 chunk 大小或 digest 算法不一致导致错误续传。

- **架构原则：** 身份与位置分离：delta 只负责传输，ArtifactID+version+digest 决定对象；协议先协商版本和校验算法，完成后显式 ack。

- **实现建议：** resolver 返回 ArtifactID、version、size、chunking、digest algorithm、checksum manifest 与 capability expiry；客户端写临时文件、逐块验证，整体验证后原子 rename 并回传 materialized receipt。

- **验证测试 / 不变量：** 本地物化只有在完整 digest 和 version 与 manifest 一致时可见；服务器不得以路径存在替代 downloadable 状态；断点续传的每个 chunk 都必须验证。监控 stale-link、digest-mismatch 与 resume-retry 率。

![Figure 4 / PDF 第 6 页：客户端—服务端协同 delta 架构](../../papers/fast26-skysync/assets/figure4-skysync-architecture-p6.webp)

> Figure 4 / PDF 第 6 页：客户端—服务端协同 delta 架构。© 原作者，仅用于本地研究评论。

![Figures 7–13 / PDF 第 11 页：客户端、服务端与总同步时间结果](../../papers/fast26-skysync/assets/figures7-13-skysync-results-p11.webp)

> Figures 7–13 / PDF 第 11 页：客户端、服务端与总同步时间结果。© 原作者，仅用于本地研究评论。

## 调研记录

- 2026-07-24 14:41：[Agent 工作台架构论文雷达 · 2026-07-24 14:41](../../reports/2026-07-24/2026-07-24_14-41.html)（reports/2026-07-24/2026-07-24_14-41.html）
