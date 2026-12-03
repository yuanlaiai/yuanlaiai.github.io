#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-04 榜单更新（gap=2 平铺日：全部新面孔，14 条）"""
import json
from datetime import datetime

DATA = "/Users/xuefei/ai_project/yuanlaiai/yuanlaiai.github.io/data.json"
TODAY = "2026-12-04"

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


# ---- 顺序即 rank：按 starsToday 降序 ----
add("elementalsouls", "Claude-BugHunter", "Python", "34,402", "3,366", "1,418",
    "🔥 当天最高 +1,418★ —— 3.44 万★，第 10 次上榜。85 个技能、16 个斜杠命令、681 份披露报告拆成四层：先想、打 Web、打边界、交付。",
    ["<strong>挖洞知识不成体系：</strong>方法、payload、绕过表散在博客和笔记里，实战凑不齐一条链路。",
     "<strong>边界资产最难打：</strong>M365/Entra、Okta、vCenter、SSL-VPN 这些企业外围，公开资料只到 CVE 编号。",
     "<strong>写到报告就散架：</strong>严重性评级、OOS 反驳、PII 脱敏，每份报告重新发明一遍流程。"],
    ["把 skills 目录放进 Claude Code 技能路径，重启后按话题自动触发。",
     "打 Web 应用时用 58 个 hunt-* 技能里的检测模式与链式模板，别手搓字典。",
     "收尾走 triage-validation 的七问门禁与 VRT 评级，证据脱敏一步到位。"],
    ["<strong>判断：</strong>十天第 10 次上榜，从 8 月 1.6 万★ 到现在 3.44 万★，翻倍来自安全从业者的日常复访。",
     "<strong>判断：</strong>四层结构比技能数量值钱，它把一次红队作业从想法到交付框成流程。",
     "<strong>判断：</strong>README 反复强调 stay in scope。工具越强，越需要把授权边界写进流程。"],
    ["security", "red-team", "claude-skills", "bug-bounty", "pentest"])

add("firecrawl", "firecrawl", "TypeScript", "216,216", "11,535", "969",
    "🔥 今天反超到第二 —— +969★，21.6 万★，第 8 次上榜。搜索、抓取、接 550+ 数据源走同一个 API，吐出来直接是干净 Markdown。",
    ["<strong>爬虫写完就失效：</strong>反爬一改解析全崩，维护像打地鼠。",
     "<strong>噪声吃掉上下文：</strong>抓下来一半是导航和广告，token 花在没用的地方。",
     "<strong>十套解析并行：</strong>搜索、网页、结构化站点各接各的，最后没人敢动。"],
    ["用官方 SDK 或 /scrape、/crawl 端点，一次调用拿到 markdown。",
     "不想托管就自部署开源版，跑在自己的机器上。",
     "配 /search 或数据源接口做检索增强，别把抓取和检索拆成两条线。"],
    ["<strong>判断：</strong>日增反超 Claude-BugHunter，说明当下最紧的瓶颈不是技能，是喂给 agent 的原料。",
     "<strong>判断：</strong>21.6 万★ 的爬虫项目，护城河在清洗加结构化，以及 550 个数据源的接入量。",
     "<strong>判断：</strong>开源版能自部署，托管服务才是收入来源。用之前先想清楚数据允不允许出门。"],
    ["scraping", "rag", "api", "markdown", "data"])

