#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-13 榜单：gap=1 双栏日（新面孔 6 / 连登 6）。"""
import json
from datetime import datetime

DATA = "/Users/xuefei/ai_project/yuanlaiai/yuanlaiai.github.io/data.json"
TODAY = "2026-12-13"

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


# --------------------------- 新面孔 ---------------------------
add("BaaRai", "ARTEX", "Go", "39,255", "14,369", "1,090",
    "🔥 当日最高 +1,090★ —— 3.93 万★，首登。自主渗透测试系统：规划器把目标拆成意图，worker 用真实工具执行，每条结论都绑着能复现的请求与响应。单 Go 二进制、自托管、可接本地 Ollama。",
    ["<strong>扫描器只给结论：</strong>报告里一句「存在 SQL 注入」，拿不出对应的请求与被注入的参数，开发不认，复测也无从下手。",
     "<strong>黑盒 AI 红队会跑飞：</strong>不给范围、不设预算，模型一边扫一边花 token，最后连跑过哪些路径都说不清。",
     "<strong>请外部团队成本高：</strong>一次渗透按周排期，改完还要再来一轮，CI 里放不进去。"],
    ["<pre><code>git clone https://github.com/BaaRai/ARTEX &amp;&amp; cd ARTEX &amp;&amp; cp .env.example .env</code></pre>填好 POSTGRES_PASSWORD 与 ARTEX_RUNNER_TOKEN，再 <pre><code>docker compose up -d</code></pre>，控制台的 8787 端口首访要 setup token。",
     "System → LLM 里配 Anthropic、OpenAI 兼容端点或本地 Ollama；开任务前把并发 worker 数设到 2 以上。",
     "建任务时挂两套 LLM profile 并按顺序排，打开多模型 worker 轮换，某个模型成功率掉下去会自动换下一个。"],
    ["<strong>判断：</strong>漏洞扫描的信任缺口在举证环节，ARTEX 把 MITM 代理录制和浏览器扩展抓的真实流量绑进结论，这个设计比模型强弱更决定它能不能进企业流程。",
     "<strong>判断：</strong>AGPL-3.0 加自托管，等于放弃了靠托管服务收费的路，转去卖支持；安全项目愿意这么选，通常说明客户是内部团队而非 SaaS。",
     "<strong>判断：</strong>一个渗透平台能跑本地 Ollama，意味着红队的算力门槛被压平，接下来拼的是工具链覆盖和范围治理规则，不是谁的模型大。"],
    ["security", "pentest", "autonomous-agent", "self-hosted", "go"])

add("koala73", "worldmonitor", "TypeScript", "93,539", "14,896", "607",
    "🔥 +607★ —— 9.35 万★，第 2 次上榜（上次是 7 月，6.54 万★）。实时全球情报面板：AI 聚合新闻、地理冲突追踪、31 国的国家不稳定指数、金融与大宗商品雷达，整套还能用 Ollama 本地跑。",
    ["<strong>情报散在几十个源：</strong>新闻、冲突、航运、气象、市场各看一个站，拼在一起已经是半小时的活。",
     "<strong>开源面板多是演示：</strong>前端好看，后端数据管道不给，自托管起不来。",
     "<strong>接不进自己的 agent：</strong>没 API、没 MCP，只能人看，没法让程序消费。"],
    ["<pre><code>curl -fsSL https://www.worldmonitor.app/install.sh | bash</code></pre>起整套 Docker 栈（面板、Redis、AIS 中继、种子数据），3000 端口打开。",
     "只想在终端看就 <pre><code>npx worldmonitor</code></pre>；要嵌进自己代码有 Python、Ruby、Go 三套 SDK。",
     "切 Ollama 后不需要任何 API key；桌面端一个 Tauri 二进制，装一次在应用内切世界、科技、金融、大宗、能源等站点变体。"],
    ["<strong>判断：</strong>四个月多出 2.8 万★，涨的是产品面而不是模型能力：多站点变体、桌面端、五语言 SDK、MCP 接口，这套组合把它从一块看板变成数据源。",
     "<strong>判断：</strong>AGPL 加上「别拿 fork 冒充官网」的声明，是内容型开源在防套壳变现；这类项目越火，许可证条款越会成为选型时的实际门槛。",
     "<strong>判断：</strong>本地 Ollama 能跑全栈，说明情报聚合的边际成本可以压到零，长期看免费面板会挤掉大部分订阅制的「全球局势」产品。"],
    ["osint", "dashboard", "geopolitics", "mcp", "self-hosted"])

