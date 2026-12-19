#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-19 榜单：gap=6 平铺日（全部新面孔，无连登组）。"""
import json
from datetime import datetime

DATA = "/Users/xuefei/ai_project/yuanlaiai/yuanlaiai.github.io/data.json"
TODAY = "2026-12-19"

LANGCLASS = {
    "Python": "py", "TypeScript": "ts", "JavaScript": "js", "Shell": "sh",
    "Rust": "rs", "C": "c", "C++": "cpp", "HTML": "html", "CSS": "css",
    "Markdown": "md", "Go": "go", "C#": "cs", "Java": "java",
    "Kotlin": "kotlin", "Dart": "dart", "TeX": "tex", "Swift": "swift",
    "Zig": "zig",
}

P = []


def add(owner, name, lang, stars, forks, starsToday, description,
        problems, usage, insights, tags):
    P.append({
        "owner": owner,
        "name": name,
        "fullName": "%s / %s" % (owner, name),
        "org": owner,
        "url": "https://github.com/%s/%s" % (owner, name),
        "lang": lang,
        "langClass": LANGCLASS.get(lang, lang.lower()),
        "stars": stars,
        "forks": forks,
        "starsToday": starsToday,
        "badge": "新面孔",
        "description": description,
        "problems": problems,
        "usage": usage,
        "insights": insights,
        "tags": tags,
    })


add("Leonxlnx", "cinetic", "TypeScript", "4,760", "309", "1,319",
    "🔥 当日最高 +1,319★ —— 4,760★，首登。给 coding agent 用的动效设计技能：一段 brief，它写脚本、做动画、配乐、检查导出，交付成片和可改的源码。",
    ["<strong>做一支发布片要排五道工：</strong>写脚本、画关键帧、找配乐、对节奏、导出检查，五个环节五套工具，改一个词要整条重走。",
     "<strong>模板式视频工具只给结果：</strong>生成的片子改不了细节，想换一句台词的配色只能从头再来。",
     "<strong>交给 agent 之后没法验收：</strong>不知道哪一帧慢了、哪段配乐盖住人声，只能整段重渲。"],
    ["装成技能：<pre><code>npx skills add Leonxlnx/cinetic</code></pre>随后在 Codex 或 Claude Code 里用 <pre><code>$cinetic-studio</code></pre> 下 brief。",
     "默认画幅 1920×1080、60fps；要竖屏或别的尺寸要在 brief 里显式写明。",
     "从 examples/jump 入手：把 ink 配色从 Cobalt 改成 Coral、渲染单帧查配色，再用 tempo.py 出的 JSON 看哪里节奏拖了。"],
    ["<strong>判断：</strong>首登即登顶靠的是把做片子拆成 agent 能自检的步骤——脚本排练、单帧检查、配乐对电平、导出复核，每一步都能反过来改代码。",
     "<strong>判断：</strong>它交付 mp4 之外还给一份能重跑的工程文件，和视频生成模型走的是两条路：模型出像素，技能出可改的工程。",
     "<strong>判断：</strong>4,760★ 的小仓库压过 35 万★ 的技能合集，榜单的权重在从仓库体量转向能不能让 agent 替你把活干完。"],
    ["motion-design", "coding-agent", "agent-skill", "video", "creative"])