add("obra", "superpowers", "Shell", "332,232", "29,726", "906",
    "🔥 第 30 次上榜 —— +906★，33.2 万★。给编码 agent 装一套开发方法论：先问清要什么，再拆成能读完的小块，然后才写代码。",
    ["<strong>一看到需求就开写：</strong>方向错了才发现，返工比从零做还贵。",
     "<strong>规格没人读完：</strong>几十页文档躺在仓库里，执行时无人对照。",
     "<strong>换客户端就重教：</strong>Claude Code、Codex、Cursor 各一套工作流，团队里三种习惯并存。"],
    ["按 README 安装段挑客户端，十几家（含 Hermes Agent）都有对应命令。",
     "启动后它会追问真实目标，把 spec 分块推给你确认。",
     "走偏时按 When Something Goes Wrong 一节的回退流程重来。"],
    ["<strong>判断：</strong>第 30 次上榜，早已不是「新项目」而是标配：装它成了编码 agent 的默认动作。",
     "<strong>判断：</strong>它卖的是纪律，把先想清楚再动手固化进流程，比升级模型便宜。",
     "<strong>判断：</strong>30 次里没有一次靠新功能冲榜，全是复访，这就是方法论的复利。"],
    ["agent", "methodology", "claude-code", "workflow", "skills"])

add("cathrynlavery", "diagram-design", "HTML", "78,549", "5,462", "761",
    "🔥 让 agent 画好看的图 —— +761★，7.85 万★，第 12 次上榜。52 种图型，输出自包含的 HTML+SVG，还能抓你网站的配色和字体。",
    ["<strong>Mermaid 生成的图一眼假：</strong>阴影、圆角、字体全一样，放进方案书掉档次。",
     "<strong>品牌一致性靠人盯：</strong>每张图手动改配色，改完十张已经不是一个风格。",
     "<strong>改图要回工具里：</strong>代理生成的图想微调，得重新描述一遍。"],
    ["<pre><code>npx skills add cathrynlavery/diagram-design</code></pre> 装进任意支持 Agent Skills 的客户端。",
     "直接用中文描述：给我一张前后端加 Redis 的架构图，或者 Q2 项目的影响/成本四象限。",
     "一句 onboard 到你站点，它会把配色和字体拉下来；也能从 drawio/mermaid/excalidraw/plantuml 导入。"],
    ["<strong>判断：</strong>连上榜三天，日增稳定在 +700 以上，说明「图好不好看」是真实付费痛点，不是审美偏好。",
     "<strong>判断：</strong>单文件 HTML+SVG 是聪明选择，双击就能看，发微信、贴 Notion、进 PPT 都不用导出。",
     "<strong>判断：</strong>它证明了技能包也能卖出设计价值，不必都去卷代码生成。"],
    ["diagram", "agent-skills", "svg", "branding", "design"])

add("zhouxiaoka", "autoclip", "Python", "21,550", "2,987", "702",
    "🔥 开源版 OpusClip —— +702★，2.16 万★，第 9 次上榜。6 种直播回放源，OBS 下播后自动排队出片，还带 MCP server。",
    ["<strong>直播录完还得熬夜剪：</strong>两小时回放挑高光、裁切、配字幕，一晚上就没了。",
     "<strong>云端工具按月收费：</strong>素材上传排到明天，订阅费和隐私一起交代出去。",
     "<strong>一套素材要发五六个平台：</strong>比例、封面、标题每样重做一遍。"],
    ["从 releases 下桌面版，拖入链接、本地文件或 OBS/Twitch/YouTube/Kick/Discord 回放。",
     "接 OBS WebSocket（4455），下播用 <pre><code>-c copy</code></pre> 无损切片自动排队。",
     "接 MCP server 让 agent 触发剪辑，或 Ollama/LM Studio + Whisper 全离线跑。"],
    ["<strong>判断：</strong>连续三次上榜且日增从 +733 稳到 +702，说明创作者的钱包和耐心都在本地工具这边。",
     "<strong>判断：</strong>MCP server 比多支持一个平台更关键，它把剪辑变成 agent 可调用的动作。",
     "<strong>判断：</strong>本地优先加 13 种语言界面，目标用户从一开始就是海外创作者。"],
    ["video", "clipping", "local-first", "mcp", "creator"])

