# Ubuntu 迁移说明

## 必须一起复制

请复制整个 `paperreport/`，不要只复制 `index.html` 或 `research-markdown/`。PDF、图片、报告、缓存和 Prompt 之间使用相对路径。

## 恢复顺序

1. 将项目放到 Ubuntu 的固定目录，例如 `~/work/paperreport`。
2. 在 Codex 中把该目录保存为项目，并确认任务工作目录就是项目根目录。
3. 使用 [LOOP_PROMPT.portable.md](LOOP_PROMPT.portable.md) 恢复 Loop；把 `PROJECT_ROOT` 解释为当前项目根目录，不要重新写死盘符。
4. 恢复为每 4 小时运行，并保留原模型与高推理强度。
5. 首次运行前执行 `node tools/build_portable_archive.mjs --check`；首次运行后再次执行，确认新报告进入首页和 Markdown。

## 迁移验收

- 浏览器直接打开项目根目录的 `index.html`，报告、Markdown、PDF 均可访问。
- `state/paper-cache.json`、`state/seen-papers.json`、`state/venue-scan-state.json` 和 `state/run-log.jsonl` 均存在。
- 随机打开至少三份报告，图片和本地 PDF 链接无 404。
- 新一轮完成后，首页报告数和 Markdown manifest 的生成时间发生变化。
