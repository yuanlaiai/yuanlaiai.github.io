# 猿来AI 站点内容重定位 Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** 把 yuanlaiai.github.io 从「AI 科普博主站」重定位为「一个人的 AI 技术研究 × 产品实践站」，视觉风格完全不动。

**Architecture:** 纯静态站（GitHub Pages，无构建、无框架）。所有改动集中在三个文件：`index.html`（文案、板块顺序、meta）、`app.js`（产品数据 + 动态数据栏渲染逻辑）、`README.md`（微信号、定位语）。不新增页面、不改 `style.css`、不动 `data.json`/`data.js` 的既有数据。

**Tech Stack:** 原生 HTML / CSS / JavaScript（ES5 风格，与现有 `app.js` 一致，不用箭头函数/let/const）。

**Spec:** `docs/superpowers/specs/2026-12-13-yuanlaiai-content-repositioning-design.md`

## Global Constraints

- 视觉系统不动：深色底、橙金渐变、小猿吉祥物、卡片、timeline、深浅主题；**不新增 CSS，只用现有 class**。
- 全站不出现任何个人身份信息：姓名、手机、邮箱、城市、公司名、产品内部名。
- 不出现「求职 / 招聘 / 看机会 / 期望薪资」字样。
- 不显示 Star 数，不写假数据；产品只展示真实 GitHub 仓库并附链接。
- 代码沿用现有 ES5 风格（`var`、`function`、字符串拼接），不引入箭头函数/模板字符串。
- 板块 DOM id 保持稳定（`#home` `#projects` `#trending` `#articles` `#prompts` `#about`），只改可见文案与顺序，避免破坏锚点与现有 JS。

## Review Focus

1. **个人身份信息泄漏**：任一文件出现姓名/手机/邮箱/城市/公司名即失败。测试见 Task 6。
2. **求职信号泄漏**：出现「求职/招聘/看机会/期望薪资」即失败。测试见 Task 6。
3. **假数据残留**：出现旧三个假项目名或 `520+/310+/180+` 星数即失败。测试见 Task 2、Task 6。
4. **数据栏与实际数据不一致**：每次更新 `data.json` 后数据栏数字必须自动跟随，不得写死。用 node 从 `data.js` 独立复算 44/111/360 三个数校验。测试见 Task 1。
5. **重排后锚点失效**：nav 与 hero CTA 的 `href="#..."` 必须仍指向存在的 section id。测试见 Task 4。

---

### Task 1: 数据栏动态化（app.js 计算逻辑）

**Files:**
- Modify: `app.js`（新增 `computeSiteStats` 与 `renderStats` 两个函数，并在 `DOMContentLoaded` init 中调用 `renderStats()`，约第 826 行）

**Interfaces:**
- Produces: `computeSiteStats(siteData, products) -> { articleCount, wordCount, dayCount, projectCount, productCount }` —— 纯函数，不碰 DOM，供 `renderStats()` 调用。
- Produces: `renderStats()` —— 读取 `.stat-num[data-stat]` 与 `.stat-label[data-stat-label]` 用 `computeSiteStats` 的结果填充；并填充 `[data-stat="radarSubtitle"]`（若存在）为 `${dayCount} 天不间断，${projectCount} 个项目的起落。`；无对应 DOM 元素时静默返回（避免其他页面报错）。

- [ ] **Step 1: 用 node 独立复算数据，确认数据源数值（作为本任务的基准断言）**

Run:
```bash
node -e "const fs=require('fs'),vm=require('vm');const c={window:{}};vm.createContext(c);vm.runInContext(fs.readFileSync('data.js','utf8'),c);const d=c.siteData;let w=0;d.articles.forEach(a=>w+=a.content.replace(/<[^>]+>/g,'').length);const u=new Set();d.days.forEach(x=>(x.projects||[]).forEach(p=>{if(p.url)u.add(p.url)}));console.log(JSON.stringify({articles:d.articles.length,days:d.days.length,words:w,projects:u.size}))"
```
Expected: `{"articles":44,"days":111,"words":170486,"projects":360}`（words/projects 允许 ±50 内浮动，其余必须精确）。