add("NousResearch", "hermes-agent", "Python", "271,141", "62,197", "342",
    "🔥 +342★ —— 27.1 万★，第 5 次上榜。Nous Research 的自改进 agent：干活时自己写技能、用时改技能、开新会话还能搜到自己过去的对话，同时维护一份跨会话的用户模型。$5 VPS 到 GPU 集群都能跑。",
    ["<strong>每次开会话都从零：</strong>昨天教过的流程今天要再说一遍，长任务的经验留不下来。",
     "<strong>技能得靠人写：</strong>团队真实工作流写不完，写完也没人维护。",
     "<strong>绑在笔记本上：</strong>合盖就断，夜里做不完的活第二天重来。"],
    ["<pre><code>curl -fsSL https://hermes-agent.nousresearch.com/install.sh | bash</code></pre>原生 Windows 也有 PowerShell 安装路径，不用 WSL。",
     "<pre><code>hermes model</code></pre> 换供应商：Nous Portal、OpenRouter、OpenAI、自建端点，改配置不改代码。",
     "gateway 一个进程接 Telegram、Discord、Slack、WhatsApp、Signal；六种终端后端含 Docker、SSH、Modal、Daytona、Vercel Sandbox，空闲时环境休眠。"],
    ["<strong>判断：</strong>27 万★ 已经是 agent 框架里最大的单体仓库之一，今天却只 +342，星标盘子饱和了，增量指标换成了留存和日活。",
     "<strong>判断：</strong>内置 cron、子 agent、六种后端，这些不是演示功能，是「能无人值守跑一周」的必要件；框架之争正在从能力清单转到长跑可靠性。",
     "<strong>判断：</strong>技能遵循 agentskills.io 标准，意味着它和 khazix 那类个人技能包共享同一分发层，框架和应用技能的边界会被这个标准抹平。"],
    ["agent-framework", "self-improving", "memory", "cli", "messaging"])

add("weave-os", "router", "Go", "6,306", "507", "293",
    "🔥 +293★ —— 6,306★，首登。给 agent 请求选模型的代理：HMM 分类器判断这一问要多难，50 毫秒内出结果，官方口径省 40%-70% 成本。npx 一条命令把 Claude Code、Codex、Copilot 指到它上面。",
    ["<strong>每个请求都用最贵的模型：</strong>改个拼写和重构整个模块付一样的钱。",
     "<strong>手工切模型不可维护：</strong>难度判断靠人的直觉，团队里没人知道该设什么规则。",
     "<strong>换工具就换一套配置：</strong>Claude Code、Codex、Copilot、OpenCode 各自填 base URL，切回去还得记原始设置。"],
    ["<pre><code>npx @weave-os/router --claude</code></pre> 或换 --codex、--copilot、--opencode、--pi，安装器直接改客户端配置并加一个 weave-auto 模型。",
     "自托管：克隆后 .env.local 写 provider key 与 admin 密码，<pre><code>make full-setup</code></pre>，路由器在 8080、面板在 /ui/，会打印 rk_ 开头的路由键。",
     "要原生 API 就用 <pre><code>https://router.weaveos.com/v1</code></pre> 加 rk_ key，OpenAI 兼容，流式、工具调用、视觉都透传。"],
    ["<strong>判断：</strong>模型越便宜越多，定价权就往「决定这次用谁」的那一层挪；路由器是这轮里最容易变成收费站的位置。",
     "<strong>判断：</strong>HMM 分类器不靠大模型自评，说明这套难度判断轻到能塞进每个请求，也说明它的上限在特征工程而不在算力。",
     "<strong>判断：</strong>Cursor 那条限制值得记：它的请求从 Cursor 自己服务器发出，localhost 路由器根本收不到，只能上公网可达地址；自托管方案在商业客户端上都会撞这类边界。"],
    ["llm-router", "cost-optimization", "gateway", "hmm", "self-hosted"])