add("mattpocock", "skills", "Shell", "352,678", "29,911", "1,170",
    "🔥 +1,170★ —— 35.2 万★，第 16 次上榜。Matt Pocock 的工程技能包，核心是 /grill-me：先让 agent 把你问清楚，再准你动代码。",
    ["<strong>agent 没做对你要的东西：</strong>你以为它懂了，看到成品才发现方向全偏，返工成本最高。",
     "<strong>agent 话太多、改太杂：</strong>一次改动顺带重排三个文件，审都没法审。",
     "<strong>工程纪律散在脑子里：</strong>术语、领域模型、ADR 没有落盘的地方，每个会话都要重新讲。"],
    ["装两行就位：<pre><code>npx skills add mattpocock/skills</code></pre>，然后每个仓库跑一次 <pre><code>/setup-matt-pocock-skills</code></pre> 配好 issue tracker 和标签。",
     "动代码前用 <pre><code>/grill-me</code></pre>，要顺带产出 GLOSSARY.md 和 ADR 就用 <pre><code>/grill-with-docs</code></pre>。",
     "重构前用 <pre><code>/improve-codebase-architecture</code></pre> 扫一遍架构加深点，它出 HTML 报告再逐条问你要不要改。"],
    ["<strong>判断：</strong>5 月 13 日首次上榜时 7.69 万★，今天 35.2 万★，七个月多出 27.5 万★；技能包这条线里它一直是那把尺子。",
     "<strong>判断：</strong>整个包只解决一件事——把「对齐」变成可调用的一步；这比再多几个自动化技能更接近工程团队真正卡住的地方。",
     "<strong>判断：</strong>第 16 次上榜还带 +1,170★，说明刷技能包的人没有跟着热潮退场，需求已经常态化。"],
    ["agent-skills", "coding-agent", "engineering", "alignment", "shell"])

add("0x4m4", "hexstrike-ai", "Python", "15,480", "3,246", "654",
    "🔥 +654★ —— 1.55 万★，首登。MCP 渗透测试平台 v6.0：150+ 安全工具、12+ 自主 agent，Claude、GPT、Copilot 接上就能跑完整评估。",
    ["<strong>安全工具各管一段：</strong>侦察、Web、密码、逆向十几类工具各一套命令行，串起一条链全靠人记参数。",
     "<strong>安全 agent 没手脚：</strong>模型只会在对话框里分析，真去扫还缺工具调用和结果回灌。",
     "<strong>结论没法复现：</strong>扫描报告只写「这里有洞」，不给出可复跑的请求与证据，开发不认。"],
    ["克隆后建虚拟环境装依赖：<pre><code>pip3 install -r requirements.txt</code></pre>，再按 README 的清单装齐安全工具组。",
     "起服务：<pre><code>python3 hexstrike_server.py</code></pre>，在 Cursor、Claude Desktop 或 VS Code Copilot 里把它注册成 MCP 服务器。",
     "客户端可接 5ire、Roo Code、VS Code Copilot 等任意 MCP 客户端，多 agent 模式下由决策引擎自己挑测试策略。"],
    ["<strong>判断：</strong>仓库 2025 年 7 月建，一年半后才上榜——它等的不是自己成熟，而是 MCP 被各家客户端接受这个前提。",
     "<strong>判断：</strong>把 150 个攻击工具交给自主 agent，先要定的是范围授权和审计日志，模型强弱反而次要。",
     "<strong>判断：</strong>安全能力也被打包成 MCP 服务后，中小团队第一次能在自己环境里跑红队流程。"],
    ["security", "mcp", "pentest", "autonomous-agent", "python"])

add("fastrepl", "anarlog", "Rust", "10,870", "894", "598",
    "🔥 +598★ —— 1.09 万★，首登。本地优先的开源会议记事本：不派 bot 进会，直接录设备音频，转写和笔记落在本机 SQLite。",
    ["<strong>会议 bot 进会就被看见：</strong>客户会议里多一个记录机器人，隐私和观感都不对。",
     "<strong>纪要存在别人云上：</strong>录音、转写全走厂商服务器，合规过不去。",
     "<strong>Electron 壳越用越沉：</strong>五千条笔记列个表要等四秒，空闲就吃近 1GB 内存。"],
    ["<pre><code>brew install --cask anarlog</code></pre>；Windows、Linux 的 beta 包在官网下载。",
     "自带模型在 Apple Silicon 上实时转写，其余平台用 Whisper 批量转；接 Ollama 或 LM Studio 后总结和提问也留在本机。",
     "笔记和转写都在本地 SQLite，录音是普通文件，随时导出 Markdown；不登录账号也能录音记笔记。"],
    ["<strong>判断：</strong>2.0 换成 Rust 的 GPUI 重写，官方 macOS 对比数据是冷启动 4,404.8ms→248.7ms、空闲内存 985.1MiB→52.2MiB；本地优先有人拿工程指标兑现。",
     "<strong>判断：</strong>MIT 许可加上可换本地模型，它抢的是 Granola 那批用户里对企业合规最敏感的一层。",
     "<strong>判断：</strong>建仓 2024 年底、2026 年才起量，说明会议纪要这个品类的胜负手已经落在数据放哪儿。"],
    ["meeting-notes", "local-first", "transcription", "privacy", "rust"])