- [ ] **Step 2: 在 `app.js` 实现 `computeSiteStats(siteData, products)`**

纯函数，返回对象；算法：`articleCount = siteData.articles.length`；`wordCount` = 对每篇 `content` 剥离 HTML 标签后按字符累加（`content.replace(/<[^>]+>/g,'').length`）；`dayCount = siteData.days.length`；`projectCount` = 遍历 `siteData.days` 的 `projects` 按 `url` 去重计数；`productCount = products.length`。

- [ ] **Step 3: 在 `app.js` 实现 `renderStats()` 并接入 init**

`renderStats()`：`computeSiteStats(window.siteData, projects)` 后，把数值写入 `[data-stat]` 对应的 `.stat-num` 文本；把第一篇的 `.stat-label[data-stat-label="articles"]` 文本设为 `篇原创 · {Math.floor(wordCount/10000)} 万字`；若存在 `[data-stat="radarSubtitle"]` 则填为 `{dayCount} 天不间断，{projectCount} 个项目的起落。`；其余 label 静态在 HTML。在 `DOMContentLoaded` init（约第 826 行）里、`renderProjects()` 之后加一行 `renderStats();`。

- [ ] **Step 4: 校验 app.js 引用了正确数据源**

Run:
```bash
grep -nE "siteData\.articles\.length|siteData\.days\.length|p\.url|products\.length|renderStats" app.js
```
Expected: 至少命中 `siteData.articles.length`、`siteData.days.length`、`p.url`（去重键）、`products.length`、`renderStats`。

- [ ] **Step 5: Commit**

```bash
git add app.js
git commit -m "feat: 数据栏改为运行时动态计算（文章/天数/项目/产品）"
```

---

### Task 2: 真实产品卡片替换假项目

**Files:**
- Modify: `app.js:17-42`（`projects` 数组）
- Modify: `app.js:414-431`（`renderProjects`）

**Interfaces:**
- Consumes: 无（本任务自包含）。
- Produces: `projects` 数组，每项形状 `{ id, icon, name, desc, stack, url }`（`desc` 为「解决什么问题」的一句话；无 `stars` 字段）。`renderProjects` 渲染卡片时外链到 `url`。

- [ ] **Step 1: 替换 `projects` 数组为 5 个真实产品**

用下列数据整体替换 `app.js:17-42`（`url` 必须精确）：

| icon | name | desc | stack | url |
|------|------|------|-------|-----|
| 📄 | ResumeCraft 简历工坊 | 38 套模板、AI 辅助写作、数据不出浏览器的纯前端简历工具 | `['React','TypeScript','Vite']` | `https://github.com/yuanlaiai/resume` |
| 🎯 | Resume2Offer | 用一份简历生成 AI 面试复习计划的教练 | `['React','Express','LLM']` | `https://github.com/yuanlaiai/Resume2Offer` |
| 🎬 | FramePick | 一个链接，取走视频、音频、封面和文案 | `['FastAPI','Whisper','yt-dlp']` | `https://github.com/yuanlaiai/framepick` |
| 🎥 | FrameForge AI | 给技术新闻和 GitHub 项目做视频的 AI 生产工作台 | `['TypeScript','LLM']` | `https://github.com/yuanlaiai/frameforge-ai` |
| 🐒 | 猿来AI 本站 | 每天自动抓趋势、生成中文解读、发文章的静态站流水线 | `['Python','静态站','自动化']` | `https://github.com/yuanlaiai/yuanlaiai.github.io` |

删除 `stars` 字段（不再展示星数）。

- [ ] **Step 2: 修改 `renderProjects` —— 加链接、去星数**

卡片外层改为 `<a href="' + p.url + '" target="_blank" rel="noopener">`，移除 `project-stars` 那一行（`<div class="project-stars">…</div>`），`project-name` 与 `project-desc` 保留。

- [ ] **Step 3: 校验假数据已清除、真仓库已就位**

