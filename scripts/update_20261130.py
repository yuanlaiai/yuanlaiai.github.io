#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-11-30 榜单更新（gap=3 平铺日：全部新面孔，14 条）"""
import json
from datetime import datetime

DATA = "/Users/xuefei/ai_project/yuanlaiai/yuanlaiai.github.io/data.json"
TODAY = "2026-11-30"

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
add("elementalsouls", "Claude-BugHunter", "Python", "29,542", "3,001", "1,514",
    "🔥 当天最高 +1,514★ —— 2.95 万★，第 8 次上榜。85 个技能、16 个斜杠命令、681 份披露报告拆成四层：先想、打 Web、打边界、交付。",
    ["<strong>挖洞知识不成体系：</strong>方法、payload、绕过表散在博客和笔记里，实战凑不齐一条完整链路。",
     "<strong>边界资产最难打：</strong>M365/Entra、Okta、vCenter、SSL-VPN 这些企业外围，公开资料只到 CVE 编号。",
     "<strong>写到报告就散架：</strong>严重性评级、OOS 反驳、PII 脱敏，每份报告重新发明一遍流程。"],
    ["把 skills 目录放进 Claude Code 技能路径，重启后按话题自动触发。",
     "打 Web 应用时用 58 个 hunt-* 技能里的检测模式与链式模板，不要手搓字典。",
     "收尾走 triage-validation 的七问门禁与 VRT 评级，证据脱敏一步到位。"],
    ["<strong>判断：</strong>四层结构比技能数量值钱，它把一次红队作业从想法到交付框成流程。",
     "<strong>判断：</strong>从 681 份报告里提炼出 58 个类别的检测模式，是把公开情报变成可执行动作的少数成功案例。",
     "<strong>判断：</strong>README 反复强调 stay in scope。工具越强，越需要把授权边界写进流程。"],
    ["security", "red-team", "claude-skills", "bug-bounty", "pentest"])

add("obra", "superpowers", "Shell", "330,413", "29,435", "910",
    "🔥 第 28 次上榜 —— +910★，33 万★。给编码 agent 装一套开发方法论：先问清要什么，再拆成能读完的小块，然后才写代码。",
    ["<strong>一看到需求就开写：</strong>方向错了才发现，返工比从零做还贵。",
     "<strong>规格没人读完：</strong>几十页文档躺在仓库里，执行时无人对照。",
     "<strong>换客户端就重教：</strong>Claude Code、Codex、Cursor 各一套工作流，团队里三种习惯并存。"],
    ["按 README 安装段挑客户端，十几家（含 Hermes Agent）都有对应命令。",
     "启动后它会追问真实目标，把 spec 分块推给你确认。",
     "走偏时按 When Something Goes Wrong 一节的回退流程重来，别在错的路上继续堆 prompt。"],
    ["<strong>判断：</strong>28 次上榜靠装机量不靠新鲜度，跨客户端安装表本身就是分发策略。",
     "<strong>判断：</strong>它卖的是纪律：把先想清楚再动手固化进流程，比升级模型便宜。",
     "<strong>判断：</strong>方法论项目长期霸榜，说明工具层饱和，稀缺的是知道何时让 agent 停下来问。"],
    ["agent", "methodology", "claude-code", "workflow", "skills"])

add("firecrawl", "firecrawl", "TypeScript", "213,444", "11,344", "796",
    "🔥 抓网页给 agent 吃 —— +796★，21.3 万★，第 6 次上榜。搜索、抓取、接 550+ 数据源走同一个 API，吐出来直接是干净 Markdown。",
    ["<strong>爬虫写完就失效：</strong>反爬一改解析全崩，维护像打地鼠。",
     "<strong>噪声吃掉上下文：</strong>抓下来一半是导航和广告，token 花在没用的地方。",
     "<strong>十套解析并行：</strong>搜索、网页、结构化站点各接各的，最后没人敢动。"],
    ["用官方 SDK 或 /scrape、/crawl 端点，一次调用拿到 markdown。",
     "不想托管就自部署开源版，跑在自己的机器上。",
     "配 /search 或数据源接口做检索增强，别把抓取和检索拆成两条线。"],
    ["<strong>判断：</strong>21 万★ 的爬虫项目，护城河在清洗加结构化，以及 550 个数据源的接入量。",
     "<strong>判断：</strong>开源版能自部署，托管服务才是收入来源。用之前先想清楚数据允不允许出门。",
     "<strong>判断：</strong>agent 的瓶颈正从模型不够聪明转向上下文太脏，这类基建继续吃红利。"],
    ["scraping", "rag", "api", "markdown", "data"])