add("CopilotKit", "OpenBot", "TypeScript", "15,534", "2,241", "229",
    "🔥 +229★ —— 1.55 万★，首登。CopilotKit 出的自托管「AI 同事」工作台，对着闭源 AI bot 的替代品：Mac 与 Windows 安装包、iPhone 和 Android 客户端、K8s 部署全都有，发消息前会停下来等你批准。",
    ["<strong>数据要出境：</strong>闭源 AI bot 把会话和文件都收走，金融医疗这类团队过不了合规。",
     "<strong>团队共用缺基建：</strong>企业登录、工具权限、审批、审计，演示版一样没有。",
     "<strong>自建要拼三块：</strong>前端工作台、隔离沙箱、多个 agent 的编排，自己写至少两个月。"],
    ["下载 dmg 或 exe 本地跑，前端和 Docker 后端打包成一个应用，不需要终端和开发工具。",
     "团队用：Kubernetes 部署，或在 OpenBot for Business 早期访问里接公司登录、工具权限和审批流水。",
     "它构建在 AG-UI 协议上，自己已有的 agent 可以按协议接进来，不用重写。"],
    ["<strong>判断：</strong>「AI 同事」这个品类被做协议的公司占了位——CopilotKit 同时握 AG-UI 和 OpenBot，应用层和协议层互相抬，个人开发者在这个方向上没有位置。",
     "<strong>判断：</strong>桌面端 + 手机端 + K8s 三套发行，客户画像写得很清楚：要的是团队采购，不是一个人尝鲜。",
     "<strong>判断：</strong>企业版还在早期访问、开源版已可用，这个顺序意味着商业化跑在功能完善前面，选型时要算清楚一年后哪些能力会进付费墙。"],
    ["ai-coworker", "self-hosted", "ag-ui", "enterprise", "typescript"])

add("MervinPraison", "PraisonAI", "Python", "10,134", "1,806", "203",
    "🔥 +203★ —— 1.01 万★，首登。把 agent 拆成五块分别装：框架（agents）、聊天机器人（bot）、终端写码（code）、MCP 桥、微调（train），主打完全离线，README 里用 Ollama 加 Llama 3.2、不填任何 key 就跑通。",
    ["<strong>框架绑云 API：</strong>银行、保险、医院的合规团队根本没得选。",
     "<strong>一个项目装五六个库：</strong>依赖冲突和版本错配比写业务代码还费时间。",
     "<strong>质量下滑没法回退：</strong>自建模型答得不如云端时，只能人工发现再手工换回去。"],
    ["<pre><code>pip install praisonaiagents</code></pre> 先只上核心框架，写第一个 agent。",
     "<pre><code>praisonai-bot onboard</code></pre> 把 agent 接到 Telegram、Discord、Slack、WhatsApp 常驻；<pre><code>praisonai-code code</code></pre> 进终端改代码。",
     "<pre><code>praisonai-mcp connect cursor</code></pre> 把自己写的工具塞进 Cursor、Claude Desktop 这类 MCP 客户端。"],
    ["<strong>判断：</strong>2M+ 下载、一年 600+ 次发布，这是高频小步的走法，代价是版本间行为漂移，生产用要锁版本。",
     "<strong>判断：</strong>「Private AI」按任务验收再交接给自建模型、不行就自动回退并留记录，这是给受监管行业准备的合规卖点，不是给极客的性能卖点。",
     "<strong>判断：</strong>六个包拆开卖降低了上手门槛，也把耦合藏到了装齐之后；试用阶段先只用 agents，别一上来全装。"],
    ["agent-framework", "local-llm", "offline", "mcp", "privacy"])

