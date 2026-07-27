import fs from "node:fs";
import os from "node:os";
import path from "node:path";

const root = process.cwd();
const reportsDir = path.join(root, "reports");
const blogsDir = path.join(root, "blogs");
const papersDir = path.join(root, "papers");
const markdownRoot = path.join(root, "research-markdown");
const markdownReportsDir = path.join(markdownRoot, "reports");
const markdownPapersDir = path.join(markdownRoot, "papers");
const markdownBlogsDir = path.join(markdownRoot, "blogs");
const backupDir = path.join(root, "automation-backup");
const generatedAt = new Date().toISOString();

for (const dir of [
  markdownRoot,
  markdownReportsDir,
  markdownPapersDir,
  markdownBlogsDir,
  backupDir,
]) {
  fs.mkdirSync(dir, { recursive: true });
}

function walk(dir, predicate = () => true) {
  if (!fs.existsSync(dir)) return [];
  const files = [];
  for (const entry of fs.readdirSync(dir, { withFileTypes: true })) {
    const fullPath = path.join(dir, entry.name);
    if (entry.isDirectory()) files.push(...walk(fullPath, predicate));
    else if (predicate(fullPath)) files.push(fullPath);
  }
  return files.sort((a, b) => a.localeCompare(b));
}

function toPosix(value) {
  return value.split(path.sep).join("/");
}

function fromRoot(filePath) {
  return toPosix(path.relative(root, filePath));
}

function htmlEscape(value) {
  return String(value)
    .replaceAll("&", "&amp;")
    .replaceAll("<", "&lt;")
    .replaceAll(">", "&gt;")
    .replaceAll('"', "&quot;")
    .replaceAll("'", "&#39;");
}

function decodeEntities(value) {
  const named = {
    amp: "&",
    lt: "<",
    gt: ">",
    quot: '"',
    apos: "'",
    nbsp: " ",
    ndash: "–",
    mdash: "—",
    hellip: "…",
    middot: "·",
    copy: "©",
    times: "×",
    ge: "≥",
    le: "≤",
    rarr: "→",
  };
  return String(value)
    .replace(/&#x([0-9a-f]+);/gi, (_, hex) =>
      String.fromCodePoint(Number.parseInt(hex, 16)),
    )
    .replace(/&#([0-9]+);/g, (_, number) =>
      String.fromCodePoint(Number.parseInt(number, 10)),
    )
    .replace(/&([a-z]+);/gi, (match, name) => named[name] ?? match);
}

function stripTags(value) {
  return decodeEntities(
    String(value)
      .replace(/<script\b[\s\S]*?<\/script>/gi, " ")
      .replace(/<style\b[\s\S]*?<\/style>/gi, " ")
      .replace(/<[^>]+>/g, " "),
  )
    .replace(/\s+/g, " ")
    .trim();
}

function portableText(value) {
  return String(value)
    .replaceAll("D:\\\\code\\\\paperreport\\\\", "PROJECT_ROOT/")
    .replaceAll("D:\\\\code\\\\paperreport", "PROJECT_ROOT")
    .replaceAll("D:\\code\\paperreport\\", "PROJECT_ROOT/")
    .replaceAll("D:\\code\\paperreport", "PROJECT_ROOT")
    .replaceAll("D:/code/paperreport/", "PROJECT_ROOT/")
    .replaceAll("D:/code/paperreport", "PROJECT_ROOT");
}

function firstMatch(value, pattern, fallback = "") {
  const match = String(value).match(pattern);
  return match ? stripTags(match[1]) : fallback;
}

function slugify(value) {
  const ascii = String(value)
    .normalize("NFKD")
    .replace(/[\u0300-\u036f]/g, "")
    .toLowerCase()
    .replace(/[^a-z0-9\u3400-\u9fff]+/g, "-")
    .replace(/^-+|-+$/g, "")
    .slice(0, 96);
  return ascii || `paper-${Math.random().toString(36).slice(2, 10)}`;
}

function attributes(tag) {
  const result = {};
  for (const match of String(tag).matchAll(
    /([:\w-]+)\s*=\s*(?:"([^"]*)"|'([^']*)')/g,
  )) {
    result[match[1].toLowerCase()] = decodeEntities(match[2] ?? match[3] ?? "");
  }
  return result;
}