add("mvanhorn", "last30days-skill", "Python", "80,202", "7,386", "687",
    "🔥 自封「第一的 agentic 社媒搜索」 —— +687★，8 万★，第 10 次上榜。Reddit、HN、Polymarket、GitHub 开箱即用，专利与招聘页也能查。",
    ["<strong>搜索引擎被 SEO 洗了：</strong>搜一个话题，前十条是内容农场。",
     "<strong>多平台要开一堆标签页：</strong>Reddit、HN、X 各一个界面，最后自己汇总。",
     "<strong>时效性无法控制：</strong>只要最近 30 天，得一条条看日期。"],
    ["Claude Code：<pre><code>/plugin marketplace add mvanhorn/last30days-skill</code></pre> 再 install。",
     "其它客户端：<pre><code>npx skills add mvanhorn/last30days-skill -g</code></pre> 全局安装。",
     "跑一次走完引导，解锁 X、YouTube、TikTok、arXiv、Techmeme，之后一句话出简报。"],
    ["<strong>判断：</strong>README 抬头从「一个技能」改成了「第一的 agentic 社媒搜索」，定位正在从工具往产品挪。",
     "<strong>判断：</strong>把 upvote、点赞、Polymarket 赔率当排序信号，比编辑推荐难刷得多。",
     "<strong>判断：</strong>零配置即可跑是扩散关键，注册门槛每加一步就流失一半用户。"],
    ["research", "agent-skills", "search", "social", "briefing"])

add("HKUDS", "CLI-Anything", "Python", "70,512", "6,613", "588",
    "🔥 给所有软件套一层 CLI 让 agent 能用 —— +588★，7.05 万★，第 15 次上榜。18 个真实应用 demo、2,461 个测试通过，cli-hub install 一键装。",
    ["<strong>GUI 软件没有 API：</strong>agent 只能截图点鼠标，慢且脆，改个版就失效。",
     "<strong>适配层写一次用一次：</strong>每个软件单独包装，写完没人复用。",
     "<strong>输出格式不统一：</strong>agent 解析靠猜，换个软件就得改 prompt。"],
    ["<pre><code>pip install cli-anything-hub</code></pre>",
     "<pre><code>cli-hub install &lt;name&gt;</code></pre> 浏览并安装社区建好的 CLI。",
     "自建 harness 后提 PR，hub 立即更新。"],
    ["<strong>判断：</strong>15 次上榜、日增稳在 +600 上下，说明「给软件装手脚」已经进入长尾收获期。",
     "<strong>判断：</strong>2,461 个测试与 18 个 demo 让产出可验证（CAD、3D 场景、字幕），比 prompt 包装项目高一个层级。",
     "<strong>判断：</strong>中心化 hub 加社区 PR 抢的是 agent 与软件之间的标准接口，比单个工具值钱。"],
    ["cli", "agent", "harness", "automation", "agent-native"])

add("jingyaogong", "minimind", "Python", "75,269", "9,973", "512",
    "🔥 3 块钱 2 小时训出 64M 小模型 —— +512★，7.53 万★，第 9 次上榜。预训练到 RLHF、Agentic RL、蒸馏整条链路全开源，单卡可复现。",
    ["<strong>教程停在调 API：</strong>想从零训一个模型，找不到完整可跑的代码。",
     "<strong>论文与实现差一截：</strong>数据清洗、超参、训练细节，论文里不写全。",
     "<strong>RLHF 无处下手：</strong>PPO、DPO、GRPO 讲得多，能跑起来的项目少。"],
    ["<pre><code>git clone https://github.com/jingyaogong/minimind</code></pre> 后按 README 装依赖。",
     "下载数据集，按 Pretrain、SFT、LoRA/DPO、RLAIF 顺序跑各阶段脚本。",
     "同仓库还有 -V 视觉版、-O 多模态版、-dLM 扩散语言模型可参考。"],
    ["<strong>判断：</strong>主线模型约是 GPT-3 的 1/2700，价值不在能力，在每一环都能自己搓一遍。",
     "<strong>判断：</strong>覆盖 MoE、数据清洗、RLAIF（PPO/GRPO/CISPO）、Tool Use、Agentic RL，比多数付费课程完整。",
     "<strong>判断：</strong>中文文档加单卡成本，是它反复上榜的原因：教学类项目复访率天然高于工具类。"],
    ["llm", "from-scratch", "training", "rl", "tutorial"])

