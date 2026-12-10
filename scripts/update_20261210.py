#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-10 榜单更新（gap=4 平铺日：全部新面孔，14 条）"""
import json
from datetime import datetime

DATA = "/Users/xuefei/ai_project/yuanlaiai/yuanlaiai.github.io/data.json"
TODAY = "2026-12-10"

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
add("hindsightai", "hindsight", "Python", "69,096", "8,308", "2,236",
    "🔥 当天最高 +2,236★ —— 6.9 万★，首登。给 agent 换一种记忆：不是回放聊天记录，而是让它在任务里学会东西，官方称在长期记忆任务上做到 SOTA。",
    ["<strong>记忆只是检索：</strong>RAG 把历史找回来，但下次遇到同类问题还是要重新推理一遍。",
     "<strong>知识图谱维护不起：</strong>实体和关系要人工清洗，规模一大就烂掉。",
     "<strong>经验不沉淀：</strong>同一个团队踩过的坑，换个会话就忘了。"],
    ["<pre><code>pip install hindsight-api</code></pre>，也有 npm 客户端。",
     "接进现有 agent 框架，把任务结果写进记忆层而不是上下文。",
     "本地跑或直接用 Hindsight Cloud，仓库 MIT 许可。"],
    ["<strong>判断：</strong>「学习而不只是记住」这个定位，正好戳中 RAG 的天花板：检索能补上下文，补不了判断力。",
     "<strong>判断：</strong>6.9 万★ 加一篇 arXiv 论文，说明它不是纯工程包装，有公开的评测口径要接受检验。",
     "<strong>判断：</strong>公司从 Vectorize 改名为 Hindsight，产品线押在记忆这一层，赌的是 agent 的长期竞争力在经验而非模型。"],
    ["agent-memory", "rag", "learning", "long-term", "python"])

add("magnitudedev", "magnitude", "Rust", "15,753", "1,303", "1,750",
    "🔥 把 MoE 摊到显存、内存和 SSD —— +1,750★，1.58 万★，首登。预测下一个 token 要用哪些专家，提前从硬盘预取上来，让日常电脑跑大模型。",
    ["<strong>模型比内存大，跑不动：</strong>主流开源大模型是超稀疏 MoE，参数量远超单机显存。",
     "<strong>量化换来的质量损失：</strong>压到能装下，能力也跟着掉。",
     "<strong>换台机器就要重配：</strong>Apple、NVIDIA、AMD、Intel 各一套环境。"],
    ["从官网下安装包，macOS 苹果芯片与 Intel、Windows、Linux 都有。",
     "一键接到你已经在用的 agent：Pi、OpenCode、Hermes、Codex 等。",
     "它按 token 预测专家使用，GPU 放共享层与高频专家，内存放次高频，SSD 放其余。"],
    ["<strong>判断：</strong>只在每个 token 激活约 5% 专家，这个结构天生适合分层存储，Magnitude 吃的是架构红利。",
     "<strong>判断：</strong>预取做得好坏，决定它比别的本地引擎快多少，这也是它敢放 benchmark 页的原因。",
     "<strong>判断：</strong>本地推理的门槛正在从「买多大显存」变成「硬盘够不够快」，这是今年最实用的一条硬件结论。"],
    ["local-llm", "moe", "offloading", "rust", "inference"])

add("XiaomingX", "ai-money-maker-handbook", "CSS", "10,537", "958", "1,193",
    "🔥 中文 AI 副业合集 —— +1,193★，1.05 万★，首登。把用 AI 赚钱的案例、工具和平台汇总成一本手册，从搞流量到做产品都有。",
    ["<strong>信息全是碎片：</strong>赚钱方法散在小红书、公众号、推文里，看完不知道从哪下手。",
     "<strong>教程多是卖课：</strong>真案例少，讲原理的多。",
     "<strong>选错方向：</strong>挖金子的人太多，卖铲子的太少。"],
    ["直接读 README，按「如何开始副业最稳妥」四条建议挑方向。",
     "顺藤摸到配套资源：跨境技术栈、独立开发者项目、提示词大全。",
     "想贡献就提 issue，把自己的案例加进去。"],
    ["<strong>判断：</strong>1 万★ 说明「AI 变现」在中文世界的搜索需求远大于技术需求，这是内容而非工具的市场。",
     "<strong>判断：</strong>它最诚实的部分是把「卖铲子而非挖金子」写在最前面，这其实是给读者的风险提示。",
     "<strong>判断：</strong>手册类仓库的生命周期取决于持续投稿，一旦停更，价值衰减比工具类快得多。"],
    ["china", "side-income", "guide", "content", "cases"])