Run:
```bash
grep -rnE "高并发分布式缓存系统|React UI 组件库|云原生应用监控平台|520\+|310\+|180\+" app.js index.html && echo "FAIL: 假数据残留" || echo "OK: 假数据已清除"
grep -cE "github.com/yuanlaiai/(resume|Resume2Offer|framepick|frameforge-ai|yuanlaiai.github.io)" app.js
```
Expected: 第一条输出 `OK: 假数据已清除`；第二条输出 `5`（五个真实链接各命中一次）。

- [ ] **Step 4: Commit**

```bash
git add app.js
git commit -m "feat: 精选项目替换为 5 个真实产品并外链 GitHub，移除星数"
```

---

### Task 3: 首屏 Hero 文案 + 数据栏占位

**Files:**
- Modify: `index.html:76-133`（Hero 区块与 Stats Bar）

**Interfaces:**
- Consumes: Task 1 的 `renderStats()`（本任务只负责把 `data-stat` 占位写进 HTML）。

- [ ] **Step 1: 替换 Hero 文案**

将 `index.html` Hero 内 `hero-badge`、`h1.hero-title`、`p.hero-desc`、`div.hero-tags`、`div.hero-cta` 五个块的文案改为（保留现有 class 与 `fade-in`/`animation-delay` 结构，保留 `hero-mascot` 小猿图不动）：

```html
<div class="hero-badge fade-in" style="animation-delay:0.2s">
  <span class="badge-dot"></span>
  <span>🐒 AI 技术研究 × 产品实践</span>
</div>
<h1 class="hero-title fade-in" style="animation-delay:0.3s">
  <span class="title-line">研究 AI，也把 AI</span>
  <span class="title-name gradient-text">做成产品</span>
</h1>
<p class="hero-desc fade-in" style="animation-delay:0.4s">
  每天读 20 个 AI 项目、写 1 篇深度拆解；<br>
  把研究出来的东西，<span class="highlight">做成能跑起来的产品</span>。
</p>
<div class="hero-tags fade-in" style="animation-delay:0.5s">
  <span class="hero-tag">🤖 AI Agent</span>
  <span class="hero-tag">🧠 RAG</span>
  <span class="hero-tag">🛠 工程落地</span>
  <span class="hero-tag">🚀 开源实验</span>
</div>
<div class="hero-cta fade-in" style="animation-delay:0.6s">
  <a href="#projects" class="btn-primary">🚀 看产品 →</a>
  <a href="#articles" class="btn-ghost">读技术解读</a>
  <a href="https://github.com/yuanlaiai" class="btn-ghost" target="_blank" rel="noopener">GitHub</a>
</div>
```

- [ ] **Step 2: 把数据栏 4 个数字改为动态占位**

将 `index.html` Stats Bar 的四个 `stat-item` 改为（`stat-num` 用 `data-stat` 占位，初始显示 `—`）：

```html
<div class="stat-item">
  <span class="stat-num" data-stat="articles">—</span>
  <span class="stat-label" data-stat-label="articles">篇原创</span>
</div>
<div class="stat-item">
  <span class="stat-num" data-stat="days">—</span>
  <span class="stat-label">天不间断追踪</span>
</div>
<div class="stat-item">
  <span class="stat-num" data-stat="projects">—</span>
  <span class="stat-label">个 AI 项目</span>
</div>
<div class="stat-item">
  <span class="stat-num" data-stat="products">—</span>
  <span class="stat-label">个自研产品</span>
</div>
```

（`stat-sep` 分隔符保留；`data-stat-label="articles"` 的 label 由 `renderStats` 追加「· 17 万字」。）

- [ ] **Step 3: 校验旧文案清除、占位就位**

Run:
```bash
grep -rn "互联网AI嘴替\|科普博主\|你好，我是\|想让人人秒懂\|50+\|6天\|30+\|拉满的好奇心" index.html && echo "FAIL" || echo "OK: 旧文案已清除"
grep -c 'data-stat="articles"\|data-stat="days"\|data-stat="projects"\|data-stat="products"' index.html
```
Expected: 第一条输出 `OK: 旧文案已清除`；第二条输出 `4`。

- [ ] **Step 4: Commit**