add("google-labs-code", "stitch-skills", "TypeScript", "16,101", "1,844", "493",
    "🔥 Google Stitch 官方技能包 —— +493★，1.61 万★，第 7 次上榜。设计、构建、工具三组插件，跟 Agent Skills 开放标准走，Codex 与 Claude Code 都能装。",
    ["<strong>设计稿到代码断层：</strong>UI 图转成组件，样式、间距、状态全靠人补。",
     "<strong>每个客户端一套玩法：</strong>Codex 用 marketplace，Claude Code 用 npx，Cursor 又是另一套。",
     "<strong>设计系统对不齐：</strong>生成的组件和现有 token 打架。"],
    ["Codex：<pre><code>codex plugin marketplace add google-labs-code/stitch-skills --ref main</code></pre>",
     "Claude Code 与 Cursor：<pre><code>npx plugins add google-labs-code/stitch-skills</code></pre>",
     "按需只装 stitch-design、stitch-build、stitch-utilities 中的一组。"],
    ["<strong>判断：</strong>日增从 +399 涨到 +493，Google 这套技能包正在被设计团队当默认起点。",
     "<strong>判断：</strong>三组插件就是三段流水线：设计、构建、工具。拆得越细，越容易被别家复用。",
     "<strong>判断：</strong>与 Stitch 绑定意味着它是入口而非独立工具，长期价值随 Stitch 采用率浮动。"],
    ["google", "agent-skills", "ui-design", "codegen", "plugin"])

add("Tracer-Cloud", "opensre", "Python", "18,005", "2,419", "366",
    "🔥 让 agent 修 CI —— +366★，1.8 万★，第 5 次上榜。CI 只告诉你挂了，它读失败日志、追到根因、把修复推给你审。自托管、用自己的模型。",
    ["<strong>CI 只说挂了不说原因：</strong>翻几百行日志找那一行报错。",
     "<strong>修复靠人肉：</strong>同一个 flaky 测试，三个月里修了五遍。",
     "<strong>日志不敢外传：</strong>托管型诊断服务要读你的构建日志和仓库结构。"],
    ["macOS/Linux：<pre><code>curl -fsSL https://install.opensre.com | bash -s -- -gh</code></pre>",
     "在代码仓库里运行 <pre><code>opensre</code></pre>，指向失败的 workflow run。",
     "它给出根因和补丁，你审完再合，模型与凭据留在自己这边。"],
    ["<strong>判断：</strong>三次上榜日增稳步上行，说明「修 CI」是少数能被验证的 agent 场景：测试转绿就是结论。",
     "<strong>判断：</strong>自托管加自带模型，卖的是合规不是能力，这在企业采购里往往才是决定因素。",
     "<strong>判断：</strong>README 仍写 public alpha，现在上车的人是在替他们做集成测试。"],
    ["ci-cd", "agent", "devops", "self-hosted", "reliability"])