# --------------------------- 连登 ---------------------------
add("cloudflare", "security-audit-skill", "JavaScript", "86,311", "6,269", "1,416",
    "🔥 连登最高 +1,416★ —— 8.63 万★，第 9 次上榜。Cloudflare 的安全审计技能：中等仓库全量审计 1 到 2.5 小时、花 17 到 51 美元，报告里每条缺陷都带攻击路径、影响、修法，以及第二路独立复核的结论。",
    ["<strong>安全评审排期以周计：</strong>等外部团队进场的时候，功能已经上线了。",
     "<strong>扫描器报一堆没法落地的告警：</strong>没有攻击路径，开发看完还是不知道改哪里。",
     "<strong>把代码交给第三方有顾虑：</strong>尤其在合规团队，扫描器本身就是新的风险面。"],
    ["克隆仓库后把 skills/security-audit 整个目录拷进 harness 的 skills 目录（OpenCode、Claude Code、Codex、Pi 各有一处路径），要拷副本不要软链。",
     "对 agent 说 <pre><code>security audit this codebase</code></pre>，它会先讲清跑哪些流程、几个 agent、多久、多少钱，再等你同意。",
     "重要代码跑两遍，脚本会把两次的报告合并；报告里只靠仓库外信息才能回答的问题会单独列给所有者。"],
    ["<strong>判断：</strong>第 9 次上榜还涨 1,416★，是这轮榜单里最稳的一条：安全审计是少数「结果能被验收」的 agent 场景。",
     "<strong>判断：</strong>它主动写明默认不跑代码、结论是线索不是证明，这种自我设限反而让机构敢用；有边界的工具才能进采购流程。",
     "<strong>判断：</strong>把按次的成本公开到「17 到 51 美元」，比按 agent 数订阅更接近企业预算的写法，这条定价策略值得抄。"],
    ["security-audit", "agent-skill", "threat-model", "code-review", "cloudflare"])

add("mksglu", "context-mode", "JavaScript", "37,920", "2,759", "1,274",
    "🔥 +1,274★ —— 3.79 万★，第 6 次上榜。把工具输出挡在上下文窗口外：任务在本地沙箱里跑，完整输出落进 SQLite 全文索引，只把问到的部分还给 agent。官方测量 99.4% 的输出字节不进上下文。",
    ["<strong>一次调试就塞满窗口：</strong>翻几个大文件、跑两条命令，上下文就满了，自动压缩后细节全丢。",
     "<strong>压缩等于遗忘：</strong>被压掉的那几百行里往往就有答案。",
     "<strong>长会话恢复要重读一切：</strong>44 万字节的 transcript 重新读一遍，等于重花一次钱。"],
    ["装插件后不用改工作流，10 个 coding agent 都支持，对外暴露 9 个 MCP 工具。",
     "索引落在 <pre><code>~/.context-mode</code></pre>，一个项目一个 context.db，全程离线，零遥测。",
     "Code Mode：让 agent 写一段脚本读数据，只有脚本的打印结果进上下文，原始内容留在库里。"],
    ["<strong>判断：</strong>两个月量级从 1 万涨到 3.8 万★，说明上下文成本是全行业的共同痛点，不需要教育市场。",
     "<strong>判断：</strong>插件永久免费、Gateway 按订阅收费的分层，是这个品类目前唯一跑通的定价：本地省 token 免费，跨会话记忆收钱。",
     "<strong>判断：</strong>把「零遥测、离线可用、每次网络请求都列出」写进 README，是在跟企业采购对话而不是跟个人用户对话。"],
    ["context-window", "token-optimization", "sqlite", "mcp", "local-first"])

