#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-02 榜单更新（gap=2 平铺日：全部新面孔，14 条）"""
import json
from datetime import datetime

DATA = "/Users/xuefei/ai_project/yuanlaiai/yuanlaiai.github.io/data.json"
TODAY = "2026-12-02"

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
add("elementalsouls", "Claude-BugHunter", "Python", "32,562", "3,270", "1,593",
    "🔥 当天最高 +1,593★ —— 3.26 万★，第 9 次上榜。85 个技能、16 个斜杠命令、681 份披露报告拆成四层：先想、打 Web、打边界、交付。",
    ["<strong>挖洞知识不成体系：</strong>方法、payload、绕过表散在博客和笔记里，实战凑不齐一条链路。",
     "<strong>边界资产最难打：</strong>M365/Entra、Okta、vCenter、SSL-VPN 这些企业外围，公开资料只到 CVE 编号。",
     "<strong>写到报告就散架：</strong>严重性评级、OOS 反驳、PII 脱敏，每份报告重新发明一遍流程。"],
    ["把 skills 目录放进 Claude Code 技能路径，重启后按话题自动触发。",
     "打 Web 应用时用 58 个 hunt-* 技能里的检测模式与链式模板，别手搓字典。",
     "收尾走 triage-validation 的七问门禁与 VRT 评级，证据脱敏一步到位。"],
    ["<strong>判断：</strong>九天里第 9 次上榜，从 8 月 1.6 万★ 涨到 3.26 万★，翻倍的星标来自同一批安全从业者的复访。",
     "<strong>判断：</strong>四层结构比技能数量值钱，它把一次红队作业从想法到交付框成流程。",
     "<strong>判断：</strong>README 反复强调 stay in scope。工具越强，越需要把授权边界写进流程。"],
    ["security", "red-team", "claude-skills", "bug-bounty", "pentest"])

add("obra", "superpowers", "Shell", "331,062", "29,628", "975",
    "🔥 第 29 次上榜 —— +975★，33.1 万★。给编码 agent 装一套开发方法论：先问清要什么，再拆成能读完的小块，然后才写代码。",
    ["<strong>一看到需求就开写：</strong>方向错了才发现，返工比从零做还贵。",
     "<strong>规格没人读完：</strong>几十页文档躺在仓库里，执行时无人对照。",
     "<strong>换客户端就重教：</strong>Claude Code、Codex、Cursor 各一套工作流，团队里三种习惯并存。"],
    ["按 README 安装段挑客户端，十几家（含 Hermes Agent）都有对应命令。",
     "启动后它会追问真实目标，把 spec 分块推给你确认。",
     "走偏时按 When Something Goes Wrong 一节的回退流程重来。"],
    ["<strong>判断：</strong>29 次上榜靠装机量不靠新鲜度，跨客户端安装表本身就是分发策略。",
     "<strong>判断：</strong>它卖的是纪律：把先想清楚再动手固化进流程，比升级模型便宜。",
     "<strong>判断：</strong>方法论项目长期霸榜，说明工具层饱和，稀缺的是知道何时让 agent 停下来问。"],
    ["agent", "methodology", "claude-code", "workflow", "skills"])

add("firecrawl", "firecrawl", "TypeScript", "214,966", "11,459", "842",
    "🔥 抓网页给 agent 吃 —— +842★，21.5 万★，第 7 次上榜。搜索、抓取、接 550+ 数据源走同一个 API，吐出来直接是干净 Markdown。",
    ["<strong>爬虫写完就失效：</strong>反爬一改解析全崩，维护像打地鼠。",
     "<strong>噪声吃掉上下文：</strong>抓下来一半是导航和广告，token 花在没用的地方。",
     "<strong>十套解析并行：</strong>搜索、网页、结构化站点各接各的，最后没人敢动。"],
    ["用官方 SDK 或 /scrape、/crawl 端点，一次调用拿到 markdown。",
     "不想托管就自部署开源版，跑在自己的机器上。",
     "配 /search 或数据源接口做检索增强，别把抓取和检索拆成两条线。"],
    ["<strong>判断：</strong>21.5 万★ 的爬虫项目，护城河在清洗加结构化，以及 550 个数据源的接入量。",
     "<strong>判断：</strong>开源版能自部署，托管服务才是收入来源。用之前先想清楚数据允不允许出门。",
     "<strong>判断：</strong>agent 的瓶颈正从模型不够聪明转向上下文太脏，这类基建继续吃红利。"],
    ["scraping", "rag", "api", "markdown", "data"])