add("PurpleDoubleD", "locally-uncensored", "TypeScript", "6,861", "989", "1,094",
    "🔥 一个应用装下本地 AI 全家桶 —— +1,094★，6,861★，首登。聊天、画图、视频、编码 agent 都在同一个桌面应用里，装完选模型就能用。",
    ["<strong>本地工具要装一堆：</strong>聊天一个、画图一个、编码一个，配置互相打架。",
     "<strong>Docker 和命令行劝退：</strong>想用本地模型的人，多半不想先学容器。",
     "<strong>审核限制：</strong>本地模型本该自由，前端却常带着平台级过滤。"],
    ["从 releases 下对应平台的安装包。",
     "打开后选模型即可，本地模式全部跑在自己机器上。",
     "需要更强模型可以切云端，本地与云端共用一个界面。"],
    ["<strong>判断：</strong>「无 Docker、无终端、无配置文件」这三句，是对本地 AI 门槛最准确的三刀。",
     "<strong>判断：</strong>AGPL v3 加上 OpenSSF 评分徽章，作者在意的是可审计性，这在同类项目里少见。",
     "<strong>判断：</strong>名字本身就在做筛选，它要的用户是明确不想被审核的那批人。"],
    ["local-ai", "desktop", "all-in-one", "image-generation", "coding-agent"])

add("BitterSecurity", "Decepticon", "Python", "10,408", "1,926", "910",
    "🔥 自主红队 agent —— +910★，1.04 万★，首登。给目标就自己规划攻击链、跑工具、留证据，仓库开头自嘲「又一个只会 nmap 写报告的 AI 黑客？」",
    ["<strong>渗透测试靠人串流程：</strong>侦察、枚举、利用、写报告，每一步都占人。",
     "<strong>agent 只会跑单点工具：</strong>不会根据结果改计划，遇到墙就停。",
     "<strong>证据散落：</strong>复现路径和截图没有统一留档。"],
    ["需要 Docker 与 Compose v2，用官方一行脚本安装。",
     "启动后在终端或 Web 工作区里给目标与范围。",
     "它产出作战计划、浏览器截图、诊断报告，过程可回放。"],
    ["<strong>判断：</strong>README 第一句就是自嘲，说明作者清楚这个赛道已经塞满 demo，差异要在自主规划能力上体现。",
     "<strong>判断：</strong>正在整体迁移到 Rust 并做桌面端，这是把研究项目产品化的信号。",
     "<strong>判断：</strong>和 Claude-BugHunter 那类技能包比，它的赌注是「全自动」而不是「辅助人」，风险与争议都更大。"],
    ["red-team", "autonomous-agent", "security", "docker", "pentest"])

add("langbot-app", "LangBot", "Python", "21,159", "1,984", "845",
    "🔥 把 agent 接进各种聊天软件 —— +845★，2.1 万★，首登。生产级 IM bot 平台，微信、QQ、Discord 一次接完，还带可视化工作流。",
    ["<strong>每个平台一套 SDK：</strong>微信、QQ、Discord、Slack 协议各异，维护成本翻倍。",
     "<strong>从 demo 到生产差很远：</strong>限流、会话保持、多租户，demo 里都没有。",
     "<strong>改流程要改代码：</strong>业务同学想调一句话的回答逻辑，得排开发。"],
    ["用 Docker Compose 起服务，后台里配平台适配器。",
     "接 Dify、Coze、n8n、Langflow、Deerflow 等已有的编排后端。",
     "工作流是可视化的：一句话描述需求，助手在画布上搭好、测完、开关打开。"],
    ["<strong>判断：</strong>2.1 万★ 的真实来源是「省掉重复对接」，企业里最贵的就是这种胶水。",
     "<strong>判断：</strong>把自己定位成中间层而不是模型层，所以在模型换代的周期里活得久。",
     "<strong>判断：</strong>工作流用自然语言生成再自动测试，这个形态正在成为 agent 产品的默认配置。"],
    ["chatbot", "im", "workflow", "rag", "self-hosted"])