```bash
git add index.html
git commit -m "feat: 首屏改为「研究 AI，也把 AI 做成产品」，数据栏改动态占位"
```

---

### Task 4: 板块重排与标题（产品前置、Prompt 后置）

**Files:**
- Modify: `index.html:135-216`（Trending / Prompts / Articles / Projects 四段顺序与标题）
- Modify: `index.html:46-73`（nav 链接顺序与文案）

**Interfaces:**
- Consumes: Task 3 的 hero CTA 指向 `#projects` / `#articles`；本任务保证这些 id 在正确位置。

- [ ] **Step 1: 调整板块顺序为 产品 → 雷达 → 解读 → 工作流**

在 `index.html` 中移动整段 `<section>`：把「Projects」段（原第 204-216 行）移到 Stats Bar 之后、Trending 段之前；把「Prompts」段移到「Articles」段之后、About 段之前。移动时连同整段标签与注释一起搬，**不改各段内部结构**。

- [ ] **Step 2: 改四个板块标题与副标题**

| 板块（id 不变） | 现标题 | 改为 |
|---|---|---|
| `#projects` | `💻 精选项目` | `🧪 产品实验室` |
| `#projects` 副标题 | `用代码参与 AI 时代` | `研究完就动手，做完就开源。` |
| `#projects` label | `// 开源作品` | `// 产品实验室` |
| `#trending` | `🔥 GitHub AI 热点` | `📡 AI 技术雷达` |
| `#trending` 副标题 | `每天精选 GitHub Trending 上最值得关注的 AI 项目，帮你跟上 AI 时代` | 动态占位：`<p class="section-subtitle" data-stat="radarSubtitle">—</p>`（由 `renderStats` 填成「111 天不间断，360 个项目的起落。」） |
| `#trending` label | `// 每日追踪` | `// 技术雷达` |
| `#articles` label | `// 知识分享` | `// 技术解读` |
| `#articles` 副标题 | `让AI从黑盒变成你的得力助手` | `拆开看，AI 是怎么被做出来的` |
| `#prompts` | `💬 Prompt 模板库` | `🛠 AI 工作流` |
| `#prompts` label | `// 精选 Prompt` | `// 工作流` |
| `#prompts` 副标题 | `精选高质量 AI 提示词，点击卡片查看详情，一键复制使用` | `把研究出来的用法沉淀成可复用的 Prompt` |

- [ ] **Step 3: 重排 nav 并改文案**

nav 链接顺序改为：`首页(#home)` → `产品(#projects)` → `AI技术雷达(#trending)` → `技术解读(#articles)` → `AI工作流(#prompts)` → `AI工具(awesome-ai-tools/ 外链)` → `关于(#about)`。文案对应上表；`active` class 保留在「首页」。

- [ ] **Step 4: 校验锚点与顺序**

Run:
```bash
python3 -c "
import re
html=open('index.html').read()
ids=[m for m in re.findall(r'<section id=\"([^\"]+)\"',html)]
print('section order:', ids)
for href in ['#home','#projects','#trending','#articles','#prompts','#about']:
    assert href[1:] in ids, href+' 缺失'
print('OK: 所有 nav 锚点都有对应 section')
"
```
Expected: `section order:` 列表顺序为 `home, projects, trending, articles, prompts, about`（允许 `home` 是 hero 的 section 或单独元素，其余五个顺序必须如此），且输出 `OK: 所有 nav 锚点都有对应 section`。

- [ ] **Step 5: Commit**

```bash
git add index.html
git commit -m "feat: 板块重排为产品前置、Prompt 后置，并统一标题与 nav"
```

---

### Task 5: 页脚 / Meta / README（关于模块不动）

**Files:**
- Modify: `index.html:1-41`（`<head>` 的 title/description/keywords）
- Modify: `index.html:274-292`（Footer）
- Modify: `README.md:3`（定位语）、`README.md:126`（删除微信号）

**Interfaces:** 无（本任务自包含）。

> 注：`#about` 关于模块**完全不动**——保留「互联网AI嘴替 · 科普博主」文案、mascot card 与抖音/小红书/视频号二维码原样（用户明确要求）。