add("Imbad0202", "academic-research-skills", "Python", "59,555", "4,521", "153",
    "🔥 把论文流程写成 Claude 技能 —— +153★，5.96 万★，第 6 次上榜。研究、写作、评审、修改、定稿五阶段各有 skill，带 Zenodo DOI 与七种语言文档。",
    ["<strong>一段段生成，前后不连贯：</strong>用 AI 写论文常见的结果是每节都通顺，合起来不像一篇。",
     "<strong>流程每次重启：</strong>不同期刊格式、审稿意见回应，全靠人脑记着走。",
     "<strong>经验不可复用：</strong>好用的 prompt 躺在聊天记录里，换个人就得重教。"],
    ["<pre><code>/plugin marketplace add Imbad0202/academic-research-skills</code></pre>",
     "<pre><code>/plugin install academic-research-skills</code></pre> 装完即用。",
     "<pre><code>/ars-plan</code></pre> 用苏格拉底式提问把论文结构走一遍，再逐节推进。"],
    ["<strong>判断：</strong>五个月里第 6 次上榜，学术场景的复访率比多数编码工具都高。",
     "<strong>判断：</strong>把研究流程切成分阶段 skill，比万能 prompt 稳，技能包能连续上榜是因为分发单元变了。",
     "<strong>判断：</strong>非商用许可意味着它很难进企业流水线，但对研究生和个人研究者是最快的起点。"],
    ["claude-skills", "research", "academic", "writing", "plugin"])

add("superdesigndev", "treg", "Python", "10,185", "1,088", "94",
    "🔥 工具版的 OpenRouter —— +94★，1.02 万★，第 4 次上榜。一个 base URL 一个 token，调上千个按次计费的数据接口，不用挨个注册供应商。",
    ["<strong>数据接口按年订阅：</strong>Semrush $139/月、Moz $99/月、Crunchbase $99/月，只为跑一次也得买整年。",
     "<strong>要么没 API：</strong>邀请制、合作方专用、只开放应用审核，agent 根本接不上。",
     "<strong>密钥散在每个人本机：</strong>团队里谁的 key 都能看到，离职后没人回收。"],
    ["把 agent 指到一个 base URL 并带上 token，先搜任务再调用，按次计价。",
     "自托管也行，官方实例在 treg.to，团队自有密钥留在服务端不落到 agent。",
     "新验证账号送 $1 额度，够把整条链路试通。"],
    ["<strong>判断：</strong>把工具当模型来做路由：模型层已收敛到几家，工具层还在野蛮生长，中间必然出现聚合层。",
     "<strong>判断：</strong>按次计价击中了 agent 的成本结构：任务是一次性的，订阅是持续的。",
     "<strong>判断：</strong>真正的资产是那些「没有公开 API」的账户，谁能合规转售调用权，谁就握住定价权。"],
    ["tools", "api", "agent", "pricing", "router"])

add("FlashML-org", "FreeVideo", "Python", "5,782", "810", "80",
    "🔥 8GB 显存本地生成视频 —— +80★，5,782★，第 4 次上榜。MiniMax H3 跑在 RTX 30 系列上，v0.5 加图像生成，16MP 也能出。",
    ["<strong>生成视频要么云端要么买卡：</strong>按次付费、素材出门，或者直接上 24GB 的卡。",
     "<strong>本地部署门槛高：</strong>量化、加速、显存碎片，装一晚上还在报 OOM。",
     "<strong>质量不可控：</strong>四个档位到底差多少，只能自己一条条试。"],
    ["从 releases 下 Windows/macOS(Apple silicon 预览)/Linux 版，双击运行。",
     "硬件要求写得很直白：RTX 30 系列以上、8GB 显存、16GB 内存，GTX 10/16 与 RTX 20 系列不支持。",
     "社区 gallery 有四个画质档位并排对比，先看效果再决定跑哪档。"],
    ["<strong>判断：</strong>它把本地生成视频的门槛写成硬件清单，这是最诚实的取舍：不承诺人人能跑。",
     "<strong>判断：</strong>基于 MiniMax H3 加自研 VDN 加速，开源生成模型的竞争已下沉到推理优化层。",
     "<strong>判断：</strong>Apple silicon 只有预览、N 卡限定 30 系以上，短期仍是英伟达的专属红利。"],
    ["video-generation", "local-first", "minimax", "vram", "open-weights"])