add("Graphify-Labs", "graphify", "Python", "159,329", "15,354", "464",
    "🔥 第 7 次上榜 —— +464★，15.9 万★。把一个代码库连同文档、SQL、配置一起抽成可查询的知识图谱，用斜杠命令问它问题。",
    ["<strong>大仓库读不完：</strong>agent 一次只能看几个文件，跨模块的因果关系看不见。",
     "<strong>grep 只能找字面：</strong>问「这个改动会影响谁」，搜索给不出答案。",
     "<strong>知识散在多种文件里：</strong>代码、SQL、配置、文档各说各话。"],
    ["<pre><code>/graphify</code></pre> 在当前目录生成图谱。",
     "<pre><code>/graphify query \"attention 和优化器是怎么连起来的？\"</code></pre>",
     "支持 <pre><code>--watch</code></pre> 随文件变化自动更新，也能 add 论文或推文进图谱。"],
    ["<strong>判断：</strong>7 次上榜说明「让 agent 看见全局结构」是长期需求，不是一时兴起。",
     "<strong>判断：</strong>支持把论文、推文一起入图，它想做的不是代码索引，是项目级知识库。",
     "<strong>判断：</strong>15.9 万★ 已经把这类工具推到基础设施位置，后来者要赢只能靠图谱质量。"],
    ["knowledge-graph", "codebase", "query", "agent-skills", "indexing"])

add("mksglu", "context-mode", "JavaScript", "35,670", "2,448", "438",
    "🔥 把工具输出挡在上下文外 —— +438★，3.57 万★，第 4 次上榜。本地插件，让 agent 处理长输出时不再把它整段塞进对话。",
    ["<strong>一次 grep 就撑爆上下文：</strong>工具返回几千行，模型开始丢前面的指令。",
     "<strong>token 花在日志上：</strong>真正要看的只有几行，其余都在烧钱。",
     "<strong>压缩有损：</strong>模型自己总结，关键错误码常被抹掉。"],
    ["装成 Claude Code 等客户端的插件或 npm 包。",
     "工具输出走后处理层，只把提炼结果给模型。",
     "本地运行，不上传内容。"],
    ["<strong>判断：</strong>3.57 万★ 说明上下文管理已经从技巧变成独立工具品类。",
     "<strong>判断：</strong>它的位置很聪明：不改模型、不改工具，只改中间那段管道。",
     "<strong>判断：</strong>这类插件未来会被客户端内置，时机窗口大概还有一两个版本。"],
    ["context", "tokens", "plugin", "coding-agent", "local"])

add("NousResearch", "hermes-agent", "Python", "269,898", "61,629", "376",
    "🔥 第 4 次上榜 —— +376★，27 万★。一个会长大的 agent：技能、记忆、工具都能自己加，跑在你自己的机器上。",
    ["<strong>agent 每次从零开始：</strong>换台机器、换个会话，能力和习惯都不带走。",
     "<strong>能力锁死在厂商：</strong>想加一个内部工具，得等平台排期。",
     "<strong>数据和记忆不在自己手里：</strong>长期用下来，最值钱的是记忆，偏偏存在别人服务器。"],
    ["按官方脚本安装，本地起服务。",
     "用技能与插件扩展能力，技能可以自己写、也可以装别人的。",
     "把常用流程固化成技能，下次一句话触发。"],
    ["<strong>判断：</strong>27 万★ 的项目，卖点不是模型而是「可扩展 + 本地」，这两条正好是闭源 agent 的死穴。",
     "<strong>判断：</strong>它自己能被别的项目当客户端接入（Magnitude、free-claude-code 的列表里都有），说明生态位是底座。",
     "<strong>判断：</strong>技能与记忆都落在本地文件里，迁移成本低，这是长期使用的关键。"],
    ["agent", "local-first", "skills", "memory", "open-source"])