add("mvanhorn", "last30days-skill", "Python", "77,934", "6,998", "768",
    "🔥 用投票和真金白银排序的搜索 —— +768★，7.8 万★，第 8 次上榜。Reddit、HN、Polymarket、GitHub 开箱即用，专利和招聘页也能查。",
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

add("zhouxiaoka", "autoclip", "Python", "19,203", "2,740", "737",
    "🔥 开源版 OpusClip —— +737★，1.92 万★，第 7 次上榜。6 种直播回放源，OBS 下播后自动排队出片，还带 MCP server。",
    ["<strong>直播录完还得熬夜剪：</strong>两小时回放挑高光、裁切、配字幕，一晚上就没了。",
     "<strong>云端工具按月收费：</strong>素材上传排到明天，订阅费和隐私一起交代出去。",
     "<strong>一套素材要发五六个平台：</strong>比例、封面、标题每样重做一遍。"],
    ["从 releases 下桌面版，拖入链接、本地文件或 OBS/Twitch/YouTube/Kick/Discord 回放。",
     "接 OBS WebSocket（4455），下播用 <pre><code>-c copy</code></pre> 无损切片自动排队。",
     "接 MCP server 让 agent 触发剪辑，或 Ollama/LM Studio + Whisper 全离线跑。"],
    ["<strong>判断：</strong>直播是这类工具的现金牛：一场直播产生几十条候选片段，人工根本筛不过来。",
     "<strong>判断：</strong>MCP server 比多支持一个平台更关键，它把剪辑变成 agent 可调用的动作。",
     "<strong>判断：</strong>本地优先加 13 种语言界面，目标用户从一开始就是海外创作者。"],
    ["video", "clipping", "local-first", "mcp", "creator"])

add("HKUDS", "CLI-Anything", "Python", "68,583", "6,391", "724",
    "🔥 给所有软件套一层 CLI 让 agent 能用 —— +724★，6.9 万★，第 13 次上榜。18 个真实应用 demo、2,461 个测试通过，cli-hub install 一键装。",
    ["<strong>GUI 软件没有 API：</strong>agent 只能截图点鼠标，慢且脆，改个版就失效。",
     "<strong>适配层写一次用一次：</strong>每个软件单独包装，写完没人复用。",
     "<strong>输出格式不统一：</strong>agent 解析靠猜，换个软件就得改 prompt。"],
    ["<pre><code>pip install cli-anything-hub</code></pre>",
     "<pre><code>cli-hub install &lt;name&gt;</code></pre> 浏览并安装社区建好的 CLI。",
     "自建 harness 后提 PR，hub 立即更新。"],
    ["<strong>判断：</strong>13 次上榜说明「给软件装手脚」是长期需求，不是一时热度。",
     "<strong>判断：</strong>2,461 个测试与 18 个 demo 让产出可验证（CAD、3D 场景、字幕），比 prompt 包装项目高一个层级。",
     "<strong>判断：</strong>中心化 hub 加社区 PR 抢的是 agent 与软件之间的标准接口，比单个工具值钱。"],
    ["cli", "agent", "harness", "automation", "agent-native"])

add("jingyaogong", "minimind", "Python", "73,473", "9,703", "683",
    "🔥 3 块钱 2 小时训出 64M 小模型 —— +683★，7.3 万★，第 7 次上榜。预训练到 RLHF、Agentic RL、蒸馏整条链路全开源，单卡可复现。",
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

add("github", "spec-kit", "Python", "153,068", "13,750", "284",
    "🔥 GitHub 官方出手定流程 —— +284★，15.3 万★，第 4 次上榜。三个入口：按规格开发、修 bug、评估想法是否值得做，流程和模板都可替换。",
    ["<strong>每个团队的 agent 流程各写一遍：</strong>没模板、没出口标准，做完不知道算不算完成。",
     "<strong>「想清楚再做」无法落地：</strong>文档写了一堆，没人核对实现是否偏离规格。",
     "<strong>换 agent 就换流程：</strong>同一个项目里 Claude Code、Copilot、Codex 各一套玩法。"],
    ["<pre><code>uvx --from git+https://github.com/github/spec-kit.git specify init my-project</code></pre>",
     "用 /specify 起规格，/plan 拆实施计划，/tasks 出任务，实现后 /analyze 核对偏离。",
     "内置 integrations 适配多家编码 agent；不合用时用 extension 机制拼自己的流程。"],
    ["<strong>判断：</strong>GitHub 亲自下场发流程工具，等于承认「agent 怎么写代码」值得平台级标准。",
     "<strong>判断：</strong>三个入口（开发、修复、评估）把流程从一次性 prompt 变成可复用的组织资产，这才是它 15 万★ 的原因。",
     "<strong>判断：</strong>与 superpowers 是同一赛道不同身位：一个社区方法论，一个平台官方规范，最终会合并成事实标准。"],
    ["spec-driven", "github", "workflow", "agent", "template"])

add("p-e-w", "heretic", "Python", "44,017", "6,470", "265",
    "🔥 不改权重也能改性格 —— +265★，4.4 万★，第 8 次上榜。用对比 prompt 加打分器做白盒「消磁」，一下午在自己的显卡上跑完。",
    ["<strong>微调门槛太高：</strong>去掉拒答行为要算力和标注数据，普通人做不了。",
     "<strong>abliteration 靠口口相传：</strong>参数散在论文和脚本里，调错一个就废掉模型。",
     "<strong>效果无法度量：</strong>跑完只有体感，不知道拒答率降了多少、能力掉了多少。"],
    ["<pre><code>pip install -U heretic-llm</code></pre>",
     "<pre><code>heretic Qwen/Qwen3-4B-Instruct-2507</code></pre> 默认动作就是去拒答。",
     "换目标行为用 config.nosyco.toml、config.noslop.toml，或设 <pre><code>HERETIC_CONFIG_FILE</code></pre>。"],
    ["<strong>判断：</strong>默认动作是去拒答，no-slop、no-humor 只是配置项。工具中立，用法决定它在谁手里。",
     "<strong>判断：</strong>README 引第三方 MMLU/GSM8K 对比，说比同类更「外科手术」。可复现评测比自吹 demo 更能撑住 4 万★。",
     "<strong>判断：</strong>训练无关加 4bit 量化，把模型改造成本压到一张游戏显卡，开源权重的可修改性成了命令行。"],
    ["llm", "abliteration", "model-editing", "quantization", "safety"])

add("microsoft", "markitdown", "Python", "199,088", "15,128", "132",
    "🔥 微软的文档清洗工 —— +132★，19.9 万★，第 6 次上榜。PDF、Word、PPT、Excel、音频、YouTube 统统转 Markdown，喂模型前先留住结构。",
    ["<strong>版面信息全丢：</strong>PDF 和 PPT 直接进模型，表格错行、标题当正文。",
     "<strong>八种库各自为政：</strong>Excel、Epub、ZIP、音频各要一套解析，维护成本比调用模型还高。",
     "<strong>上传即出门：</strong>交给云端转换服务，等于把内部文档送出去。"],
    ["<pre><code>pip install 'markitdown[all]'</code></pre> 一次装齐 PDF/Office/音频支持。",
     "代码两行：<pre><code>from markitdown import MarkItDown\nMarkItDown().convert('a.pdf').text_content</code></pre>",
     "命令行批量：<pre><code>markitdown report.docx &gt; report.md</code></pre>，再喂给分块与向量化流程。"],
    ["<strong>判断：</strong>RAG 的效果上限在清洗这一步就定了，README 明说输出「给文本分析工具用，不是给人看」。",
     "<strong>判断：</strong>19.9 万★ 意味着文档转 Markdown 已是事实标准管道，微软赢在不靠模型赢的那部分。",
     "<strong>判断：</strong>README 开头那段安全警告（按进程权限读写，非信任输入要收窄 convert_* 调用）值得抄进团队评审清单。"],
    ["markdown", "document", "rag", "python", "microsoft"])

add("google-research", "paper-orchestra", "Python", "6,957", "865", "107",
    "🔥 Google 把写论文拆成流水线 —— +107★，6,957★，第 4 次上榜。大纲、文献、成稿、润色、画图五个 agent 接力，输出能套会议模板的 LaTeX。",
    ["<strong>中间那段最耗人：</strong>从想法加实验日志到投稿稿，文献综述翻几十篇，图表重画，模板一改全乱。",
     "<strong>多 agent 各写一段容易互相矛盾：</strong>引言承诺的结论，到方法节就消失了。",
     "<strong>格式返工：</strong>CVPR、ACL 模板要求不同，每次投稿等于重排一遍。"],
    ["<pre><code>conda create -n paper_orchestra python=3.11 &amp;&amp; pip install -r requirements.txt</code></pre>",
     "在 <pre><code>.env</code></pre> 填 SEMANTIC_SCHOLAR_API_KEY 与 OPENAI_API_KEY 或 Vertex 配置。",
     "<pre><code>python paper_writing_cli.py --raw_materials_dir ./raw --latex_template_dir templates/cvpr2025 --use_plotting true</code></pre>"],
    ["<strong>判断：</strong>卖点不是 AI 写论文，是把多 agent 写作收敛成有模板、有检查点的流水线，模板目录本身就是约束。",
     "<strong>判断：</strong>要 Semantic Scholar key 加 GPT/Gemini 调用，说明核心是检索与编排，壁垒在 prompt 与评估集。",
     "<strong>判断：</strong>学界争议不会因为工具好用就消失，但文献综述这段最机械的活已经自动化，投稿门槛前移。"],
    ["multi-agent", "research", "latex", "google", "automation"])

add("FlashML-org", "FreeVideo", "Python", "5,510", "772", "94",
    "🔥 8GB 显存本地生成视频 —— +94★，5,510★，第 3 次上榜。MiniMax H3 跑在 RTX 30 系列上，v0.5 加图像生成，16MP 也能出。",
    ["<strong>生成视频要么云端要么买卡：</strong>按次付费、素材出门，或者直接上 24GB 的卡。",
     "<strong>本地部署门槛高：</strong>量化、加速、显存碎片，装一晚上还在报 OOM。",
     "<strong>质量不可控：</strong>四个档位到底差多少，只能自己一条条试。"],
    ["从 releases 下 Windows/macOS(Apple silicon 预览)/Linux 版，双击运行。",
     "硬件要求写得很直白：RTX 30 系列以上、8GB 显存、16GB 内存，GTX 10/16 与 RTX 20 系列不支持。",
     "社区 gallery 有四个画质档位的并排对比，先看效果再决定跑哪档。"],
    ["<strong>判断：</strong>它把「本地生成视频」的门槛写成了硬件清单，这是最诚实的取舍：不承诺人人能跑。",
     "<strong>判断：</strong>基于 MiniMax H3 加自研 VDN 加速，说明开源生成模型的竞争已下沉到推理优化层。",
     "<strong>判断：</strong>Apple silicon 只有预览、N 卡限定 30 系以上，短期它仍是英伟达的专属红利。"],
    ["video-generation", "local-first", "minimax", "vram", "open-weights"])

add("Imbad0202", "academic-research-skills", "Python", "59,113", "4,498", "84",
    "🔥 把论文流程写成 Claude 技能 —— +84★，5.9 万★，第 5 次上榜。研究、写作、评审、修改、定稿五阶段各有 skill，带 Zenodo DOI 与七种语言文档。",
    ["<strong>一段段生成，前后不连贯：</strong>用 AI 写论文常见的结果是每节都通顺，合起来不像一篇。",
     "<strong>流程每次重启：</strong>不同期刊格式、审稿意见回应，全靠人脑记着走。",
     "<strong>经验不可复用：</strong>好用的 prompt 躺在聊天记录里，换个人就得重教。"],
    ["<pre><code>/plugin marketplace add Imbad0202/academic-research-skills</code></pre>",
     "<pre><code>/plugin install academic-research-skills</code></pre> 装完即用。",
     "<pre><code>/ars-plan</code></pre> 用苏格拉底式提问把论文结构走一遍，再逐节推进。"],
    ["<strong>判断：</strong>CC BY-NC 4.0 加 Zenodo DOI，作者是按学术软件的标准做项目，许可与引用都替使用者想好了。",
     "<strong>判断：</strong>把研究流程切成分阶段 skill，比一个万能 prompt 稳，技能包能连续上榜就是因为分发单元变了。",
     "<strong>判断：</strong>非商用许可意味着它很难进企业流水线，但对研究生和个人研究者是最快的起点。"],
    ["claude-skills", "research", "academic", "writing", "plugin"])

add("wshobson", "agents", "Python", "43,083", "4,572", "49",
    "🔥 写一次，七个客户端都能用 —— +49★，4.3 万★，首登。93 个插件、199 个 agent、185 个技能、103 个命令，靠适配器生成各家格式。",
    ["<strong>为每家客户端重写一遍：</strong>Claude Code 的技能、Codex 的 TOML、Cursor 的规则，格式全不同。",
     "<strong>权限映射没人管：</strong>同一份 agent 在不同工具里能碰的东西不一样，出错才发现。",
     "<strong>手写产物会漂移：</strong>十几家格式靠人维护，改一处忘一处。"],
    ["<pre><code>git clone https://github.com/wshobson/agents</code></pre> 按 README 的多客户端表选安装路径。",
     "Claude Code 与 Cursor 走各自的插件市场，Codex 用生成好的原生产物。",
     "改组件只写 Markdown 原文，再由 <pre><code>tools/adapters/</code></pre> 生成各家格式，CI 负责校验。"],
    ["<strong>判断：</strong>它真正解决的问题不是内容，是「一份源、N 份产物」的编译问题，这已经接近 SDK 工程。",
     "<strong>判断：</strong>199 个 agent 加 185 个技能是量，适配器加 CI 校验才是壁垒，别人抄内容容易，抄流水线难。",
     "<strong>判断：</strong>README 顶部就写明 Verified 是维护者的付费产品。开源加付费增值，这套模式会越来越多。"],
    ["plugins", "multi-harness", "claude-code", "agents", "adapters"])

TOPIC = ("🔥 <strong>今日主题：技能包之争开始制度化，谁定流程谁收编生态。</strong>"
         "GitHub 亲自发 spec-kit，把「按规格开发、修 bug、评估想法」写成三个官方流程；wshobson/agents 用 199 个 agent 与 185 个技能，靠适配器一份源编译到七个客户端——两者都在回答同一个问题：agent 该怎么被组织，谁来定标准。"
         "另一边 superpowers 第 28 次、CLI-Anything 第 13 次、Claude-BugHunter 第 8 次上榜，社区方法论仍在积累装机量；FreeVideo 把本地视频生成压到 8GB 显存，则是另一条更硬的战线。"
         "判断：模型能力正在变成水电，真正拉开差距的是流程定义权、客户端覆盖面和显存门槛这三件事。")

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
assert len(data["days"]) == 105, len(data["days"])

with open(DATA, "w", encoding="utf-8") as fh:
    json.dump(data, fh, ensure_ascii=False, indent=2)

print("gap=%d 写入完成：%s，%d 个项目，总天数 %d" % (gap, TODAY, len(P), len(data["days"])))
for p in P:
    print("  %2d. %-40s %-6s +%-6s %9s★ count=%d" % (
        p["rank"], p["fullName"], p["badge"], p["starsToday"], p["stars"], p["count"]))
