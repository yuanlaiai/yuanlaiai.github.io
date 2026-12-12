#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-12 榜单更新（gap=2 平铺日：全部新面孔，14 条）"""
import json
from datetime import datetime

DATA = "/Users/xuefei/ai_project/yuanlaiai/yuanlaiai.github.io/data.json"
TODAY = "2026-12-12"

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
add("langbot-app", "LangBot", "Python", "23,200", "2,237", "1,556",
    "🔥 当天最高 +1,556★ —— 2.32 万★，第 2 次上榜。让 AI 在对话里干活：微信、QQ、Discord 一次接完，工作流在画布上拼，一句话描述就自动搭好。",
    ["<strong>每个平台一套 SDK：</strong>微信、QQ、Discord、Slack 协议各异，维护成本翻倍。",
     "<strong>从 demo 到生产差很远：</strong>限流、会话保持、多租户，示例里都没有。",
     "<strong>改流程要改代码：</strong>业务同学想调一句回答逻辑，得排开发。"],
    ["用 Docker Compose 起服务，后台里配平台适配器。",
     "接 Dify、Coze、n8n、Langflow、Deerflow 等已有的编排后端。",
     "工作流可视化：一句话描述需求，助手在画布上搭好、测完、开关打开。"],
    ["<strong>判断：</strong>隔一天又涨到当天第一，说明「把 agent 塞进已有聊天软件」是刚需，不是尝鲜。",
     "<strong>判断：</strong>它的价值在中间层：模型换了、平台改了，胶水层不用重写。",
     "<strong>判断：</strong>工作流用自然语言生成再自动测试，这个形态正在变成 agent 产品的默认配置。"],
    ["chatbot", "im", "workflow", "rag", "self-hosted"])

add("XiaomingX", "ai-money-maker-handbook", "CSS", "12,243", "1,153", "1,312",
    "🔥 中文 AI 副业合集再涨 —— +1,312★，1.22 万★，第 2 次上榜。案例、工具、平台汇总成一本手册，开篇四条建议第一条就是别急着挖金子。",
    ["<strong>信息全是碎片：</strong>赚钱方法散在小红书、公众号、推文里，看完不知道从哪下手。",
     "<strong>教程多是卖课：</strong>真案例少，讲原理的多。",
     "<strong>方向选错：</strong>挖金子的人太多，卖铲子的太少。"],
    ["直接读 README，按四条建议挑方向。",
     "顺着链接摸到配套资源：跨境技术栈、独立开发者项目、提示词大全。",
     "想补充就提 issue，把自己的案例加进去。"],
    ["<strong>判断：</strong>两天里涨了 1,300★，说明 AI 变现的搜索需求在中文世界远大于技术需求。",
     "<strong>判断：</strong>它最诚实的地方是把「卖铲子而非挖金子」写在最前面，本质是风险提示。",
     "<strong>判断：</strong>手册类仓库靠持续投稿续命，停更就衰减，和工具类完全不同的生命周期。"],
    ["china", "side-income", "guide", "content", "cases"])

add("hindsightai", "hindsight", "Python", "70,928", "8,726", "1,279",
    "🔥 会学习的记忆层 —— +1,279★，7.09 万★，第 2 次上榜。不是回放聊天记录，而是让 agent 把任务里学到的东西存下来，官方称长期记忆任务做到 SOTA。",
    ["<strong>记忆只是检索：</strong>RAG 把历史找回来，同类问题还是要重新推理。",
     "<strong>知识图谱维护不起：</strong>实体关系要人工清洗，规模一大就烂。",
     "<strong>经验不沉淀：</strong>同一个团队踩过的坑，换个会话就忘。"],
    ["<pre><code>pip install hindsight-api</code></pre>，也有 npm 客户端。",
     "接进现有 agent 框架，把任务结果写进记忆层而不是上下文。",
     "本地跑或直接用 Hindsight Cloud，仓库 MIT 许可。"],
    ["<strong>判断：</strong>连着两天在榜，说明「学习而不只是记住」这个定位真的被需要。",
     "<strong>判断：</strong>它把评测公开成 benchmark 站加 arXiv 论文，敢被检验，这在记忆类项目里少见。",
     "<strong>判断：</strong>公司从 Vectorize 改名 Hindsight，产品线全押记忆层，赌的是长期竞争力在经验而非模型。"],
    ["agent-memory", "rag", "learning", "long-term", "python"])