add("google-gemini", "gemini-skills", "Python", "6,869", "701", "464",
    "🔥 +464★ —— 6,869★，首登。Google 官方的 Gemini API 技能库：把 SDK 用法和最佳实践打包成 agent 能直接读的 skill。",
    ["<strong>模型的知识停在训练时：</strong>API 的 interactions 端点、thought signatures 这类新约定，模型自己不知道。",
     "<strong>培训文档写给人看：</strong>文档改成 markdown，agent 还是会在错误的地方拼 SDK 调用。",
     "<strong>各家客户端格式不同：</strong>一套提示词，Claude Code、Cursor、Codex 各要改一遍。"],
    ["用 Vercel skills CLI 装：<pre><code>npx skills add google-gemini/gemini-skills</code></pre>，也可以只装 gemini-api-dev 一个。",
     "Claude Code 用插件市场注册后安装；Cursor、Codex 走各自市场的源。",
     "装上后让 agent 写 Gemini 调用，文本、多轮、函数调用、结构化输出、图像与语音生成都在同一个 skill 里覆盖。"],
    ["<strong>判断：</strong>README 给的自家评测是：加这个 skill 后 Gemini 3 Flash 的 API 代码正确率到 87%、3.1 Pro 到 96%——厂商开始直接把文档写成 agent 的入口。",
     "<strong>判断：</strong>2 月建仓、10 个月后上榜，靠的是第三方 skills CLI 成了通用分发层，官方包才轮得到被装进各家客户端。",
     "<strong>判断：</strong>当模型厂商亲自供 skill，第三方写的 API 教程会先被挤掉，因为准确性差一档就是踩坑。"],
    ["gemini", "agent-skills", "sdk", "google", "developer-tools"])

add("commaai", "openpilot", "Python", "66,037", "11,631", "383",
    "🔥 +383★ —— 6.6 万★，首登。开源的驾驶辅助系统，支持 325+ 车型，配自家 comma four 硬件；2016 年建仓，十年里第一次进榜。",
    ["<strong>原厂 ADAS 是黑盒：</strong>识别与决策不公开，出问题查不到，也没法自己改。",
     "<strong>自己写驾驶栈门槛高：</strong>车型信号、安全模型、测试设备三样缺一不可。",
     "<strong>安全不能靠演示：</strong>辅助驾驶要能解释每一次干预，还要按车型回归测试。"],
    ["硬件要 comma four 加车型线束，装在 325+ 支持车型之一上；软件在设备里填 <pre><code>openpilot.comma.ai</code></pre> 即可安装发行版。",
     "本地开发：克隆仓库后跑 <pre><code>bash <(curl -fsSL openpilot.comma.ai)</code></pre>，或按 docs 装开发环境。",
     "安全模型用 C 写在 opendbc 和 panda 两个仓，带每车型的软硬件在环测试，对照 ISO 26262 的流程文档在 docs/SAFETY.md。"],
    ["<strong>判断：</strong>十年老仓第一次上榜，跟大模型热潮无关，靠的是开源驾驶辅助在真实车型上真能跑。",
     "<strong>判断：</strong>6.6 万★ 里大部分是硬件用户带出来的，开源加自研硬件是它和车企闭源栈最直接的差别。",
     "<strong>判断：</strong>端到端模型上车被各家发布会讲完之后，能公开安全模型和回归测试的项目反而更少，它就成了参照物。"],
    ["autonomous-driving", "robotics", "adas", "open-hardware", "python"])

