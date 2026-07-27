---
title: "5. STREAMBUS：让远端文件的“可执行可用性”成为传输语义"
paper_id: "streambus"
latest_research_at: "2026-07-23 09:25"
scope: "agent-workbench-architecture-v1"
---

# 5. STREAMBUS：让远端文件的“可执行可用性”成为传输语义

> 本文由历史 HTML 研究报告转换而来；核验事实与工程推断以原始报告为准。

## 5. STREAMBUS：让远端文件的“可执行可用性”成为传输语义

Jun Lu、Jialin Li、Yaoxue Zhang、Ju Ren · NSDI 2026 · A 类 · 架构 93 / 质量 91 · [官方会议页](https://www.usenix.org/conference/nsdi26/presentation/lu-jun) · [本地 PDF](../../papers/nsdi26-streambus/paper.pdf)

**论文结论。** STREAMBUS 在文件系统下方提供只读 semantic virtual bus，让未修改应用直接从远端存储执行。page fault 或 read 触发 fast path 同步请求当前块；slow path 通过独立持久连接异步接收预测块。服务端以 thread-aware Markov model 预测访问序列，客户端把结果写入 page cache，从而把“远端存在”转化为“当前执行点可用”。

**核验事实。** 桌面端相对 NFS 的 per-page latency 最多改善 3×，常见场景比本地 NVMe 低 15%–40%；移动端多数应用相对本地启动额外开销为 23.7%–36.9%，但 WPS 达 105%。桌面总启动时间相对下载—安装模式减少 45.2%–78.7%，移动端减少 36.9%–80.4%；10–30 ms RTT 下相对 NFS 有 1.5–2× 启动加速。

**局限与采用判断。** 评估聚焦启动阶段，文件系统只读，服务端模型与客户端 cache 的版本一致性、断点续传、写入提交、权限过期和内容哈希协议都不是论文贡献。它适合启发问题 A 的“控制通道 + 数据通道 + 可用性确认”，但工作台必须额外加入不可变 Artifact identity 与完整性校验。

- **对应子系统：** artifact store、link resolver、client materializer、prefetch/cache layer、remote workspace mount。

- **具体故障：** 服务端文件存在但客户端链接指向旧版本；UI 有路径但本地块未物化；弱网下打开半成品；缓存命中错误版本。

- **架构原则：** 路径只是视图，逻辑 Artifact ID + version/digest 才是身份；控制通道传 manifest，数据通道按需传块；可见性在内容校验后提交。

- **实现建议：** resolver 返回 artifact://id@version 与 manifest；客户端 fast path 拉取当前必需块，slow path 预取后续块；临时文件完成哈希与长度校验后再原子替换稳定本地路径。

- **验证测试 / 不变量：** 本地 link target 的 digest 必须等于 manifest；缺块、旧版本、权限过期或断网时不得返回“可打开”；重复下载和恢复必须得到同一最终字节序列。

![STREAMBUS 客户端服务端架构](../../papers/nsdi26-streambus/assets/figure2-architecture-p5.webp)

> Figure 2 / PDF 第 5 页：虚拟存储总线、fast/slow path 与预测器。

![STREAMBUS 启动性能](../../papers/nsdi26-streambus/assets/figure10-results-p11.webp)

> Figures 10–11 / PDF 第 11 页：桌面与移动端启动时间。

## 调研记录

- 2026-07-23 09:25：[Agent 工作台架构论文雷达 · 2026-07-23 09:25](../../reports/2026-07-23/2026-07-23_09-25.html)（reports/2026-07-23/2026-07-23_09-25.html）