- [ ] **Step 1: 改 `<head>` 的 title / description / keywords**

- `title` → `猿来AI · 研究 AI，也把 AI 做成产品`
- `meta[name=description]` → `持续追踪 GitHub AI 项目，44 篇原创深度解读，5 个自研产品。拆开看 AI 是怎么被做出来的。`
- `meta[name=keywords]` → `AI Agent, RAG, LLM, GitHub Trending, AI 工程实践`
- `og:title` / `og:description` / `twitter:title` / `twitter:description` 同步为上面两行（保留 `og:type/url/site_name` 等其余字段）。

- [ ] **Step 2: 改页脚**

页脚 `footer-copy` 改为 `🐒 一个人的 AI 研究站 · © 2026`；`footer-links` 按新板块顺序同步为 `首页 / 产品 / AI技术雷达 / 技术解读 / 关于`（去掉 `AI工具` 可保留，指回 `awesome-ai-tools/`）。

- [ ] **Step 3: 改 README**

- `README.md:3` → `> 研究 AI，也把 AI 做成产品 — AI 技术研究 × 产品实践`
- 删除 `README.md:126` 的 `微信：yuanlaiai` 整行（`公众号：猿来AI` 保留）。

- [ ] **Step 4: Commit**

```bash
git add index.html README.md
git commit -m "feat: 页脚/meta/README 统一新定位并删除微信号（关于模块保持不动）"
```

---

### Task 6: 全站隐私扫描与本地验收

**Files:**
- 无新增/修改（纯校验；若发现泄漏则回到对应 Task 修复）。

**Interfaces:** 无。

- [ ] **Step 1: 个人身份 + 求职信号全站扫描**

Run:
```bash
grep -rniE "<姓名>|<手机号>|<邮箱>|<城市>|<公司名>|求职|招聘|看机会|期望薪资|在职" index.html app.js README.md data.json && echo "FAIL: 命中隐私/求职词" || echo "OK: 无个人身份与求职信号"
```
Expected: 输出 `OK: 无个人身份与求职信号`。（关于模块内的抖音/小红书/视频号二维码保留，不在此校验。）

> 注：`<姓名>` 等为占位符；实际身份信息（姓名/手机号/邮箱/城市/公司名）由执行者在会话内持有，**不得写入任何提交的文档或脚本**——本步骤的完整扫描命令只存在于 git 忽略的工作区脚本中。

- [ ] **Step 2: 假数据终扫**

Run:
```bash
grep -rniE "高并发分布式缓存|React UI 组件库|云原生应用监控|520\+|310\+|180\+" index.html app.js README.md && echo "FAIL" || echo "OK: 假数据已全部清除"
```
Expected: `OK: 假数据已全部清除`。（「科普博主/互联网AI嘴替」等表述仅存在于保留的关于模块，不在此校验。）

- [ ] **Step 3: 本地起服务验收渲染**

Run:
```bash
python3 -m http.server 8080 --directory . & sleep 1
curl -s http://localhost:8080/ | grep -oE 'data-stat="[a-z]+"' | sort -u
curl -s http://localhost:8080/app.js | grep -oE 'github.com/yuanlaiai/[A-Za-z0-9_-]+' | sort -u
kill %1
```
Expected: 第一组 grep 输出四个 `data-stat`（articles/days/projects/products）；第二组输出 5 个真实仓库链接（resume、Resume2Offer、framepick、frameforge-ai、yuanlaiai.github.io）。

- [ ] **Step 4: 视觉回归（人工）**

浏览器打开 `http://localhost:8080/`：确认深/浅主题切换无错位、首屏 hero 与数据栏正常、产品卡片可点进 GitHub、四板块顺序正确、关于区只剩 GitHub。若「感觉不行」，本分支不合并即可回退 `main`。

- [ ] **Step 5: 提交设计文档与计划**

```bash
git add docs/superpowers/specs/2026-12-13-yuanlaiai-content-repositioning-design.md docs/superpowers/plans/2026-12-13-yuanlaiai-content-repositioning.md
git commit -m "docs: 站点重定位设计文档与实现计划"
```