add("google", "GNM", "Python", "2,455", "258", "329",
    "🔥 +329★ —— 2,455★，首登。Google 的生成式人体测量模型：先开源 GNM Head（身份、表情、头姿可分别调的 3D 统计头模），12 月 17 日补上 GNM Prediction 感知栈。",
    ["<strong>3D 人头模型各家用各的参数：</strong>换一个模型就要重标一遍数据，跨项目没法复用。",
     "<strong>只有网格没有感知：</strong>给一张图配不上模型，拟合流程要自己拼。",
     "<strong>学术模型不能商用：</strong>许可一卡，产品侧根本不敢接。"],
    ["装环境要 LLVM 和 ffmpeg，再按仓库说明装 GNM 的 Python 包。",
     "GNM Head 同时给 NumPy、JAX、PyTorch、TensorFlow 四套后端，参数可以按语义采样。",
     "配单目拟合用 GNM Prediction；技术报告在 arXiv 2607.23687。"],
    ["<strong>判断：</strong>Apache 2.0 直接允许商用，这一条决定了它和学术 3DMM 的竞争不在精度，而在法务能不能过。",
     "<strong>判断：</strong>12 月 17 日刚发 Prediction，两天后上榜——这种热度来自发布节奏，不是长期积累的自然流量。",
     "<strong>判断：</strong>3D 人头是数字人和具身仿真的上游资产，Google 用开源占位，等下游都长在它的参数体系上。"],
    ["3d-model", "computer-vision", "generative-models", "google", "python"])

add("NVIDIA", "physicsnemo", "Python", "3,983", "903", "305",
    "🔥 +305★ —— 3,983★，首登。NVIDIA 的物理 AI 框架：PyTorch 原生，网格、点云、图都能算，ShardTensor 能把一个高分辨率样本切到多张卡上。",
    ["<strong>科学计算 AI 没有统一底座：</strong>气动、气象、结构各写一套训练脚本，换个域就重来。",
     "<strong>大样本单卡放不下：</strong>一个高分辨率网格没法沿 batch 切，常规 DDP 帮不上。",
     "<strong>论文代码用不起来：</strong>能复现的数字有，能上生产的数据管线和采样代码没有。"],
    ["<pre><code>pip install \"nvidia-physicsnemo[cu13]\"</code></pre>，CUDA 12 或源码安装按文档换。",
     "从 recipe 起步：外部气动、数据中心气流、全球天气与洪水、变形的结构仿真各有现成例子。",
     "单样本太大用 ShardTensor 做域并行，和 DDP、FSDP2 叠着用；GNN、神经算子等模型族按域挑。"],
    ["<strong>判断：</strong>2023 年 1 月建仓，快三年才上榜，热度是跟着 AI for science 那条叙事过来的。",
     "<strong>判断：</strong> NVIDIA 把框架开源，真正锁定的是 GPU 需求：科学计算的算力账单比聊天贵几个量级。",
     "<strong>判断：</strong>单样本能跨卡切分，是物理模型从论文走向工程的关键能力，模型再省显存也绕不开它。"],
    ["scientific-ml", "physics", "pytorch", "nvidia", "hpc"])

add("p-e-w", "heretic", "Python", "47,924", "10,350", "218",
    "🔥 +218★ —— 4.79 万★，第 10 次上榜。训练无关的模型改造工具：去掉审查、压掉套话、降低谄媚。作者 11 月 28 日把仓库归档，社区还没人接手。",
    ["<strong>模型拒绝回答不是配置项：</strong>想改行为通常得微调，一次几万块算力。",
     "<strong>改完不知好坏：</strong>没有对照打分，改轻了没用、改重了模型坏掉。",
     "<strong>工具依赖作者：</strong>一个人的项目停更，用户手里就只剩冻结的旧版。"],
    ["<pre><code>pip install -U heretic-llm</code></pre>，环境要 Python 3.10+ 和 PyTorch 2.6+。",
     "直接跑 <pre><code>heretic Qwen/Qwen3-4B-Instruct-2507</code></pre>，默认做拒绝抑制；RTX 3090 上约 30-40 分钟。",
     "换目标行为就写自己的 scorer 插件；行为由 Optuna 的 TPE 优化器找参数，修饰器可选 ARA 或传统的 abliteration。"],
    ["<strong>判断：</strong>归档后仍带 +218★ 上榜，作者在 issue 601 里明确说不指定继任者，热度是社区在找可用替代品的路上刷出来的。",
     "<strong>判断：</strong>从 5 月 2.2 万★ 到现在 4.79 万★，它火的时候正好是各家收紧拒答规则的周期，需求对着厂商的策略走。",
     "<strong>判断：</strong>一个人的项目做到 4.8 万★ 再归档，说明这类工具的维护成本压在单人身上，靠热度撑不出团队。"],
    ["llm", "model-editing", "abliteration", "open-weights", "python"])

