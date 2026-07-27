# Agent Workbench Architecture Research

面向多 Agent 工作台架构优化的离线论文知识库。重点覆盖 Agent runtime、Artifact 生命周期、客户端—服务器同步、持久化工作流、完成性验证、故障恢复与可观测性；强化学习与 MARL 论文不进入当前研究范围。

## 直接使用

浏览器打开 [`index.html`](index.html) 即可使用首页搜索和访问所有内容，不需要启动服务或安装依赖。

- `reports/`：每轮完整 HTML 研究报告。
- `research-markdown/`：按轮次、去重论文和深度文章整理的 Markdown 镜像。
- `papers/`：正式 PDF 与报告引用的关键图。
- `state/`：Paper Cache、去重记录、顶会扫描进度和运行日志。
- `automation-backup/`：Loop Prompt、可移植 Prompt 与 Ubuntu 恢复说明。
- `tools/build_portable_archive.mjs`：统一重建首页、Markdown 和迁移资料。

## 更新归档

每轮 Loop 完成报告和状态写入后运行：

```bash
node tools/build_portable_archive.mjs
```

构建器会扫描已有报告、对论文去重、转换 Markdown、刷新首页，并检查它生成的全部本地链接。结果写入 `research-markdown/build-report.json`。

## Ubuntu 迁移

请复制或克隆整个仓库，而不是只复制首页。完整恢复步骤见 [`automation-backup/UBUNTU_MIGRATION.md`](automation-backup/UBUNTU_MIGRATION.md)，恢复 Loop 时使用 [`automation-backup/LOOP_PROMPT.portable.md`](automation-backup/LOOP_PROMPT.portable.md)。

## 数据边界

仓库保留正式 PDF、精选论文图片和研究状态；arXiv 分类抓取页、候选 PDF 副本、论文全文提取缓存、解包源码与字节码均属于可再生中间产物，通过 `.gitignore` 排除。