add("cathrynlavery", "diagram-design", "HTML", "77,570", "5,410", "807",
    "🔥 让 agent 画好看的图 —— +807★，7.76 万★，第 11 次上榜。52 种图型，输出一个自包含的 HTML+SVG 文件，还能抓你网站的配色和字体。",
    ["<strong>Mermaid 生成的图一眼假：</strong>阴影、圆角、字体全一样，放进方案书掉档次。",
     "<strong>品牌一致性靠人盯：</strong>每张图手动改配色，改完十张已经不是一个风格。",
     "<strong>改图要回工具里：</strong>代理生成的图想微调，得重新描述一遍。"],
    ["<pre><code>npx skills add cathrynlavery/diagram-design</code></pre> 装进任意支持 Agent Skills 的客户端。",
     "直接用中文描述：给我一张前后端加 Redis 的架构图，或者 Q2 项目的影响/成本四象限。",
     "一句 onboard 到你站点，它会把配色和字体拉下来；也能从 drawio/mermaid/excalidraw/plantuml 导入。"],
    ["<strong>判断：</strong>「No shadows. No Mermaid slop.」这句挑衅写进了产品定位：图的审美是可交付物的一部分。",
     "<strong>判断：</strong>单文件 HTML+SVG 是聪明选择，双击就能看，发微信、贴 Notion、进 PPT 都不用导出。",
     "<strong>判断：</strong>它和 Claude-BugHunter 同属技能包，但一个卖效率、一个卖审美，说明技能市场已开始细分。"],
    ["diagram", "agent-skills", "svg", "branding", "design"])

add("zhouxiaoka", "autoclip", "Python", "20,706", "2,913", "793",
    "🔥 开源版 OpusClip —— +793★，2.07 万★，第 8 次上榜。6 种直播回放源，OBS 下播后自动排队出片，还带 MCP server。",
    ["<strong>直播录完还得熬夜剪：</strong>两小时回放挑高光、裁切、配字幕，一晚上就没了。",
     "<strong>云端工具按月收费：</strong>素材上传排到明天，订阅费和隐私一起交代出去。",
     "<strong>一套素材要发五六个平台：</strong>比例、封面、标题每样重做一遍。"],
    ["从 releases 下桌面版，拖入链接、本地文件或 OBS/Twitch/YouTube/Kick/Discord 回放。",
     "接 OBS WebSocket（4455），下播用 <pre><code>-c copy</code></pre> 无损切片自动排队。",
     "接 MCP server 让 agent 触发剪辑，或 Ollama/LM Studio + Whisper 全离线跑。"],
    ["<strong>判断：</strong>直播是这类工具的现金牛：一场直播产生几十条候选片段，人工筛不过来。",
     "<strong>判断：</strong>MCP server 比多支持一个平台更关键，它把剪辑变成 agent 可调用的动作。",
     "<strong>判断：</strong>本地优先加 13 种语言界面，目标用户从一开始就是海外创作者。"],
    ["video", "clipping", "local-first", "mcp", "creator"])

add("mvanhorn", "last30days-skill", "Python", "79,314", "7,187", "691",
    "🔥 用投票和真金白银排序的搜索 —— +691★，7.93 万★，第 9 次上榜。Reddit、HN、Polymarket、GitHub 开箱即用，专利和招聘页也能查。",
    ["<strong>搜索引擎被 SEO 洗了：</strong>搜一个话题，前十条是内容农场。",
     "<strong>多平台要开一堆标签页：</strong>Reddit、HN、X 各一个界面，最后自己汇总。",
     "<strong>时效性无法控制：</strong>只要最近 30 天，得一条条看日期。"],
    ["Claude Code：<pre><code>/plugin marketplace add mvanhorn/last30days-skill</code></pre> 再 install。",
     "其它客户端：<pre><code>npx skills add mvanhorn/last30days-skill -g</code></pre> 全局安装。",
     "跑一次走完引导，解锁 X、YouTube、TikTok、arXiv、Techmeme，之后一句话出简报。"],
    ["<strong>判断：</strong>它把排序权交回给人：upvote、点赞、真金白银的赔率，比编辑推荐难刷得多。",
     "<strong>判断：</strong>把 Polymarket 赔率当信号源很少见，判断事件真伪比新闻标题可靠。",
     "<strong>判断：</strong>零配置即可跑是扩散关键，注册门槛每加一步就流失一半用户。"],
    ["research", "agent-skills", "search", "social", "briefing"])