add("ahujasid", "mcp-for-blender", "Python", "40,033", "3,764", "197",
    "🔥 +197★ —— 4.0 万★，第 2 次上榜。Blender 的 MCP 插件（原 blender-mcp）：让 LLM 通过 socket 服务器建模、调材质、渲染，还能顺手拉资产。",
    ["<strong>Blender 脚本门槛高：</strong>想批量建场景、调材质，得写一段 bpy 脚本才知道结果。",
     "<strong>AI 写完看不见效果：</strong>生成完不听回话，只能人来看一眼再回去改。",
     "<strong>资产散在外部网站：</strong>模型、贴图、HDRI 要一个个下，自动化流程到这里断掉。"],
    ["一条命令装好客户端和 Blender addon，也可以 <pre><code>uvx mcp-for-blender</code></pre> 手动起服务。",
     "在 Blender 里开 addon 的 socket 服务，用 Claude 等客户端连上就能调用工具。",
     "要查结果可以让它用多角度、线框、X 光、动画条视图验证，也能直接让 AI 写 Blender Python。"],
    ["<strong>判断：</strong>11 月 13 日首次上榜时 34,277★，今天 40,033★；改名不改命令（uvx blender-mcp 仍能跑），迁移设计做得比多数改名项目稳。",
     "<strong>判断：</strong>它把 Poly Haven、Sketchfab、Meshy、Tripo 都接进来，又卖不用自带 API key 的 Premium，工具的变现方式是在生成资产上抽成。",
     "<strong>判断：</strong>视觉验证这一项是关键：agent 能截图看自己的建模结果，MCP 才算真能干活的接口，而不是只会发指令。"],
    ["blender", "mcp", "3d-modeling", "llm", "creative-tools"])

add("CloakHQ", "CloakBrowser", "Python", "36,181", "3,095", "165",
    "🔥 +165★ —— 3.62 万★，首登。在 Chromium 源码层打了 108 个补丁的隐身浏览器，Playwright 和 Puppeteer 换个 import 就能用。",
    ["<strong>JS 注入的隐身脚本会被认出：</strong>playwright-stealth、undetected-chromedriver 每更一次 Chrome 就失效。",
     "<strong>反爬挡在正经采集前面：</strong>数据拿不到，测试环境和线上行为还不一致。",
     "<strong>agent 被指纹拦住：</strong>浏览器自动化框架跑两步就撞验证码，整套流程停转。"],
    ["<pre><code>pip install cloakbrowser</code></pre> 或 <pre><code>npm install cloakbrowser</code></pre>，会自动下对应平台的二进制。",
     "Playwright、Puppeteer 的代码原样保留，换掉 import，需要像人一样移动就开 humanize=True。",
     "浏览器用 AI agent 框架的也能直接接：browser-use、Crawl4AI、Scrapling、Stagehand、LangChain 都有集成说明。"],
    ["<strong>判断：</strong>README 说 Pro 能拿 0.9 的 reCAPTCHA v3 分、过 Cloudflare Turnstile，测试对象是 50+ 个检测站；真不真得自己验，但方向是把指纹改在 C++ 层。",
     "<strong>判断：</strong>它不卖打码服务，卖的是让验证码不出现，所以收费点落在更新速度上——旧二进制会慢慢失效，免费版只给最新构建。",
     "<strong>判断：</strong>源级补丁加编译分发，意味着这类工具每更一次 Chromium 就要重打一遍，门槛在维护不在想法。"],
    ["browser-automation", "stealth", "playwright", "chromium", "anti-bot"])