add("DietrichGebert", "ponytail", "JavaScript", "209,565", "12,238", "643",
    "🔥 让 agent 像最懒的资深开发 —— +643★，20.9 万★，第 2 次上榜。一行动能解决的绝不写三行，但读代码从不偷懒；版本 5 自称代码少 53%、耗时少 41%。",
    ["<strong>agent 天生过度设计：</strong>一个判断能写成三层抽象，review 时间比写的时间长。",
     "<strong>改一处带出三处：</strong>顺手重构、顺手加配置，回归测试全红。",
     "<strong>省了代码丢了边界：</strong>简化到把校验、错误处理也一起砍掉。"],
    ["装进支持 Agent Skills 的客户端，或直接把它当规则文件塞给 agent。",
     "它在动手前先读相关代码、追真实调用链，再决定用哪一档最省的做法。",
     "每次回复结尾会列出「这次跳过了什么、有什么风险」。"],
    ["<strong>判断：</strong>20.9 万★ 说明「少写」比「多写」更难，也更是刚需。",
     "<strong>判断：</strong>它把「懒」限定在解法上而不在阅读上，这是这个技能能被长期用下去的关键。",
     "<strong>判断：</strong>信任边界、数据丢失、安全、无障碍这几项明确不砍，等于替用户写了一份底线清单。"],
    ["agent-skills", "minimalism", "code-review", "prompting", "engineering"])

add("usemoss", "moss", "Python", "4,584", "1,775", "547",
    "🔥 把检索缝进推理 —— +547★，4,584★，首登。检索与模型同机房部署，主打实时与长任务的低延迟；注意这是托管 API，仓库里是客户端与示例，不是可自部署的模型。",
    ["<strong>检索链路太慢：</strong>先搜再推理，两跳延迟叠起来，语音场景直接卡。",
     "<strong>长任务上下文爆：</strong>跑到几十轮，历史塞满窗口。",
     "<strong>自建成本高：</strong>向量库、重排、模型三套服务自己拼，延迟调不到位。"],
    ["注册后拿 project id 与 key，走 <pre><code>https://inference.moss.dev/v1/responses</code></pre>。",
     "Python 用 <pre><code>pip install moss</code></pre>，Node 用 npm 包装。",
     "支持直接用 OpenAI 客户端迁移，模型名形如 moss/fastlane-1，按额度计费。"],
    ["<strong>判断：</strong>「检索和模型同机房」是它的核心论点：延迟差在毫秒级，语音 agent 的成败就在这里。",
     "<strong>判断：</strong>许可证是 BSD-2 加 PolyForm Shield，客户端开源、服务闭源，别把它当成能自部署的开源推理栈。",
     "<strong>判断：</strong>这类「推理即服务」在抢 vLLM 与 RAG 中间那块，卖点不是能力而是尾延迟。"],
    ["inference", "retrieval", "low-latency", "hosted-api", "voice"])

add("BitterSecurity", "Decepticon", "Python", "11,079", "2,032", "470",
    "🔥 自主红队 agent —— +470★，1.11 万★，第 2 次上榜。给目标和范围，它自己规划攻击链、跑工具、留截图与诊断报告，过程可回放。",
    ["<strong>渗透测试靠人串流程：</strong>侦察、枚举、利用、写报告，每一步都占人。",
     "<strong>agent 只会跑单点工具：</strong>不会根据结果改计划，遇到墙就停。",
     "<strong>证据散落：</strong>复现路径和截图没有统一留档。"],
    ["装 Docker 与 Compose v2，用官方一行脚本安装。",
     "启动后在终端或 Web 工作区里给目标与范围。",
     "它输出作战计划、浏览器截图、诊断报告，过程可回放。"],
    ["<strong>判断：</strong>连续两天在榜，说明自主红队这个方向已经从猎奇进入实际试用。",
     "<strong>判断：</strong>把过程录成可回放的工作区，是为了让结果可审计，这比「能打通」更接近企业采购要求。",
     "<strong>判断：</strong>整体迁 Rust 并做桌面端，是研究项目产品化的典型路径。"],
    ["red-team", "autonomous-agent", "security", "docker", "pentest"])