add("DietrichGebert", "ponytail", "JavaScript", "210,637", "12,615", "1,109",
    "🔥 +1,109★ —— 21.1 万★，第 3 次上榜。让 agent 像最懒的资深工程师那样写代码。5.4 版加了 task-to-PR：自己开 worktree、写码写测试、循环 10 轮独立评审，最后合并仍留给人按。同模型对比：代码 -53%、时间 -41%、成本 -26%、token -45%。",
    ["<strong>agent 爱造轮子：</strong>让它加个日期选择器，它手写一个日历组件 335 行，而仓库里就有现成的 Input。",
     "<strong>代码越多评审越慢：</strong>产出翻倍，人的审查时间跟着翻倍。",
     "<strong>成本和上下文线性涨：</strong>每个多余文件都会在后续轮次里重复付费。"],
    ["装 skill，20 个 agent 可用；它只改提示与流程，不接管你的仓库。",
     "<pre><code>/ponytail-task-to-pr</code></pre> 给一张 ticket 或一段讨论过的需求，它先复述计划等你说走，再开分支干活、提 PR、跑评审循环。",
     "Claude Code 里 prompt 上方会显示成本带：本次花费、上一轮、平均每轮、token 数、复用比例、最后改动后的测试状态。"],
    ["<strong>判断：</strong>21 万★ 在技能类项目里排第二，仅次于 hermes-agent 这类完整框架，说明「约束 agent」比「增强 agent」更受欢迎。",
     "<strong>判断：</strong>5.4 的 benchmark 是 39 个任务、包含真实 FastAPI + React 仓库、每项跑 5 次，方法写在仓库里，比任何口号都可信。",
     "<strong>判断：</strong>98% 的风险逻辑带测试，不用它是 68%，这组数说明少写代码和少测试是两件事，砍掉的应该是重复实现。"],
    ["coding-agent", "code-review", "agent-skill", "cost-optimization", "pr-automation"])

add("hindsightai", "hindsight", "Python", "72,010", "9,046", "1,058",
    "🔥 +1,058★ —— 7.2 万★，第 3 次上榜。会学的 agent 记忆：重点不在回放会话记录，在把经历长成判断。LongMemEval 上自称 SOTA，弗吉尼亚理工 Sanghani 中心和华盛顿邮报独立复现过它自己的数，其余厂商是自报成绩。",
    ["<strong>RAG 记不住人和事的变化：</strong>三个月前说过的偏好和上周说的冲突，检索出来一样重。",
     "<strong>知识图谱维护成本高：</strong>实体和关系要人喂，喂不动就荒废。",
     "<strong>换模型就丢记忆：</strong>记忆绑在某家的向量库上，迁移等于从零开始。"],
    ["<pre><code>docker run -it --pull always -p 8888:8888 -p 9999:9999 images.hindsight.ai/hindsight:latest</code></pre>，8888 是 API、9999 是界面。",
     "不想起服务就用 Python 内嵌模式，进程内直接调。",
     "25+ 供应商：openai、anthropic、gemini、groq、bedrock、minimax、deepseek，或 ollama、lmstudio、llamacpp 本地跑；也有 MCP server 接 coding agent。"],
    ["<strong>判断：</strong>三天内两次上榜、每次 +1,000 上下，记忆层是这轮 agent 里最确定的缺口，比再做一个框架更稀缺。",
     "<strong>判断：</strong>公司从 Vectorize 改名 Hindsight AI、仓库保持 MIT，说明记忆正在从某个框架的功能变成独立产品。",
     "<strong>判断：</strong>「第三方独立复现」是它最硬的资产；记忆效果的评测很容易自说自话，愿意让外部跑一遍的项目才值钱。"],
    ["agent-memory", "longmemeval", "rag-alternative", "mcp", "state-of-the-art"])

add("langbot-app", "LangBot", "Python", "23,919", "2,548", "927",
    "🔥 +927★ —— 2.39 万★，第 3 次上榜。把 agent 塞进已经装着的聊天软件：Slack、Discord、Telegram、微信、QQ、飞书、钉钉、企微，工作流在画布上拼，Dify 里做好的 agent 直接接到通道。",
    ["<strong>每个平台一套 SDK：</strong>微信、QQ、Discord 协议各异，维护成本翻倍。",
     "<strong>演示能跑、上线卡住：</strong>限流、会话保持、多租户，示例里都没有。",
     "<strong>改一句回答要排期：</strong>业务同学想调话术，得等开发排版本。"],
    ["Docker Compose 起服务，后台里配平台适配器，五个平台一起接。",
     "接 Dify、Coze、n8n、Langflow、Deerflow 这些已有的编排后端，不重写 agent。",
     "一句话描述需求，工作流在画布上自动搭好、自测通过、开关打开。"],
    ["<strong>判断：</strong>三天两上榜，通道层比模型层更有黏性：模型可以换，群里那个机器人不能停。",
     "<strong>判断：</strong>2.39 万★ 对 2,548 fork，比例接近 9:1，比同类明显偏高，自托管比例高，说明用户是把它装在自己服务器上跑社群。",
     "<strong>判断：</strong>插件市场单独建站，是在复制浏览器扩展的分发逻辑；通道型产品最终都靠生态而不是功能拉开差距。"],
    ["chatbot", "im", "workflow", "multi-platform", "self-hosted"])