add("agentscope-ai", "agentscope", "Python", "37,129", "3,979", "70",
    "🔥 阿里系 agent 框架 2.0 —— +70★，3.71 万★，首登。不靠严格 prompt 约束模型，靠模型自己的推理与工具调用能力跑多 agent。",
    ["<strong>多 agent 编排写死在 prompt 里：</strong>换个模型就失效，团队没法迭代。",
     "<strong>语音是个孤岛：</strong>文本 agent 和语音 agent 各一套会话，上下文不共享。",
     "<strong>生产化差口气：</strong>demo 能跑，灰度、路由、SOP 全靠自己接。"],
    ["<pre><code>pip install agentscope</code></pre>，中文文档在 docs.agentscope.io。",
     "用 TeamPipeline 让 leader agent 分配任务给成员 agent，配合 ModelRouterMiddleware 按回复内容切模型。",
     "实时语音走 RealtimeAgent（DashScope/OpenAI/Gemini/xAI），文本与语音共享同一份会话历史。"],
    ["<strong>判断：</strong>设计哲学很明确：不约束模型，提供抽象。这在 2.0 时代比堆 prompt 模板更有前途。",
     "<strong>判断：</strong>ModelRouter 加多厂模型接入，说明它押注的是「模型会持续换代」，框架要能跟着换。",
     "<strong>判断：</strong>3.7 万★ 的框架只有 +70 的日增，热度不在爆发而在沉淀，这类项目的价值要按年看。"],
    ["agent-framework", "multi-agent", "realtime", "routing", "python"])

TOPIC = ("🔥 <strong>今日主题：技能包霸榜已成常态，真正的变量在底座。</strong>"
         "今天 14 条里 10 条前天刚上过榜，firecrawl 甚至反超 Claude-BugHunter 拿到第二（+969），superpowers 第 30 次、CLI-Anything 第 15 次——前排名单两周没换过，说明需求结构稳定，注意力已经被少数枢纽项目锁定。"
         "变化发生在下面几层：markitdown 洗文档、firecrawl 洗网页是输入端，treg 把上千个付费接口折成按次计费、agentscope 用 TeamPipeline 与 ModelRouter 做编排层，FreeVideo 把本地生成压到 8GB 显存。"
         "判断：技能包的红利期还剩几个月，下一批赢家会出现在「凭据与数据源」和「编排与路由」这两层，而不是再做一个更全的技能包。")

with open(DATA, encoding="utf-8") as fh:
    data = json.load(fh)

prior = {}
for day in data["days"]:
    for p in day["projects"]:
        k = (p.get("owner"), p.get("name"))
        prior[k] = max(prior.get(k, 0), p.get("count") or 0)

gap = (datetime.strptime(TODAY, "%Y-%m-%d")
       - datetime.strptime(data["lastUpdated"], "%Y-%m-%d")).days
if gap == 1:
    ypairs = {(p.get("owner"), p.get("name")) for p in data["days"][0]["projects"]}
    for p in P:
        p["badge"] = "连登" if (p["owner"], p["name"]) in ypairs else "新面孔"
    new = sorted([p for p in P if p["badge"] == "新面孔"],
                 key=lambda p: -int(p["starsToday"].replace(",", "")))[:6]
    streak = sorted([p for p in P if p["badge"] == "连登"],
                    key=lambda p: -int(p["starsToday"].replace(",", "")))[:6]
    P = new + streak
else:
    for p in P:
        p["badge"] = "新面孔"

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
assert len(data["days"]) == 107, len(data["days"])

with open(DATA, "w", encoding="utf-8") as fh:
    json.dump(data, fh, ensure_ascii=False, indent=2)

print("gap=%d 写入完成：%s，%d 个项目，总天数 %d" % (gap, TODAY, len(P), len(data["days"])))
for p in P:
    print("  %2d. %-40s %-6s +%-6s %9s★ count=%d" % (
        p["rank"], p["fullName"], p["badge"], p["starsToday"], p["stars"], p["count"]))