function rewriteLocalUrl(url, sourceHtmlPath, targetMarkdownPath) {
  if (!url) return "";
  const clean = decodeEntities(url.trim());
  if (
    /^(?:https?:|mailto:|data:|javascript:|#)/i.test(clean) ||
    clean.startsWith("//")
  ) {
    return clean;
  }
  const [pathname, suffix = ""] = clean.split(/(?=[?#])/u, 2);
  const absolute = path.resolve(path.dirname(sourceHtmlPath), pathname);
  const relative = toPosix(path.relative(path.dirname(targetMarkdownPath), absolute));
  return `${relative || "."}${suffix}`.replaceAll(" ", "%20");
}

function htmlToMarkdown(html, sourceHtmlPath, targetMarkdownPath) {
  let value = String(html)
    .replace(/\r/g, "")
    .replace(/<script\b[\s\S]*?<\/script>/gi, "")
    .replace(/<style\b[\s\S]*?<\/style>/gi, "")
    .replace(/<!--[\s\S]*?-->/g, "");

  value = value.replace(/<figure\b[^>]*>([\s\S]*?)<\/figure>/gi, (_, inner) => {
    const imageTag = inner.match(/<img\b[^>]*>/i)?.[0] ?? "";
    const imageAttrs = attributes(imageTag);
    const caption = firstMatch(inner, /<figcaption\b[^>]*>([\s\S]*?)<\/figcaption>/i);
    const imageUrl = rewriteLocalUrl(
      imageAttrs.src ?? "",
      sourceHtmlPath,
      targetMarkdownPath,
    );
    if (!imageUrl) return caption ? `\n\n> ${caption}\n\n` : "";
    return `\n\n![${imageAttrs.alt || caption || "论文关键图"}](${imageUrl})\n\n${
      caption ? `> ${caption}\n\n` : ""
    }`;
  });

  value = value.replace(
    /<a\b([^>]*)>([\s\S]*?)<\/a>/gi,
    (_, rawAttrs, inner) => {
      const href = rewriteLocalUrl(
        attributes(`<a ${rawAttrs}>`).href ?? "",
        sourceHtmlPath,
        targetMarkdownPath,
      );
      const label = stripTags(inner) || href;
      return href ? `[${label}](${href})` : label;
    },
  );

  value = value.replace(/<img\b[^>]*>/gi, (tag) => {
    const imageAttrs = attributes(tag);
    const src = rewriteLocalUrl(
      imageAttrs.src ?? "",
      sourceHtmlPath,
      targetMarkdownPath,
    );
    return src ? `\n\n![${imageAttrs.alt || "图片"}](${src})\n\n` : "";
  });

  for (let level = 6; level >= 1; level -= 1) {
    const pattern = new RegExp(
      `<h${level}\\b[^>]*>([\\s\\S]*?)<\\/h${level}>`,
      "gi",
    );
    value = value.replace(
      pattern,
      (_, inner) => `\n\n${"#".repeat(level)} ${stripTags(inner)}\n\n`,
    );
  }

  value = value
    .replace(/<(strong|b)\b[^>]*>([\s\S]*?)<\/\1>/gi, (_, __, inner) => {
      const text = stripTags(inner);
      return text ? `**${text}**` : "";
    })
    .replace(/<(em|i)\b[^>]*>([\s\S]*?)<\/\1>/gi, (_, __, inner) => {
      const text = stripTags(inner);
      return text ? `*${text}*` : "";
    })
    .replace(/<code\b[^>]*>([\s\S]*?)<\/code>/gi, (_, inner) => {
      const text = stripTags(inner);
      return text ? `\`${text.replaceAll("`", "\\`")}\`` : "";
    });

  value = value
    .replace(/<dt\b[^>]*>([\s\S]*?)<\/dt>/gi, (_, inner) => {
      const text = stripTags(inner);
      return text ? `\n- **${text}：** ` : "";
    })
    .replace(/<dd\b[^>]*>([\s\S]*?)<\/dd>/gi, (_, inner) => {
      const text = stripTags(inner);
      return text ? `${text}\n` : "";
    })
    .replace(/<li\b[^>]*>([\s\S]*?)<\/li>/gi, (_, inner) => {
      const text = stripTags(inner);
      return text ? `\n- ${text}` : "";
    })
    .replace(/<br\s*\/?>/gi, "\n")
    .replace(/<hr\b[^>]*>/gi, "\n\n---\n\n")
    .replace(/<p\b[^>]*>([\s\S]*?)<\/p>/gi, (_, inner) => {
      const text = stripTags(inner);
      return text ? `\n\n${text}\n\n` : "";
    })
    .replace(
      /<\/?(?:article|section|header|footer|main|nav|aside|div|dl|ul|ol|table|thead|tbody|tr|td|th)\b[^>]*>/gi,
      "\n",
    )
    .replace(/<[^>]+>/g, " ");

  return portableText(decodeEntities(value))
    .replace(/[ \t]+\n/g, "\n")
    .replace(/\n[ \t]+/g, "\n")
    .replace(/\n{3,}/g, "\n\n")
    .trim();
}

function extractPaperArticles(html) {
  const articles = [];
  const pattern =
    /<article\b([^>]*class=(?:"[^"]*\bpaper\b[^"]*"|'[^']*\bpaper\b[^']*')[^>]*)>([\s\S]*?)<\/article>/gi;
  for (const match of html.matchAll(pattern)) {
    const openAttrs = attributes(`<article ${match[1]}>`);
    const body = match[2];
    const title =
      firstMatch(body, /<h3\b[^>]*>([\s\S]*?)<\/h3>/i) ||
      firstMatch(body, /<h2\b[^>]*>([\s\S]*?)<\/h2>/i);
    if (!title) continue;
    const id = openAttrs.id || slugify(title);
    const tags = [
      ...body.matchAll(
        /<span\b[^>]*class=(?:"[^"]*\btag\b[^"]*"|'[^']*\btag\b[^']*')[^>]*>([\s\S]*?)<\/span>/gi,
      ),
    ]
      .map((tagMatch) => stripTags(tagMatch[1]))
      .filter(Boolean);
    const allLinks = [...body.matchAll(/<a\b[^>]*href=(?:"([^"]*)"|'([^']*)')[^>]*>/gi)]
      .map((linkMatch) => decodeEntities(linkMatch[1] ?? linkMatch[2] ?? ""))
      .filter(Boolean);
    const localPdf = allLinks.find(
      (link) => !/^https?:/i.test(link) && /paper\.pdf(?:[?#]|$)/i.test(link),
    );
    const evidenceClass =
      /\bA\+B\b/i.test(stripTags(body))
        ? "A+B"
        : /\bA\s*类\b/i.test(stripTags(body))
          ? "A"
          : /\bB\s*类\b/i.test(stripTags(body))
            ? "B"
            : "";
    articles.push({ id, title, tags, body, localPdf, evidenceClass });
  }
  return articles;
}

function reportTimestamp(filePath) {
  const match = path.basename(filePath).match(
    /(\d{4})-(\d{2})-(\d{2})_(\d{2})-(\d{2})/,
  );
  if (!match) return "";
  return `${match[1]}-${match[2]}-${match[3]} ${match[4]}:${match[5]}`;
}

function rootRelativeUrl(url, sourceHtmlPath) {
  if (!url || /^(?:https?:|mailto:|data:|#)/i.test(url)) return url;
  const clean = decodeEntities(url).split(/[?#]/u)[0];
  return toPosix(path.relative(root, path.resolve(path.dirname(sourceHtmlPath), clean)));
}

function readAutomation() {
  const candidates = [
    path.join(os.homedir(), ".codex", "automations", "automation", "automation.toml"),
    path.join(
      os.homedir(),
      ".codex",
      "automations",
      "agent-workbench-paper-radar",
      "automation.toml",
    ),
  ];
  const automationPath = candidates.find((candidate) => fs.existsSync(candidate));
  if (!automationPath) return null;
  const raw = fs.readFileSync(automationPath, "utf8");
  const fields = {};
  for (const key of [
    "id",
    "kind",
    "name",
    "prompt",
    "status",
    "rrule",
    "model",
    "reasoning_effort",
    "execution_environment",
  ]) {
    const match = raw.match(new RegExp(`^${key}\\s*=\\s*(.+)$`, "m"));
    if (!match) continue;
    const encoded = match[1].trim();
    try {
      fields[key] = JSON.parse(encoded);
    } catch {
      fields[key] = encoded;
    }
  }
  return { automationPath, raw, fields };
}

function saveAutomationBackup() {
  const automation = readAutomation();
  if (!automation) {
    return {
      name: "Agent 工作台架构论文雷达",
      status: "未找到本机自动化配置，仅保留已有备份",
      prompt: "",
    };
  }
  const { automationPath, raw, fields } = automation;
  const originalPrompt = fields.prompt ?? "";
  let portablePrompt = originalPrompt
    .replaceAll("D:\\code\\paperreport", "PROJECT_ROOT")
    .replace(
      /^你是持续运行的“Agent 工作台架构论文雷达”。/u,
      "你是持续运行的“Agent 工作台架构论文雷达”。将当前自动化项目的工作目录视为 PROJECT_ROOT，所有本地路径必须相对 PROJECT_ROOT 解析，禁止写死 Windows 盘符。",
    );
  if (!portablePrompt.includes("七、归档刷新与跨平台路径")) {
    portablePrompt += `

七、归档刷新与跨平台路径
- 将当前自动化项目的工作目录视为 PROJECT_ROOT；所有报告、PDF、图片、状态和工具路径都相对 PROJECT_ROOT 解析，不得写死 Windows 盘符或用户主目录。
- index.html 和 research-markdown/ 由 PROJECT_ROOT/tools/build_portable_archive.mjs 统一生成。每轮在报告、cache、seen-papers 和 run-log 全部成功落盘后，执行 node tools/build_portable_archive.mjs。
- 不要在轮次任务中手写或覆盖另一套 index.html；归档构建器是首页和 Markdown 镜像的唯一生成入口。
- 若归档构建失败，不得回滚已经完成的论文报告和状态更新；应把失败原因写入 run-log，并在本轮推送中明确说明。
`;
  }

  fs.writeFileSync(
    path.join(backupDir, "automation.windows.snapshot.toml"),
    portableText(raw),
    "utf8",
  );
  fs.writeFileSync(
    path.join(backupDir, "LOOP_PROMPT.md"),
    `# Loop Prompt 原始快照

> 导出时间：${generatedAt}
>
> 自动化：${fields.name ?? "未命名"}  
> 状态：${fields.status ?? "未知"}  
> 模型：${fields.model ?? "默认"} / ${fields.reasoning_effort ?? "默认"}  
> 当前频率：每 4 小时

下面是本机自动化当前使用的完整 Prompt。此文件用于审计和原样恢复。

\`\`\`text
${originalPrompt}
\`\`\`
`,
    "utf8",
  );
  fs.writeFileSync(
    path.join(backupDir, "LOOP_PROMPT.portable.md"),
    `# Loop Prompt · Ubuntu 可移植版

> 导出时间：${generatedAt}
>
> 恢复时将 PROJECT_ROOT 绑定到 Ubuntu 上的项目目录。此版本已移除固定 Windows 盘符。

\`\`\`text
${portablePrompt}
\`\`\`
`,
    "utf8",
  );
  fs.writeFileSync(
    path.join(backupDir, "loop-config.json"),
    `${JSON.stringify(
      {
        schema_version: 1,
        exported_at: generatedAt,
        source_automation_path: toPosix(
          path.join(
            "CODEX_HOME",
            "automations",
            path.basename(path.dirname(automationPath)),
            path.basename(automationPath),
          ),
        ),
        id: fields.id,
        kind: fields.kind,
        name: fields.name,
        status: fields.status,
        schedule_description: "每 4 小时",
        model: fields.model,
        reasoning_effort: fields.reasoning_effort,
        execution_environment: fields.execution_environment,
        original_project_root: "PROJECT_ROOT",
        portable_root_token: "PROJECT_ROOT",
      },
      null,
      2,
    )}\n`,
    "utf8",
  );
  return { ...fields, prompt: originalPrompt };
}

const automation = saveAutomationBackup();
const reportFiles = walk(reportsDir, (file) => file.toLowerCase().endsWith(".html"));
const blogFiles = walk(blogsDir, (file) => file.toLowerCase().endsWith(".html"));
const pdfFiles = walk(papersDir, (file) =>
  file.toLowerCase().endsWith(`${path.sep}paper.pdf`.toLowerCase()),
);
const assetFiles = walk(papersDir, (file) =>
  toPosix(file).includes("/assets/"),
);

const reports = [];
const paperVersions = new Map();

for (const reportFile of reportFiles) {
  const html = fs.readFileSync(reportFile, "utf8");
  const reportTitle =
    firstMatch(html, /<title\b[^>]*>([\s\S]*?)<\/title>/i) ||
    path.basename(reportFile, ".html");
  const heroTitle =
    firstMatch(html, /<h1\b[^>]*>([\s\S]*?)<\/h1>/i) || reportTitle;
  const timestamp = reportTimestamp(reportFile);
  const architecture =
    /agent-workbench-architecture-v1|Agent 工作台架构/i.test(html);
  const articles = extractPaperArticles(html);
  const reportSlug = path
    .relative(reportsDir, reportFile)
    .replace(/\.html$/i, "")
    .split(path.sep)
    .join("_");
  const reportMarkdownPath = path.join(markdownReportsDir, `${reportSlug}.md`);
  const reportMarkdown = htmlToMarkdown(html, reportFile, reportMarkdownPath);
  const sourceHtmlRelative = fromRoot(reportFile);
  fs.writeFileSync(
    reportMarkdownPath,
    `---
title: "${reportTitle.replaceAll('"', '\\"')}"
date: "${timestamp}"
scope: "${architecture ? "agent-workbench-architecture-v1" : "historical"}"
source_html: "../../${sourceHtmlRelative}"
---

> 原始 HTML：[${sourceHtmlRelative}](../../${sourceHtmlRelative})

${reportMarkdown}
`,
    "utf8",
  );

  const reportText = portableText(stripTags(
    html.match(/<section\b[^>]*class=(?:"[^"]*\bhero\b[^"]*"|'[^']*\bhero\b[^']*')[^>]*>([\s\S]*?)<\/section>/i)?.[1] ??
      html,
  ));
  reports.push({
    file: reportFile,
    sourceHtmlRelative,
    markdownRelative: fromRoot(reportMarkdownPath),
    title: reportTitle,
    heroTitle,
    timestamp,
    architecture,
    summary: reportText.slice(0, 220),
    paperCount: articles.length,
  });

  for (const article of articles) {
    const key = article.id || slugify(article.title);
    const versions = paperVersions.get(key) ?? [];
    versions.push({
      ...article,
      reportFile,
      reportTitle,
      timestamp,
      architecture,
    });
    paperVersions.set(key, versions);
  }
}

const papers = [];
for (const [key, versions] of paperVersions.entries()) {
  versions.sort((a, b) => a.timestamp.localeCompare(b.timestamp));
  const selected = versions.at(-1);
  const paperSlug = slugify(key);
  const markdownPath = path.join(markdownPapersDir, `${paperSlug}.md`);
  const articleMarkdown = htmlToMarkdown(
    selected.body,
    selected.reportFile,
    markdownPath,
  );
  const history = versions
    .map((version) => {
      const reportRelative = fromRoot(version.reportFile);
      const href = toPosix(path.relative(path.dirname(markdownPath), version.reportFile));
      return `- ${version.timestamp || "未知时间"}：[${version.reportTitle}](${href})（${reportRelative}）`;
    })
    .join("\n");
  fs.writeFileSync(
    markdownPath,
    `---
title: "${selected.title.replaceAll('"', '\\"')}"
paper_id: "${key}"
latest_research_at: "${selected.timestamp}"
scope: "${selected.architecture ? "agent-workbench-architecture-v1" : "historical"}"
---

# ${selected.title}

> 本文由历史 HTML 研究报告转换而来；核验事实与工程推断以原始报告为准。

${articleMarkdown}

## 调研记录

${history}
`,
    "utf8",
  );
  const pdfRelative = selected.localPdf
    ? rootRelativeUrl(selected.localPdf, selected.reportFile)
    : "";
  papers.push({
    id: key,
    title: selected.title,
    tags: [...new Set(selected.tags)],
    evidenceClass: selected.evidenceClass,
    architecture: selected.architecture,
    latestTimestamp: selected.timestamp,
    reportRelative: fromRoot(selected.reportFile),
    markdownRelative: fromRoot(markdownPath),
    pdfRelative:
      pdfRelative && fs.existsSync(path.join(root, pdfRelative))
        ? pdfRelative
        : "",
    researchCount: versions.length,
  });
}

const blogs = [];
for (const blogFile of blogFiles) {
  const html = fs.readFileSync(blogFile, "utf8");
  const title =
    firstMatch(html, /<title\b[^>]*>([\s\S]*?)<\/title>/i) ||
    firstMatch(html, /<h1\b[^>]*>([\s\S]*?)<\/h1>/i) ||
    path.basename(blogFile, ".html");
  const slug = path
    .relative(blogsDir, blogFile)
    .replace(/\.html$/i, "")
    .split(path.sep)
    .join("_");
  const markdownPath = path.join(markdownBlogsDir, `${slug}.md`);
  fs.writeFileSync(
    markdownPath,
    `---
title: "${title.replaceAll('"', '\\"')}"
source_html: "../../${fromRoot(blogFile)}"
---

> 原始 HTML：[${fromRoot(blogFile)}](../../${fromRoot(blogFile)})

${htmlToMarkdown(html, blogFile, markdownPath)}
`,
    "utf8",
  );
  blogs.push({
    title,
    htmlRelative: fromRoot(blogFile),
    markdownRelative: fromRoot(markdownPath),
  });
}

reports.sort((a, b) => b.timestamp.localeCompare(a.timestamp));
papers.sort((a, b) =>
  b.latestTimestamp.localeCompare(a.latestTimestamp) ||
  a.title.localeCompare(b.title),
);

fs.writeFileSync(
  path.join(markdownRoot, "README.md"),
  `# Paper Report Markdown 知识库

这是 HTML 论文雷达的可迁移文本镜像，生成于 ${generatedAt}。

## 内容

- **轮次报告：${reports.length} 份**，位于 [reports/](reports/)。
- **去重论文：${papers.length} 篇**，位于 [papers/](papers/)。
- **深度文章：${blogs.length} 篇**，位于 [blogs/](blogs/)。
- **本地 PDF：${pdfFiles.length} 份**，仍保存在项目根目录的 \`papers/\`。
- **论文图片：${assetFiles.length} 个**，Markdown 使用相对路径引用原资源。

## 使用原则

1. HTML 是排版完整的阅读版本，Markdown 是迁移、全文搜索和后续再加工版本。
2. \`papers/\` 中同一论文只保留一个 Markdown，末尾列出它出现过的全部调研轮次。
3. 历史规则与当前 \`agent-workbench-architecture-v1\` scope 均保留；首页会显式区分。
4. 整个项目目录可以直接复制到 Ubuntu，禁止只复制本文件夹，否则 PDF 和图片相对链接会断开。
`,
  "utf8",
);

fs.writeFileSync(
  path.join(markdownRoot, "manifest.json"),
  `${JSON.stringify(
    {
      schema_version: 1,
      generated_at: generatedAt,
      reports: reports.map((report) => ({
        title: report.title,
        timestamp: report.timestamp,
        scope: report.architecture
          ? "agent-workbench-architecture-v1"
          : "historical",
        html: report.sourceHtmlRelative,
        markdown: report.markdownRelative,
        paper_count: report.paperCount,
      })),
      papers,
      blogs,
    },
    null,
    2,
  )}\n`,
  "utf8",
);

fs.writeFileSync(
  path.join(backupDir, "UBUNTU_MIGRATION.md"),
  `# Ubuntu 迁移说明

## 必须一起复制

请复制整个 \`paperreport/\`，不要只复制 \`index.html\` 或 \`research-markdown/\`。PDF、图片、报告、缓存和 Prompt 之间使用相对路径。

## 恢复顺序

1. 将项目放到 Ubuntu 的固定目录，例如 \`~/work/paperreport\`。
2. 在 Codex 中把该目录保存为项目，并确认任务工作目录就是项目根目录。
3. 使用 [LOOP_PROMPT.portable.md](LOOP_PROMPT.portable.md) 恢复 Loop；把 \`PROJECT_ROOT\` 解释为当前项目根目录，不要重新写死盘符。
4. 恢复为每 4 小时运行，并保留原模型与高推理强度。
5. 首次运行前执行 \`node tools/build_portable_archive.mjs --check\`；首次运行后再次执行，确认新报告进入首页和 Markdown。

## 迁移验收

- 浏览器直接打开项目根目录的 \`index.html\`，报告、Markdown、PDF 均可访问。
- \`state/paper-cache.json\`、\`state/seen-papers.json\`、\`state/venue-scan-state.json\` 和 \`state/run-log.jsonl\` 均存在。
- 随机打开至少三份报告，图片和本地 PDF 链接无 404。
- 新一轮完成后，首页报告数和 Markdown manifest 的生成时间发生变化。
`,
  "utf8",
);

function renderReportCard(report) {
  const scope = report.architecture ? "当前架构范围" : "历史规则";
  return `<article class="report-card searchable" data-search="${htmlEscape(
    `${report.title} ${report.heroTitle} ${report.summary} ${scope}`,
  )}">
    <div class="card-top"><span class="pill ${
      report.architecture ? "pill-current" : "pill-history"
    }">${scope}</span><time>${htmlEscape(report.timestamp)}</time></div>
    <h3>${htmlEscape(report.heroTitle)}</h3>
    <p>${htmlEscape(report.summary)}</p>
    <div class="actions">
      <a class="primary" href="${htmlEscape(report.sourceHtmlRelative)}">阅读 HTML</a>
      <a href="${htmlEscape(report.markdownRelative)}">Markdown</a>
      <span>${report.paperCount} 篇论文</span>
    </div>
  </article>`;
}

function renderPaperCard(paper) {
  const tagText = paper.tags.slice(0, 5).join(" · ");
  return `<article class="paper-row searchable" data-search="${htmlEscape(
    `${paper.title} ${tagText} ${paper.evidenceClass} ${
      paper.architecture ? "当前架构范围" : "历史规则"
    }`,
  )}">
    <div>
      <div class="paper-meta"><span class="pill ${
        paper.architecture ? "pill-current" : "pill-history"
      }">${paper.architecture ? "架构范围" : "历史"}</span>${
        paper.evidenceClass
          ? `<span class="pill">准入 ${htmlEscape(paper.evidenceClass)}</span>`
          : ""
      }<time>${htmlEscape(paper.latestTimestamp)}</time></div>
      <h3>${htmlEscape(paper.title)}</h3>
      <p>${htmlEscape(tagText || "已完成研究归档")}</p>
    </div>
    <div class="paper-actions">
      <a class="primary" href="${htmlEscape(paper.markdownRelative)}">研究 Markdown</a>
      <a href="${htmlEscape(paper.reportRelative)}">原报告</a>
      ${
        paper.pdfRelative
          ? `<a href="${htmlEscape(paper.pdfRelative)}">PDF</a>`
          : ""
      }
    </div>
  </article>`;
}

const indexHtml = `<!doctype html>
<html lang="zh-CN">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width,initial-scale=1">
  <meta name="color-scheme" content="light dark">
  <meta name="description" content="Agent 工作台架构论文雷达的本地、可迁移知识库首页">
  <title>Agent 工作台架构知识库</title>
  <style>
    :root{--bg:#f3f5f8;--panel:#fff;--text:#152033;--muted:#657086;--line:#dce2ea;--accent:#2456e6;--accent-soft:#eaf0ff;--ink:#0b1830;--history:#8a5b13;--shadow:0 18px 50px rgba(28,42,69,.08)}
    @media(prefers-color-scheme:dark){:root{--bg:#0c111b;--panel:#151d2a;--text:#eef3ff;--muted:#aab5c9;--line:#303b4e;--accent:#8ca9ff;--accent-soft:#1d2b4b;--ink:#fff;--history:#efc374;--shadow:none}}
    *{box-sizing:border-box}html{scroll-behavior:smooth}body{margin:0;background:var(--bg);color:var(--text);font:16px/1.65 Inter,ui-sans-serif,system-ui,-apple-system,"Segoe UI","PingFang SC","Microsoft YaHei",sans-serif}
    a{color:inherit}header.site{position:sticky;top:0;z-index:5;background:color-mix(in srgb,var(--bg) 86%,transparent);backdrop-filter:blur(16px);border-bottom:1px solid var(--line)}
    nav{width:min(1180px,92vw);margin:auto;height:64px;display:flex;align-items:center;justify-content:space-between;gap:20px}.brand{font-weight:850;letter-spacing:-.02em}.navlinks{display:flex;gap:18px}.navlinks a{text-decoration:none;color:var(--muted);font-size:14px}
    main{width:min(1180px,92vw);margin:0 auto 80px}.hero{padding:72px 0 44px;display:grid;grid-template-columns:1.35fr .65fr;gap:36px;align-items:end}.eyebrow{font-size:13px;font-weight:800;letter-spacing:.13em;text-transform:uppercase;color:var(--accent)}
    h1{font-size:clamp(42px,7vw,78px);line-height:1.02;letter-spacing:-.055em;margin:14px 0 20px;max-width:900px}.lede{font-size:19px;color:var(--muted);max-width:760px}.scope{background:var(--ink);color:#f7f9ff;border-radius:26px;padding:24px;box-shadow:var(--shadow)}.scope strong{display:block;font-size:20px;margin-bottom:8px}.scope code{color:#a9bfff}
    .stats{display:grid;grid-template-columns:repeat(4,1fr);gap:12px;margin:8px 0 52px}.stat{background:var(--panel);border:1px solid var(--line);border-radius:18px;padding:18px}.stat b{display:block;font-size:32px;line-height:1.1}.stat span{color:var(--muted);font-size:13px}
    section.block{margin-top:56px}.section-head{display:flex;justify-content:space-between;gap:24px;align-items:end;margin-bottom:18px}.section-head h2{font-size:30px;letter-spacing:-.025em;margin:0}.section-head p{color:var(--muted);margin:0}
    .backup-grid{display:grid;grid-template-columns:repeat(3,1fr);gap:14px}.backup-card{background:var(--panel);border:1px solid var(--line);border-radius:20px;padding:22px;text-decoration:none;transition:.2s transform,.2s border-color}.backup-card:hover{transform:translateY(-2px);border-color:var(--accent)}.backup-card b{display:block;font-size:18px;margin-bottom:6px}.backup-card span{color:var(--muted)}
    .search-wrap{position:relative;min-width:min(420px,100%)}#search{width:100%;border:1px solid var(--line);background:var(--panel);color:var(--text);border-radius:999px;padding:13px 18px;font:inherit;outline:none}#search:focus{border-color:var(--accent);box-shadow:0 0 0 4px color-mix(in srgb,var(--accent) 16%,transparent)}
    .report-grid{display:grid;grid-template-columns:repeat(2,1fr);gap:14px}.report-card{background:var(--panel);border:1px solid var(--line);border-radius:22px;padding:22px}.card-top,.paper-meta{display:flex;gap:8px;align-items:center;color:var(--muted);font-size:12px}.card-top{justify-content:space-between}.pill{display:inline-flex;border:1px solid var(--line);border-radius:999px;padding:3px 9px;font-size:12px}.pill-current{border-color:color-mix(in srgb,var(--accent) 45%,var(--line));color:var(--accent);background:var(--accent-soft)}.pill-history{color:var(--history)}.report-card h3,.paper-row h3{font-size:20px;line-height:1.35;margin:14px 0 8px}.report-card p,.paper-row p{color:var(--muted);margin:0}.actions,.paper-actions{display:flex;flex-wrap:wrap;gap:10px;align-items:center;margin-top:18px}.actions a,.paper-actions a{border:1px solid var(--line);border-radius:10px;padding:7px 11px;text-decoration:none;font-size:13px}.actions .primary,.paper-actions .primary{background:var(--accent);border-color:var(--accent);color:#fff}.actions span{color:var(--muted);font-size:12px}
    .paper-list{display:grid;gap:10px}.paper-row{display:grid;grid-template-columns:1fr auto;gap:24px;align-items:center;background:var(--panel);border:1px solid var(--line);border-radius:18px;padding:18px 20px}.paper-row h3{margin:8px 0 4px}.paper-actions{justify-content:flex-end;margin:0;max-width:300px}
    .empty{display:none;background:var(--panel);border:1px dashed var(--line);border-radius:18px;padding:26px;color:var(--muted);text-align:center}.footnote{margin-top:44px;padding:22px;border-top:1px solid var(--line);color:var(--muted);font-size:13px}
    @media(max-width:820px){.hero{grid-template-columns:1fr;padding-top:44px}.stats,.backup-grid,.report-grid{grid-template-columns:1fr 1fr}.section-head{align-items:stretch;flex-direction:column}.search-wrap{min-width:0}.paper-row{grid-template-columns:1fr}.paper-actions{justify-content:flex-start;max-width:none}}
    @media(max-width:560px){.navlinks{display:none}.stats,.backup-grid,.report-grid{grid-template-columns:1fr}h1{font-size:44px}.hero{padding-top:34px}.scope{border-radius:20px}}
    @media print{header.site,.search-wrap{display:none}.hero{padding-top:20px}.report-card,.paper-row,.backup-card,.stat{break-inside:avoid;box-shadow:none}}
  </style>
</head>
<body>
  <header class="site"><nav><div class="brand">Agent Workbench Research</div><div class="navlinks"><a href="#reports">报告</a><a href="#papers">论文</a><a href="#migration">迁移</a></div></nav></header>
  <main>
    <section class="hero">
      <div><div class="eyebrow">Portable Research Archive · Offline First</div><h1>把 Agent 工作台的研究，变成可迁移的工程记忆。</h1><p class="lede">一个纯静态首页，统一索引原始 HTML、去重 Markdown、PDF、关键图与 Loop 恢复资料。复制整个目录到 Ubuntu 后，无需启动服务即可继续阅读和检索。</p></div>
      <aside class="scope"><strong>当前研究范围</strong><code>agent-workbench-architecture-v1</code><p>Agent runtime、Artifact 生命周期、客户端—服务器同步、持久化工作流、完成性验证、故障恢复与可观测性；强化学习硬排除。</p></aside>
    </section>
    <section class="stats" aria-label="归档统计">
      <div class="stat"><b>${reports.length}</b><span>HTML 轮次报告</span></div>
      <div class="stat"><b>${papers.length}</b><span>去重研究论文</span></div>
      <div class="stat"><b>${pdfFiles.length}</b><span>本地 PDF</span></div>
      <div class="stat"><b>${assetFiles.length}</b><span>关键图与资源</span></div>
    </section>
    <section class="block" id="migration">
      <div class="section-head"><div><h2>Ubuntu 迁移包</h2><p>原样恢复、跨平台恢复和完整性说明分开保存。</p></div></div>
      <div class="backup-grid">
        <a class="backup-card" href="automation-backup/LOOP_PROMPT.md"><b>原始 Loop Prompt</b><span>用于审计或原样恢复当前自动化。</span></a>
        <a class="backup-card" href="automation-backup/LOOP_PROMPT.portable.md"><b>Ubuntu 可移植 Prompt</b><span>移除 Windows 盘符，使用项目根目录。</span></a>
        <a class="backup-card" href="automation-backup/UBUNTU_MIGRATION.md"><b>迁移与验收说明</b><span>复制范围、恢复顺序和链接检查清单。</span></a>
      </div>
    </section>
    <section class="block" id="reports">
      <div class="section-head"><div><h2>研究轮次</h2><p>当前架构范围与历史规则同时保留，默认按时间倒序。</p></div><div class="search-wrap"><input id="search" type="search" placeholder="搜索论文、架构主题、故障模式…" aria-label="搜索研究归档"></div></div>
      <div class="report-grid" id="report-list">${reports.map(renderReportCard).join("\n")}</div>
    </section>
    <section class="block" id="papers">
      <div class="section-head"><div><h2>去重论文 Markdown</h2><p>每篇只保留一个入口，并链接回所有调研轮次。</p></div><a href="research-markdown/README.md">打开 Markdown 知识库说明</a></div>
      <div class="paper-list" id="paper-list">${papers.map(renderPaperCard).join("\n")}</div>
      <div class="empty" id="empty">没有匹配的归档内容。</div>
    </section>
    <footer class="footnote">生成于 ${htmlEscape(generatedAt)} · 自动化：${htmlEscape(
      automation.name ?? "Agent 工作台架构论文雷达",
    )} · 纯静态、无 CDN、无远程运行时依赖。</footer>
  </main>
  <script>
    const input=document.querySelector("#search");
    const cards=[...document.querySelectorAll(".searchable")];
    const empty=document.querySelector("#empty");
    function filter(){const q=input.value.trim().toLocaleLowerCase("zh-CN");let visible=0;for(const card of cards){const show=!q||card.dataset.search.toLocaleLowerCase("zh-CN").includes(q);card.hidden=!show;if(show)visible+=1}empty.style.display=visible?"none":"block"}
    input.addEventListener("input",filter);
  </script>
</body>
</html>
`;

fs.writeFileSync(path.join(root, "index.html"), indexHtml, "utf8");

function extractLocalReferences(text) {
  const references = [];
  for (const match of text.matchAll(
    /(?:href|src)\s*=\s*(?:"([^"]+)"|'([^']+)')/gi,
  )) {
    references.push(match[1] ?? match[2]);
  }
  for (const match of text.matchAll(/\[[^\]]*\]\(([^)]+)\)/g)) {
    references.push(match[1]);
  }
  return references.filter(
    (reference) =>
      reference &&
      !/^(?:https?:|mailto:|data:|javascript:|#)/i.test(reference) &&
      !reference.startsWith("//"),
  );
}

function validateLocalLinks(filePath) {
  const content = fs.readFileSync(filePath, "utf8");
  const failures = [];
  for (const reference of extractLocalReferences(content)) {
    const clean = decodeURIComponent(
      reference.replace(/^<|>$/g, "").split(/[?#]/u)[0],
    );
    const target = path.resolve(path.dirname(filePath), clean);
    if (!fs.existsSync(target)) {
      failures.push({ source: fromRoot(filePath), reference });
    }
  }
  return failures;
}

const generatedFiles = [
  path.join(root, "index.html"),
  ...walk(markdownRoot, (file) => /\.(?:md|html)$/i.test(file)),
  ...walk(backupDir, (file) => file.toLowerCase().endsWith(".md")),
];
const failures = generatedFiles.flatMap(validateLocalLinks);
const result = {
  generated_at: generatedAt,
  reports: reports.length,
  papers: papers.length,
  blogs: blogs.length,
  pdfs: pdfFiles.length,
  assets: assetFiles.length,
  generated_files: generatedFiles.length,
  broken_local_links: failures,
};
fs.writeFileSync(
  path.join(markdownRoot, "build-report.json"),
  `${JSON.stringify(result, null, 2)}\n`,
  "utf8",
);

if (failures.length) {
  console.error(JSON.stringify(result, null, 2));
  process.exitCode = 1;
} else {
  console.log(JSON.stringify(result, null, 2));
}