add("Shubhamsaboo", "awesome-llm-apps", "Python", "148,559", "21,931", "126",
    "🔥 +126★ —— 14.9 万★，第 4 次上榜。100+ 个开源的 AI agent、agent skill 和 RAG 应用的合集，Apache-2.0，克隆就能改。",
    ["<strong>示例跑不起来：</strong>教程里给的代码半年就过期，clone 完第一步就报错。",
     "<strong>不知道从哪个开始抄：</strong>agent 框架几十家，场景又各不相同。",
     "<strong>学完没有能用的东西：</strong>读完一篇还是一片空白，没有可改的底座。"],
    ["要一个技能就一行：<pre><code>npx skills add</code></pre> 装对应的 agent skill 模板。",
     "克隆仓库，按分类挑模板：Agent Skills、Coding Agent Plugins、独立应用、入门和进阶 agent、常驻 agent、多 agent 团队。",
     "每个模板自带跑法和依赖，也能换本地模型或其他厂商的 key。"],
    ["<strong>判断：</strong>2024 年 4 月建仓，如今 14.9 万★，靠的是它从应用合集扩到了技能和插件的分发口。",
     "<strong>判断：</strong>README 里的 100+ 模板每个都过安全与评测 CI，这让它比一般 awesome 列表多了一层可执行的信任。",
     "<strong>判断：</strong>合集比单个项目活得久，因为它不维护功能，只维护收录标准；但读者能拿到的深度取决于作者跟不跟得上。"],
    ["awesome-list", "llm-apps", "agent-skills", "rag", "python"])

add("rohitg00", "ai-engineering-from-scratch", "Python", "83,643", "15,103", "110",
    "🔥 +110★ —— 8.4 万★，第 8 次上榜。542 节课、20 个阶段的 AI 工程课：从零写模型内部、检索管线和 agent 循环，语言横跨 Python、TypeScript、Rust、Julia、Go。",
    ["<strong>框架调用掩盖故障：</strong>loss 出 NaN 或 agent 反复调同一个工具，只会调库的人找不到该看哪一行。",
     "<strong>课程停在 API 层面：</strong>会写 prompt 不等于懂运行原理。",
     "<strong>学完手里没留下来东西：</strong>没有可交给 agent 复用的产物。"],
    ["在官网按学习路线走，或 <pre><code>npx skills add rohitg00/ai-engineering-from-scratch</code></pre> 把 coding agent 变成导师。",
     "每节课四步：问题、从零实现、对照生产工具做同一件事、交付一份能留着的产物（如 skill-agent-loop.md）。",
     "有 interaction lab 可以本地跑代码，完成的项目挑战也能进作品集。"],
    ["<strong>判断：</strong>12 月 10 日第 7 次上榜时 82,895★，9 天后 83,643★，星数在涨但日增从两千掉到 +110，课程类项目的曲线比工具平滑得多。",
     "<strong>判断：</strong>它和 mattpocock/skills 用同一套分发：课程本身装进 skills，读者不用离开 agent 就能上课。",
     "<strong>判断：</strong>9 个月从 9,520★ 涨到 8.36 万★，这类内容的增长来自模型框架更新快了以后，所有人都在补底层这一课。"],
    ["ai-education", "curriculum", "from-scratch", "agents", "python"])