add("jamiepine", "voicebox", "Python", "62,470", "7,946", "276",
    "🔥 开源语音工作台 —— +276★，6.2 万★，第 5 次上榜。克隆、听写、生成都在本地跑，界面自己写着「built with Capy」：PR 由 agent crew 在 Linux 和 Mac Studio 上先测。",
    ["<strong>语音工具按分钟计费：</strong>长音频成本高，试错更贵。",
     "<strong>声音素材要上传：</strong>个人音色一旦上传，撤回很难。",
     "<strong>功能割裂：</strong>克隆一个、听写一个、配音一个。"],
    ["下桌面版或从源码跑，模型本地加载。",
     "录音采样后克隆音色，或用听写做字幕。",
     "生成后直接导出，不上传云端。"],
    ["<strong>判断：</strong>它的工程方式比功能更值得看：核心维护者用 agent 团队跑测试与 rebase，人只做合并。",
     "<strong>判断：</strong>6.2 万★ 里有一部分是「本地 + 免费」的信任票，语音是最敏感的个人数据之一。",
     "<strong>判断：</strong>agent 参与自身代码库的维护，这件事在 2026 年从演示变成了日常。"],
    ["voice", "tts", "local-first", "cloning", "agent-workflow"])

add("MiniMax-AI", "minimax-code", "TypeScript", "2,805", "352", "200",
    "🔥 MiniMax 开源自己的编码 harness —— +200★，2,805★，首登。终端 TUI、无头 CLI、TypeScript/Python SDK、ACP 服务器，还带一个叫 Bunny 的多线协调器。",
    ["<strong>编码 agent 绑死模型：</strong>用哪家 harness 就得用哪家模型。",
     "<strong>想接进自家系统：</strong>多数 harness 没有 SDK，只能调命令行。",
     "<strong>多任务排队：</strong>同时跑几条工作线，容易互相踩文件。"],
    ["下 MCode 桌面版，或用 npm 装 CLI。",
     "无头模式跑批量任务，SDK 可以在 TypeScript/Python 里嵌。",
     "Bunny 协调器管多条工作线，避免抢同一个仓库。"],
    ["<strong>判断：</strong>模型厂自己开源 harness，等于承认客户端层的竞争独立于模型分数。",
     "<strong>判断：</strong>2,805★ 说明它还没出圈，但 ACP 服务器这个接口是个伏笔：可以被别的 agent 调用。",
     "<strong>判断：</strong>「成本与注意力约束下的智能」这句标题，其实是在打性价比而不是能力。"],
    ["coding-agent", "harness", "sdk", "tui", "minimax"])

add("Imbad0202", "academic-research-skills", "Python", "60,335", "4,579", "171",
    "🔥 第 7 次上榜 —— +171★，6 万★。把论文流程拆成研究、写作、评审、修改、定稿五个阶段，每个阶段一个 Claude 技能。",
    ["<strong>一段段生成，前后不连贯：</strong>每节都通顺，合起来不像一篇。",
     "<strong>流程每次重启：</strong>期刊格式、审稿回应全靠人脑记。",
     "<strong>经验不可复用：</strong>好用的 prompt 留在聊天记录里。"],
    ["<pre><code>/plugin marketplace add Imbad0202/academic-research-skills</code></pre>",
     "<pre><code>/plugin install academic-research-skills</code></pre>",
     "<pre><code>/ars-plan</code></pre> 用苏格拉底式提问把结构走一遍。"],
    ["<strong>判断：</strong>第 7 次上榜，学术场景的复访率比多数编码工具都高。",
     "<strong>判断：</strong>分阶段技能比万能 prompt 稳，这是技能包能连续上榜的结构性原因。",
     "<strong>判断：</strong>非商用许可挡住了企业流水线，也保住了它在个人研究者里的口碑。"],
    ["claude-skills", "research", "academic", "writing", "plugin"])