add("mksglu", "context-mode", "JavaScript", "36,998", "2,499", "468",
    "🔥 把工具输出挡在上下文外 —— +468★，3.7 万★，第 5 次上榜。本地插件，长日志、长 diff 不再整段塞进对话。",
    ["<strong>一次 grep 就撑爆上下文：</strong>工具返回几千行，模型开始丢前面的指令。",
     "<strong>token 花在日志上：</strong>真正要看的只有几行。",
     "<strong>压缩有损：</strong>模型自己总结，关键错误码常被抹掉。"],
    ["装成 Claude Code 等客户端的插件或 npm 包。",
     "工具输出走后处理层，只把提炼结果给模型。",
     "本地运行，不上传内容。"],
    ["<strong>判断：</strong>第 5 次上榜，上下文管理已经是独立品类，不再是技巧。",
     "<strong>判断：</strong>它不改模型也不改工具，只改中间那段管道，所以能长期兼容。",
     "<strong>判断：</strong>客户端迟早会内置这个能力，它的窗口大概还有一两个版本。"],
    ["context", "tokens", "plugin", "coding-agent", "local"])

add("cloudflare", "security-audit-skill", "JavaScript", "85,418", "5,896", "462",
    "🔥 第 8 次上榜 —— +462★，8.5 万★。Cloudflare 开源的安全审计技能：先审整个代码库，再在 CI 里逐个改动对照，必要时六个阶段的多 agent 在沙箱里复现漏洞。",
    ["<strong>安全审计外包不起：</strong>一次全面的代码审计报价动辄几十万。",
     "<strong>CI 只跑扫描器：</strong>SAST 报一堆误报，没人筛。",
     "<strong>漏洞无法复现：</strong>报告给到开发，复现环境还得自己搭。"],
    ["在仓库里对 agent 说：security audit this codebase。",
     "查分支差异：security review of this branch against main。",
     "它会先报要开几个 agent、跑多久、花多少钱，开工前问你。"],
    ["<strong>判断：</strong>8 次上榜，说明「官方把内部工具开源成 skill」这条路线被验证了。",
     "<strong>判断：</strong>开工前报预算、发公开包前先问，这两条把 agent 的安全边界写进了流程。",
     "<strong>判断：</strong>它最初是 Cloudflare 漏洞挖掘 harness 的种子，single-repo 版本外溢出来，是大厂工具外流的样本。"],
    ["security", "audit", "agent-skills", "ci", "cloudflare"])

add("MiniMax-AI", "minimax-code", "TypeScript", "3,384", "502", "413",
    "🔥 MiniMax 把编码 harness 开源 —— +413★，3,384★，第 2 次上榜。终端 TUI、无头 CLI、TypeScript/Python SDK、ACP 服务器，加一个叫 Bunny 的多线协调器。",
    ["<strong>编码 agent 绑死模型：</strong>用哪家 harness 就得用哪家模型。",
     "<strong>接自家系统没接口：</strong>多数 harness 只能调命令行。",
     "<strong>多任务互相踩文件：</strong>同时跑几条工作线就冲突。"],
    ["下 MCode 桌面版，或用 npm 装 CLI。",
     "无头模式跑批量任务，SDK 可以嵌进 TypeScript 或 Python 服务。",
     "Bunny 协调器管多条工作线，避免抢同一个仓库。"],
    ["<strong>判断：</strong>模型厂自己下场做客户端，说明 harness 层已经是独立战场。",
     "<strong>判断：</strong>ACP 服务器是伏笔：它可以被别的 agent 当成工具调用。",
     "<strong>判断：</strong>标题写「成本与注意力约束下的智能」，打的是性价比，不是能力上限。"],
    ["coding-agent", "harness", "sdk", "tui", "minimax"])