add("antirez", "ds4", "C", "24,774", "2,445", "75",
    "🔥 +75★ —— 2.48 万★，首登。antirez 的 DwarfStar：专为 DeepSeek V4 Flash、GLM、Qwen 等几款开源权重模型写的本地推理引擎，Metal、CUDA、ROCm 全覆盖。",
    ["<strong>通用 runner 不够快：</strong>llama.cpp 求全，针对某几个模型的极致优化没有人做。",
     "<strong>消费级硬件跑大模型：</strong>显存和长上下文的 KV 缓存一直是拐点。",
     "<strong>推理层要自己编译：</strong>换个模型一大堆参数和脚本，装一次半天。"],
    ["只吃项目自己的 GGUF 文件，不是通用 GGUF runner；按 README 拉模型和二进制。",
     "Metal、CUDA、ROCm 三种后端，桌面和一体机（Strix Halo）都在支持范围。",
     "仓库自带模型加载、prompt 渲染、tool call、KV 状态、HTTP server 和 coding agent 的集成测试。"],
    ["<strong>判断：</strong>antirez（Redis 作者）5 月建仓，首登；README 直说项目是在 AI coding agent 强辅助下写的，这句披露本身就是信号。",
     "<strong>判断：</strong>llama.cpp 之后，「窄而专的推理引擎」成了一类新项目：只支持几款模型，换速度。",
     "<strong>判断：</strong>作者说随 AI 变了的不只是写代码，还有用户会直接让 agent 按自己的硬件改软件；小团队的维护经济学要重算。"],
    ["inference", "local-llm", "gguf", "metal", "c"])

TOPIC = ("🔥 <strong>今日主题：技能包成了新项目的默认包装。</strong>"
         "cinetic（+1,319★，动效设计技能）、mattpocock/skills（+1,170★，第 16 次）、"
         "gemini-skills（+464★，Gemini 官方 API 技能）、hexstrike-ai（+654★，150+ 工具的渗透测试 MCP 平台）、"
         "anarlog（+598★，本地优先的会议记事本）、openpilot（+383★，十年老仓首次上榜的驾驶辅助）、"
         "Google GNM（+329★，开源 3D 统计头模）、NVIDIA physicsnemo（+305★，物理 ML 框架）、"
         "heretic（+218★，归档后仍上榜）、mcp-for-blender（+197★，改名不改命令）、"
         "CloakBrowser（+165★，源码级隐身浏览器）、awesome-llm-apps（+126★，100+ agent 模板）、"
         "ai-engineering-from-scratch（+110★，542 节课也装进 skills）、ds4（+75★，antirez 的专用推理引擎）。"
         "9 条首登、串起动画、安全、会议、机器人和科学计算，它们共同点是都能一句话装进 coding agent："
         "入场券从写出一个应用，变成了写成一条能装上的 skill。")

# ---------------------------------------------------------------------------
with open(DATA, encoding="utf-8") as fh:
    data = json.load(fh)

prior = {}
for day in data["days"]:
    for p in day["projects"]:
        k = (p.get("owner"), p.get("name"))
        prior[k] = max(prior.get(k, 0), p.get("count") or 0)

gap = (datetime.strptime(TODAY, "%Y-%m-%d")
       - datetime.strptime(data["lastUpdated"], "%Y-%m-%d")).days
assert gap >= 2, gap

for i, p in enumerate(P, 1):
    p["rank"] = i
    p["count"] = 1 + prior.get((p["owner"], p["name"]), 0)

new_day = {"date": TODAY, "label": "今天", "icon": "", "projects": P}

today = datetime.strptime(TODAY, "%Y-%m-%d")
for day in data["days"]:
    d = (today - datetime.strptime(day["date"], "%Y-%m-%d")).days
    if d <= 0:
        day["label"] = "今天"
    elif d == 1:
        day["label"] = "昨天"
    elif d == 2:
        day["label"] = "前天"
    else:
        day["label"] = "%d天前" % d

data["days"].insert(0, new_day)
data["lastUpdated"] = TODAY
data["topic"] = TOPIC

assert all(p.get("badge") in ("新面孔", "连登") for p in data["days"][0]["projects"])
assert len(data["days"]) == 112, len(data["days"])

with open(DATA, "w", encoding="utf-8") as fh:
    json.dump(data, fh, ensure_ascii=False, indent=2)

print("写入完成：%s，%d 个项目，总天数 %d" % (TODAY, len(P), len(data["days"])))
for p in P:
    print("  %2d. %-38s +%-6s %8s★ count=%d" % (
        p["rank"], p["fullName"], p["starsToday"], p["stars"], p["count"]))