add("rohitg00", "ai-engineering-from-scratch", "Python", "82,895", "14,942", "155",
    "🔥 从零手搓 AI 工程 —— +155★，8.29 万★，第 7 次上榜。每课先写一个小实现跑通，再告诉你生产工具在同一处做了什么。",
    ["<strong>会调框架不会排错：</strong>loss 变 NaN、agent 反复调同一个工具，只能干看。",
     "<strong>教程停在 demo：</strong>能跑通，但不知道生产里差哪几层。",
     "<strong>知识不成体系：</strong>东学一个库、西看一篇博客。"],
    ["按课程顺序读，每课都有可跑的最小实现。",
     "写完再对照生产工具的做法，看差距在哪。",
     "仓库按主题分层，可以只挑 agent 或训练那部分。"],
    ["<strong>判断：</strong>「框架调用掩盖了会坏的那部分」这句，是今年最好的教学理由。",
     "<strong>判断：</strong>8.29 万★ 说明「从零」这种笨办法在 AI 时代反而稀缺，因为大家都想直接调 API。",
     "<strong>判断：</strong>第 7 次上榜，中文社区的 hello-agents 走的是同一条路，教学类项目的复访率天然高。"],
    ["education", "from-scratch", "llm", "agents", "engineering"])

add("google", "artemis", "Python", "18,868", "2,144", "119",
    "🔥 Google 的自主测试 agent —— +119★，1.89 万★，首登。通过 MCP 接进 Antigravity：一句话描述场景，它出测试计划、驱动真机跑、给诊断报告。",
    ["<strong>移动端测试靠人点：</strong>回归测试重复且慢，真机排队更慢。",
     "<strong>脚本一改就废：</strong>UI 变动导致选择器失效，维护成本高。",
     "<strong>性能问题说不清：</strong>测试能过，卡顿在哪没人测。"],
    ["配好 MCP，把 ARTEMIS 接进 Antigravity。",
     "用自然语言写场景与目标指标。",
     "它生成计划供你确认，然后驱动设备执行并输出报告。"],
    ["<strong>判断：</strong>Google 把测试 agent 做成 MCP 服务而不是独立 App，说明它想要的是被别的 agent 调用。",
     "<strong>判断：</strong>「驱动真机 + 性能剖析」这两条，正好补上纯 UI 自动化的空白。",
     "<strong>判断：</strong>1.89 万★ 但日增只有 119，热度不在爆发阶段，这类内部工具外溢通常慢热。"],
    ["testing", "mcp", "android", "automation", "google"])

TOPIC = ("🔥 <strong>今日主题：agent 的瓶颈从模型转向资源调度。</strong>"
         "Hindsight 把记忆从头像式回放改成会学习的状态，context-mode 把工具输出挡在上下文之外，Magnitude 把 MoE 的专家按使用频率摊到显存、内存和 SSD——三件事解决的是同一个问题：上下文和显存都不够用。"
         "另一端是能力封装：Decepticon 做自主红队，LangBot 把 agent 接进各种聊天软件，MiniMax 开源自己的编码 harness，Google 把测试 agent 做成 MCP 服务。"
         "判断：接下来一年，模型分数之外真正拉开差距的是资源调度（记忆、上下文、显存）与接口形态（MCP、harness、SDK），而不是谁的榜单名次高一分。")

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
assert len(data["days"]) == 109, len(data["days"])

with open(DATA, "w", encoding="utf-8") as fh:
    json.dump(data, fh, ensure_ascii=False, indent=2)

print("gap=%d 写入完成：%s，%d 个项目，总天数 %d" % (gap, TODAY, len(P), len(data["days"])))
for p in P:
    print("  %2d. %-40s %-6s +%-6s %9s★ count=%d" % (
        p["rank"], p["fullName"], p["badge"], p["starsToday"], p["stars"], p["count"]))