add("forcedotcom", "sf-skills", "Python", "1,540", "557", "213",
    "🔥 Salesforce 把自己的开发体系做成技能 —— +213★，1,540★，首登。Apex、SOQL、LWC、Flow、权限集、Agentforce 各一套 skill，装进支持 Agent Skills 的客户端就能按官方流程写代码。",
    ["<strong>平台知识门槛高：</strong>Apex 与 SOQL 的坑，通用模型经常踩。",
     "<strong>生成的东西跑不通：</strong>权限集、字段依赖漏掉，部署才报错。",
     "<strong>流程没有标准：</strong>每家实施方的做法都不一样。"],
    ["把仓库里的 plugins/builder 装进客户端（Agentforce Vibes 优化过）。",
     "用自然语言描述需求，从技能里挑对应能力生成。",
     "想稳妥就从 Salesforce Development 插件的 README 起步，照官方流程走。"],
    ["<strong>判断：</strong>甲方把自己的平台知识做成 skill，等于用开源工具替代认证培训的市场。",
     "<strong>判断：</strong>插件里包含 hooks、commands、MCP servers，说明 skill 已经是完整的分发包，不是一份提示词。",
     "<strong>判断：</strong>这类官方 skill 会挤压第三方实施商的低端交付，实施费会往下走。"],
    ["salesforce", "agent-skills", "apex", "enterprise", "plugin"])

add("google-research", "harness2", "Python", "28,098", "2,795", "187",
    "🔥 让 agent 自己改自己的脚手架 —— +187★，2.8 万★，首登。Google Research 的递归 harness 框架：在同一个任务上提出改动、试探效果、再组合，全程不动模型权重。",
    ["<strong>harness 手工调：</strong>提示、工具、记忆、编排每换一个任务就要重调一遍。",
     "<strong>没有 ground truth：</strong>真实任务里没人告诉你这次改动是好是坏。",
     "<strong>调好就过期：</strong>换个领域，之前那套编排全失效。"],
    ["读 arXiv 论文与项目页，先理解 Propose–Probe–Compose 这步。",
     "把任务接进框架，让它自己产出候选的 harness 修改。",
     "用 JobBench 之类的基准复现，再换到自己的任务上。"],
    ["<strong>判断：</strong>「模型权重不动，只优化外围」这条路线，把改进成本从训练转移到编排，钱和时间的账完全不同。",
     "<strong>判断：</strong>用行为对比代替标准答案，这个思路能用在没有评测集的真实业务里，价值在方法而非代码。",
     "<strong>判断：</strong>Google Research 发这种框架，等于给 harness 工程化定了学术坐标。"],
    ["harness", "recursive", "research", "orchestration", "google"])

add("KKKKhazix", "khazix-skills", "Python", "23,521", "2,485", "178",
    "🔥 中文创作者开源自己的日常技能 —— +178★，2.35 万★，首登。7 个技能，多模型协作、目标定义、磁盘清理、AI 日报、文档对齐都在里面，40+ 客户端可装。",
    ["<strong>别人写的技能不敢用：</strong>不知道它会不会乱删文件、乱发请求。",
     "<strong>自己攒的用不出效果：</strong>没有版本管理，改几次就乱了。",
     "<strong>中文场景缺工具：</strong>清理磁盘、对齐 CLAUDE.md 这类活，英文技能不管。"],
    ["按 Agent Skills 标准装，Claude Code、Codex、Cursor、Kimi Code 等 40+ 客户端都能读。",
     "多模型协作：让你正在用的助手叫本机其他模型一起出方案、审改动。",
     "干完活跑一次 /neat，自动对齐项目文档、AGENTS.md 与记忆。"],
    ["<strong>判断：</strong>「都是自己项目里跑通一段时间才搬出来」这句话，是这类技能包唯一的可信度来源。",
     "<strong>判断：</strong>多模型协作那个技能点出了明年的一个方向：单 agent 不够，得让几个模型互相审。",
     "<strong>判断：</strong>2.35 万★ 说明中文创作者做技能包也能出圈，前提是场景真、文档清。"],
    ["agent-skills", "china", "multi-model", "productivity", "open-source"])