add("HKUDS", "CLI-Anything", "Python", "69,737", "6,544", "578",
    "🔥 给所有软件套一层 CLI 让 agent 能用 —— +578★，6.97 万★，第 14 次上榜。18 个真实应用 demo、2,461 个测试通过，cli-hub install 一键装。",
    ["<strong>GUI 软件没有 API：</strong>agent 只能截图点鼠标，慢且脆，改个版就失效。",
     "<strong>适配层写一次用一次：</strong>每个软件单独包装，写完没人复用。",
     "<strong>输出格式不统一：</strong>agent 解析靠猜，换个软件就得改 prompt。"],
    ["<pre><code>pip install cli-anything-hub</code></pre>",
     "<pre><code>cli-hub install &lt;name&gt;</code></pre> 浏览并安装社区建好的 CLI。",
     "自建 harness 后提 PR，hub 立即更新。"],
    ["<strong>判断：</strong>14 次上榜说明「给软件装手脚」是长期需求，不是一时热度。",
     "<strong>判断：</strong>2,461 个测试与 18 个 demo 让产出可验证（CAD、3D 场景、字幕），比 prompt 包装项目高一个层级。",
     "<strong>判断：</strong>中心化 hub 加社区 PR 抢的是 agent 与软件之间的标准接口，比单个工具值钱。"],
    ["cli", "agent", "harness", "automation", "agent-native"])