add("KKKKhazix", "khazix-skills", "Python", "23,658", "2,525", "320",
    "🔥 +320★ —— 2.37 万★，第 2 次上榜。数字生命卡兹克的七个中文 skill 合集：多模型协作、目标定义、磁盘清理、AI 资讯查询、文档对齐、万字研究、公众号写作，40+ 支持 agentskills.io 标准的 agent 都能装。",
    ["<strong>中文工作流没人打包：</strong>英文 skill 一堆，中文场景的排版、口径、平台习惯全得自己写。",
     "<strong>装完不知道有没有新版：</strong>手动 clone 的技能，更新全靠记。",
     "<strong>写作类 agent 一开口就是 AI 腔：</strong>术语堆砌、破折号成瘾、每段都收金句。"],
    ["对 agent 说 <pre><code>帮我安装这个 skill：https://github.com/KKKKhazix/khazix-skills/tree/main/agent-cast</code></pre>，它会自己 clone 到对应目录。",
     "手动装：整个目录放进 <pre><code>~/.claude/skills/</code></pre> 或 <pre><code>~/.agents/skills/</code></pre>，别只拷 SKILL.md，配套脚本和参考资料要一起。",
     "整包安装用插件市场：<pre><code>/plugin marketplace add KKKKhazix/khazix-skills</code></pre> 后安装，之后跟着版本自动更新。"],
    ["<strong>判断：</strong>昨天进榜今天还在，热度从 +178 涨到 +320，中文技能受众小但复访率高，这是语言带来的天然护城河。",
     "<strong>判断：</strong>七个技能里三个是给自己用的工具（清磁盘、写稿、查资讯），个人作者最真实的产品路径是先把日子过顺，再开源。",
     "<strong>判断：</strong>挂靠 agentskills.io 标准等于借整个生态分发，标准一旦统一，技能作者的分发成本趋近于零，竞争回到内容本身。"],
    ["agent-skill", "chinese", "writing", "workflow", "productivity"])

TOPIC = ("🔥 <strong>今日主题：愿意被验收的项目，热度掉得慢。</strong>"
         "今天两栏第一位都是安全审计：Cloudflare 的安全审计技能第 9 次上榜、+1,416★，ARTEX 首登就 +1,090★，"
         "它们卖的是能复现的结论和公开的成本（17 到 51 美元一次）。"
         "另一边，ponytail 用 39 个任务的 benchmark 证明代码少 53%、风险逻辑带测试的比例反而到 98%；"
         "hindsight 靠第三方复现的 LongMemEval 成绩第三次上榜；context-mode 直接把「省了 99.4% 的字节」写进 README。"
         "相比之下，靠能力清单说话的项目热度在退：hermes-agent 27 万★ 今天只涨 342★。"
         "判断：这轮 agent 竞争已经从「谁能做」挪到「谁敢被验收」，公开方法、公开成本、公开局限的项目才留得住。")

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
assert len(data["days"]) == 111, len(data["days"])

with open(DATA, "w", encoding="utf-8") as fh:
    json.dump(data, fh, ensure_ascii=False, indent=2)

print("写入完成：%s，%d 个项目，总天数 %d" % (TODAY, len(P), len(data["days"])))
for p in P:
    print("  %2d. %-6s %-38s +%-6s %9s★ count=%d" % (
        p["rank"], p["badge"], p["fullName"], p["starsToday"], p["stars"], p["count"]))