add("D4Vinci", "Scrapling", "Python", "109,089", "11,489", "166",
    "🔥 能自己适应页面改版的爬虫 —— +166★，10.9 万★，第 3 次上榜。从单次请求到全站爬取一套 API，选择器变了它会自己找回来，还带 agent skill。",
    ["<strong>选择器一改就废：</strong>前端重构之后，爬虫全线报错。",
     "<strong>反爬越来越狠：</strong>指纹、限速、Cloudflare 一挡，什么框架都白费。",
     "<strong>爬虫脚本不成体系：</strong>一个人一套写法，交接就断。"],
    ["<pre><code>pip install scrapling</code></pre>，也有 Docker 镜像。",
     "先抓一次做自适应学习，之后页面改版它能按结构找回目标。",
     "要交给 agent 就用它的 skill，让模型自己写抓取流程。"],
    ["<strong>判断：</strong>自适应选择器是它最值钱的部分，正对着「爬虫维护成本高于开发成本」这个现实。",
     "<strong>判断：</strong>10.9 万★ 的爬虫项目还出 agent skill，说明工具正在主动适配 agent 而不是反过来。",
     "<strong>判断：</strong>第 3 次上榜，抓取这条线在 AI 时代不但没消失，反而成了喂数据的入口。"],
    ["scraping", "adaptive", "python", "anti-bot", "agent-skills"])

add("jamiepine", "voicebox", "Python", "62,656", "7,974", "130",
    "🔥 开源语音工作台 —— +130★，6.27 万★，第 6 次上榜。克隆、听写、生成都在本地跑；它的 PR 由 agent crew 在 Linux 和 Mac Studio 上先测再合并。",
    ["<strong>语音工具按分钟计费：</strong>长音频成本高，试错更贵。",
     "<strong>声音素材要上传：</strong>个人音色一旦上传，撤回很难。",
     "<strong>功能割裂：</strong>克隆一个、听写一个、配音一个。"],
    ["下桌面版或从源码跑，模型本地加载。",
     "录音采样后克隆音色，或用听写做字幕。",
     "生成后直接导出，不上传云端。"],
    ["<strong>判断：</strong>第 6 次上榜，本地语音已经是稳定需求，不是尝鲜。",
     "<strong>判断：</strong>它的工程方式比功能更值得看：agent 团队跑测试与 rebase，人只做合并。",
     "<strong>判断：</strong>语音是最敏感的个人数据之一，本地加免费这两个词本身就是信任票。"],
    ["voice", "tts", "local-first", "cloning", "agent-workflow"])

TOPIC = ("🔥 <strong>今日主题：甲方开始自己发 skill，能力封装成了新的 SDK。</strong>"
         "Cloudflare 的安全审计技能第 8 次上榜，Salesforce 把自己的 Apex、SOQL、权限集打包成官方技能，Google Research 干脆把 harness 优化写成框架——这些都不是个人作品，是机构在把内部流程外发。"
         "另一条线全是「省」：ponytail 让 agent 少写代码（版本 5 自称代码少 53%），context-mode 省上下文，hindsight 省重复推理，LangBot 省平台对接。"
         "判断：技能包的红利期接近尾声，接下来能赢的是有平台知识、有内部流程、有真实评测的机构；个人做技能，要么垂直，要么就别做。")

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
assert len(data["days"]) == 110, len(data["days"])

with open(DATA, "w", encoding="utf-8") as fh:
    json.dump(data, fh, ensure_ascii=False, indent=2)

print("gap=%d 写入完成：%s，%d 个项目，总天数 %d" % (gap, TODAY, len(P), len(data["days"])))
for p in P:
    print("  %2d. %-42s %-6s +%-6s %9s★ count=%d" % (
        p["rank"], p["fullName"], p["badge"], p["starsToday"], p["stars"], p["count"]))