add("jingyaogong", "minimind", "Python", "74,644", "9,903", "557",
    "🔥 3 块钱 2 小时训出 64M 小模型 —— +557★，7.46 万★，第 8 次上榜。预训练到 RLHF、Agentic RL、蒸馏整条链路全开源，单卡可复现。",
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

add("p-e-w", "heretic", "Python", "44,964", "7,910", "520",
    "🔥 不改权重也能改性格 —— +520★，4.5 万★，第 9 次上榜。用对比 prompt 加打分器做白盒「消磁」，一下午在自己的显卡上跑完。",
    ["<strong>微调门槛太高：</strong>去掉拒答行为要算力和标注数据，普通人做不了。",
     "<strong>abliteration 靠口口相传：</strong>参数散在论文和脚本里，调错一个就废掉模型。",
     "<strong>效果无法度量：</strong>跑完只有体感，不知道拒答率降了多少、能力掉了多少。"],
    ["<pre><code>pip install -U heretic-llm</code></pre>",
     "<pre><code>heretic Qwen/Qwen3-4B-Instruct-2507</code></pre> 默认动作就是去拒答。",
     "换目标行为用 config.nosyco.toml、config.noslop.toml，或设 <pre><code>HERETIC_CONFIG_FILE</code></pre>。"],
    ["<strong>判断：</strong>默认动作是去拒答，no-slop、no-humor 只是配置项。工具中立，用法决定它在谁手里。",
     "<strong>判断：</strong>README 引第三方 MMLU/GSM8K 对比，说比同类更「外科手术」。可复现评测比自吹 demo 更能撑住 4.5 万★。",
     "<strong>判断：</strong>训练无关加 4bit 量化，把模型改造成本压到一张游戏显卡，开源权重的可修改性成了命令行。"],
    ["llm", "abliteration", "model-editing", "quantization", "safety"])

add("google-labs-code", "stitch-skills", "TypeScript", "15,498", "1,855", "399",
    "🔥 Google Stitch 的官方技能包 —— +399★，1.55 万★，第 6 次上榜。设计、构建、工具三组插件，跟着 Agent Skills 开放标准走，Codex 和 Claude Code 都能装。",
    ["<strong>设计稿到代码断层：</strong>UI 图转成组件，样式、间距、状态全靠人补。",
     "<strong>每个客户端一套玩法：</strong>Codex 用 marketplace，Claude Code 用 npx，Cursor 又是另一套。",
     "<strong>设计系统对不齐：</strong>生成的组件和现有 token 打架。"],
    ["Codex：<pre><code>codex plugin marketplace add google-labs-code/stitch-skills --ref main</code></pre>",
     "Claude Code 与 Cursor：<pre><code>npx plugins add google-labs-code/stitch-skills</code></pre>",
     "按需只装 stitch-design、stitch-build、stitch-utilities 中的一组。"],
    ["<strong>判断：</strong>Google 用开放标准发技能，等于承认客户端之争已经打完，先抢内容供给。",
     "<strong>判断：</strong>三组插件就是三段流水线：设计、构建、工具。拆得越细，越容易被别家复用。",
     "<strong>判断：</strong>与 Stitch 绑定意味着它是入口而非独立工具，长期价值随 Stitch 采用率浮动。"],
    ["google", "agent-skills", "ui-design", "codegen", "plugin"])

add("Tracer-Cloud", "opensre", "Python", "17,485", "2,388", "303",
    "🔥 让 agent 修 CI —— +303★，1.75 万★，第 4 次上榜。CI 只告诉你挂了，它读失败日志、追到根因、把修复推给你审。自托管、用自己的模型。",
    ["<strong>CI 只说挂了不说原因：</strong>翻几百行日志找那一行报错。",
     "<strong>修复靠人肉：</strong>同一个 flaky 测试，三个月里修了五遍。",
     "<strong>日志不敢外传：</strong>托管型诊断服务要读你的构建日志和仓库结构。"],
    ["macOS/Linux：<pre><code>curl -fsSL https://install.opensre.com | bash -s -- -gh</code></pre>",
     "在代码仓库里运行 <pre><code>opensre</code></pre>，指向失败的 workflow run。",
     "它给出根因和补丁，你审完再合，模型与凭据留在自己这边。"],
    ["<strong>判断：</strong>CI 可靠性是被低估的 agent 落点：输入结构清晰（日志加 diff）、输出可验证（测试是否转绿）。",
     "<strong>判断：</strong>自托管加自带模型，卖的是合规不是能力，这在企业采购里往往才是决定因素。",
     "<strong>判断：</strong>README 明写 public alpha，现在上车的人是在替他们做集成测试。"],
    ["ci-cd", "agent", "devops", "self-hosted", "reliability"])

add("cursor", "plugins", "TypeScript", "20,974", "2,493", "232",
    "🔥 Cursor 把 IDE 做成应用商店 —— +232★，2.1 万★，第 7 次上榜。Google 全家桶、Salesforce、GitHub、Playwright、X 都是带 manifest 的插件。",
    ["<strong>集成靠自己搓：</strong>接内部工具时每个团队各写一套胶水，不管版本，彼此不兼容。",
     "<strong>权限边界说不清：</strong>SaaS 授权散在各处脚本里，审计时讲不明白 agent 能碰什么。",
     "<strong>复用只能复制粘贴：</strong>没有可安装、可升级的分发单元。"],
    ["<pre><code>git clone https://github.com/cursor/plugins</code></pre> 每个目录自带 <pre><code>.cursor-plugin/plugin.json</code></pre>。",
     "从插件市场直接安装 third_party 下的 github、playwright、salesforce、google-sheets。",
     "照 create-plugin 脚手架写自己的集成，用 agent-compatibility 校验跨客户端兼容性。"],
    ["<strong>判断：</strong>比的不是模型，是哪家 SaaS 先被写成插件。这是 IDE 抢分发入口的老剧本。",
     "<strong>判断：</strong>manifest 比裸 MCP server 多出版本、作者、市场三件套，集成层竞争正从协议转向应用商店。",
     "<strong>判断：</strong>thermos 这类审查插件已经插手 code review，插件规范迟早要补安全边界。"],
    ["cursor", "plugins", "ai-ide", "mcp", "integrations"])

add("github", "spec-kit", "Python", "153,438", "13,777", "210",
    "🔥 GitHub 官方出手定流程 —— +210★，15.3 万★，第 5 次上榜。三个入口：按规格开发、修 bug、评估想法是否值得做，流程与模板都可替换。",
    ["<strong>每个团队的 agent 流程各写一遍：</strong>没模板、没出口标准，做完不知道算不算完成。",
     "<strong>「想清楚再做」无法落地：</strong>文档写了一堆，没人核对实现是否偏离规格。",
     "<strong>换 agent 就换流程：</strong>同一项目里 Claude Code、Copilot、Codex 各一套玩法。"],
    ["<pre><code>uvx --from git+https://github.com/github/spec-kit.git specify init my-project</code></pre>",
     "用 /specify 起规格，/plan 拆实施计划，/tasks 出任务，实现后 /analyze 核对偏离。",
     "内置 integrations 适配多家编码 agent；不合用时用 extension 机制拼自己的流程。"],
    ["<strong>判断：</strong>GitHub 亲自下场发流程工具，等于承认「agent 怎么写代码」值得平台级标准。",
     "<strong>判断：</strong>三个入口把流程从一次性 prompt 变成可复用的组织资产，这才是它 15 万★ 的原因。",
     "<strong>判断：</strong>与 superpowers 是同一赛道不同身位：一个社区方法论，一个平台官方规范，最终会合并成事实标准。"],
    ["spec-driven", "github", "workflow", "agent", "template"])

add("microsoft", "markitdown", "Python", "199,419", "15,172", "184",
    "🔥 微软的文档清洗工 —— +184★，19.9 万★，第 7 次上榜。PDF、Word、PPT、Excel、音频、YouTube 统统转 Markdown，喂模型前先留住结构。",
    ["<strong>版面信息全丢：</strong>PDF 和 PPT 直接进模型，表格错行、标题当正文。",
     "<strong>八种库各自为政：</strong>Excel、Epub、ZIP、音频各要一套解析，维护成本比调用模型还高。",
     "<strong>上传即出门：</strong>交给云端转换服务，等于把内部文档送出去。"],
    ["<pre><code>pip install 'markitdown[all]'</code></pre> 一次装齐 PDF/Office/音频支持。",
     "代码两行：<pre><code>from markitdown import MarkItDown\nMarkItDown().convert('a.pdf').text_content</code></pre>",
     "命令行批量：<pre><code>markitdown report.docx &gt; report.md</code></pre>，再喂给分块与向量化流程。"],
    ["<strong>判断：</strong>RAG 的效果上限在清洗这一步就定了，README 明说输出「给文本分析工具用，不是给人看」。",
     "<strong>判断：</strong>19.9 万★ 意味着文档转 Markdown 已是事实标准管道，微软赢在不靠模型赢的那部分。",
     "<strong>判断：</strong>README 开头那段安全警告（按进程权限读写，非信任输入要收窄 convert_* 调用）值得抄进评审清单。"],
    ["markdown", "document", "rag", "python", "microsoft"])

TOPIC = ("🔥 <strong>今日主题：榜单卡住了，注意力被少数枢纽项目吸干。</strong>"
         "今天 14 条里 10 条两天前刚上过榜，前 6 名的日增还有 +578 到 +1,593，比很多项目首次上榜时还高——技能包（Claude-BugHunter、superpowers、diagram-design、stitch-skills、last30days、cursor/plugins）已经形成装机量自我强化，新项目挤进前排越来越难。"
         "真正在变的只有底座：firecrawl 洗网页、markitdown 洗文档、minimind 教人从头训模型，这些是热度之外仍值得动手的东西。"
         "判断：当一个赛道连续两周前八名不变，说明它在收敛而不是在爆发；下一轮的变量不会来自更多技能包，而来自有人把「agent 能动手做的事」再往外推一格。")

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
assert len(data["days"]) == 106, len(data["days"])

with open(DATA, "w", encoding="utf-8") as fh:
    json.dump(data, fh, ensure_ascii=False, indent=2)

print("gap=%d 写入完成：%s，%d 个项目，总天数 %d" % (gap, TODAY, len(P), len(data["days"])))
for p in P:
    print("  %2d. %-40s %-6s +%-6s %9s★ count=%d" % (
        p["rank"], p["fullName"], p["badge"], p["starsToday"], p["stars"], p["count"]))
