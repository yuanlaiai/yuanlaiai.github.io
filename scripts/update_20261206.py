#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-06 榜单更新（gap=2 平铺日：全部新面孔，14 条）"""
import json
from datetime import datetime

DATA = "/Users/xuefei/ai_project/yuanlaiai/yuanlaiai.github.io/data.json"
TODAY = "2026-12-06"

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
add("VoltAgent", "awesome-design-md", "Markdown", "134,809", "14,831", "1,600",
    "🔥 当天最高 +1,600★ —— 13.5 万★，第 2 次上榜。134 个知名网站的 DESIGN.md，拷进项目让 agent 照着生成同款界面。",
    ["<strong>AI 生成的 UI 一眼假：</strong>配色、间距、圆角每页都不一样，拼起来不像一个产品。",
     "<strong>设计系统交付太重：</strong>Figma 导出、JSON schema、专用工具链，agent 读不进去。",
     "<strong>口径靠嘴说：</strong>每次都要在 prompt 里重述一遍品牌规范，改一处忘一处。"],
    ["把某个品牌的 DESIGN.md 拷进仓库根目录。",
     "对 agent 说：帮我把首页做成这个风格，它会按文档里的 token 与规则生成。",
     "自己写一份也行，纯 Markdown，不需要任何工具。"],
    ["<strong>判断：</strong>一个纯 Markdown 仓库拿到 13.5 万★，说明设计规范的载体正在从工具降到文本。",
     "<strong>判断：</strong>它赢在「agent 能读」这条硬指标，Figma 那套是给人看的，不是给模型看的。",
     "<strong>判断：</strong>134 个品牌的规范被公开拆解，这对设计外包是降维打击，也是对品牌一致性的新风险。"],
    ["design-system", "markdown", "agent-skills", "ui", "frontend"])

add("mattpocock", "skills", "Shell", "340,485", "28,891", "1,125",
    "🔥 第 15 次上榜 —— +1,125★，34 万★。真实工程里用出来的技能包，从作者自己的 .agents 目录直接抄出来，支持插件方式安装。",
    ["<strong>技能越攒越乱：</strong>每个人一套 prompt，团队里没人知道哪条还生效。",
     "<strong>安装方式不统一：</strong>Claude Code 用插件市场，Codex 用另一个命令，Copilot 还要改 settings。",
     "<strong>写得出用不上：</strong>技能文档写得漂亮，实战里 agent 根本不触发。"],
    ["Claude Code：<pre><code>claude plugin install mattpocock-skills@claude-plugins-official</code></pre>",
     "Codex：<pre><code>codex plugin marketplace add mattpocock/skills</code></pre> 再 add。",
     "每个客户端只装一种方式，两种都装会让每个技能出现两次。"],
    ["<strong>判断：</strong>15 次上榜、34 万★，靠的是「真实工程目录」这个可信度，不是功能清单。",
     "<strong>判断：</strong>README 专门提醒别重复安装，这类细节是长期维护才写得出来的，抄不出来。",
     "<strong>判断：</strong>技能包的竞争已经进入第二阶段：谁的内容被别家客户端原生收录，谁就赢。"],
    ["agent-skills", "typescript", "workflow", "claude-code", "plugins"])

add("thesysdev", "openui", "TypeScript", "18,213", "1,338", "964",
    "🔥 让模型直接吐界面 —— +964★，1.8 万★，首登。生成式 UI 的开放标准：自研 OpenUI Lang 比 JSON 省最多 67% token，边流边渲染。",
    ["<strong>模型输出的界面碎成文本：</strong>让它画个表单，回来一段 JSON，前端还得自己拼。",
     "<strong>token 全花在括号上：</strong>结构化 UI 用 JSON 描述，一半预算浪费在语法。",
     "<strong>各家私有的生成式 UI：</strong>Vercel、CopilotKit 各一套，换个框架就重写。"],
    ["<pre><code>npm i @openui/core</code></pre>，React/Vue/Svelte/Angular 各有官方 runtime。",
     "先用组件库生成 prompt 指令，模型按 OpenUI Lang 输出，前端流式渲染。",
     "Playground 里可以直接试：openui.com/playground。"],
    ["<strong>判断：</strong>把「生成式 UI」做成开放语言而不是某家 SDK，抢的是标准位，和 MCP 当年一个套路。",
     "<strong>判断：</strong>省 67% token 这个卖点很硬：界面越复杂，语法开销越贵，模型输出预算就是产品体验。",
     "<strong>判断：</strong>README 特意声明没有官方代币，说明蹭名字的已经出现了，热度是真的。"],
    ["generative-ui", "streaming", "open-standard", "react", "llm"])

add("Niko1221", "Strata", "C++", "51,996", "6,023", "804",
    "🔥 一键把大模型装到自己电脑 —— +804★，5.2 万★，首登。Qwen4-35B-A3B 这类模型点一下就装，N 卡、AMD、Intel Arc、Apple 芯片都支持。",
    ["<strong>本地部署卡在第一步：</strong>量化档位、显存估算、驱动版本，装一晚上还在报错。",
     "<strong>硬件挑软件：</strong>教程默认你有 N 卡，AMD 和 Intel 用户被晾在一边。",
     "<strong>装完接不上工具：</strong>模型跑起来了，Claude Code、Codex 不知道怎么指过去。"],
    ["从 releases 下对应平台的安装包，选模型和量化档位。",
     "硬件表写得很细：RTX 20/30/40/50、RX 7700/9000 系、Intel Arc（Linux）、M1 以上、DGX Spark。",
     "装完在 Claude Code、Codex CLI、OpenCode、Hermes Agent 等客户端里指向本地端点。"],
    ["<strong>判断：</strong>它把「本地跑模型」从极客爱好变成安装包，这一步的门槛降低比模型升级更影响普及。",
     "<strong>判断：</strong>支持 Strix Halo 和 DGX Spark 说明作者盯着新硬件，这类项目的竞争力在适配速度。",
     "<strong>判断：</strong>模型推荐表里同时列了 Unsloth 和 ISTA-DASLab，社区自发的量化生态正在成为事实标准。"],
    ["local-llm", "quantization", "consumer-hardware", "installer", "gguf"])

add("debpalash", "VoiceStudio", "Python", "123,535", "13,841", "756",
    "🔥 本地版 ElevenLabs —— +756★，12.4 万★，第 6 次上榜。克隆、设计、配音、听写、转录、旁白，646 种语言，笔记本到手机都能跑。",
    ["<strong>语音合成按字收费：</strong>长视频配音的成本比剪辑还高。",
     "<strong>素材必须上传：</strong>访谈、内部培训的音频交到云端，合规先卡住。",
     "<strong>音色不可控：</strong>想要自己的声音，得等平台排队训练。"],
    ["从 releases 下桌面版或装 Python 包，模型下载到本地。",
     "录音 30 秒做克隆，或直接用设计器调音色参数。",
     "批量处理用 CLI，把长音频切段后并行转录与配音。"],
    ["<strong>判断：</strong>12.4 万★ 说明「本地 + 多语言」这个组合在创作者市场是刚需，不是技术炫技。",
     "<strong>判断：</strong>646 种语言这个数字在中文场景仍有短板，实际可用度要按语言分开看。",
     "<strong>判断：</strong>它同时开了免费本地版和云端 Pro，开源项目走双轨是这两年的常规打法。"],
    ["tts", "voice-clone", "local-first", "multilingual", "audio"])

add("nextlevelbuilder", "ui-ux-pro-max-skill", "Python", "159,424", "16,786", "558",
    "🔥 15.9 万★的设计技能 —— +558★，首登。v2.0 加了设计系统生成器：给项目需求，几秒钟出一套完整规范（版式、字体、配色、组件）。",
    ["<strong>审美靠运气：</strong>同一个 agent，今天出的页面像作品集，明天像模板站。",
     "<strong>设计系统从零搭：</strong>字体阶梯、间距比例、颜色语义，没人有空从头定义。",
     "<strong>技能不可复用：</strong>好用的设计 prompt 留在对话里，换个项目就没了。"],
    ["把技能装进 Claude Code / Cursor 等支持 Agent Skills 的客户端。",
     "描述项目：给一家水疗品牌做官网，它会给出推荐的设计系统与版式模式。",
     "按输出的 token 表落地，再让 agent 按这套规范生成页面。"],
    ["<strong>判断：</strong>15.9 万★ 里有一部分是「好看」本身的价值，设计类技能第一次卖到工程类技能的量级。",
     "<strong>判断：</strong>把设计决策输出成可复用的 token，是从「生成页面」走向「生成规范」的关键一步。",
     "<strong>判断：</strong>13 种语言的 README 说明它在做全球分发，不是只服务英文开发者。"],
    ["design", "agent-skills", "design-system", "ui", "tokens"])

add("andrewyng", "openworker", "Python", "20,816", "3,026", "423",
    "🔥 吴恩达做的桌面 AI 同事 —— +423★，2.08 万★，首登。一个桌面应用加一套 Harness SDK，自带模型 key 或用 Ollama 本地跑，每个动作能不能执行由你批。",
    ["<strong>agent 权限全开太危险：</strong>读文件、发邮件、改仓库，一股脑授权出去没人敢用。",
     "<strong>工作流散在聊天窗口：</strong>研究、写作、review 代码，每次都要重新交代背景。",
     "<strong>自建 agent 应用太重：</strong>想做个垂直场景的 agent，得自己啃框架和沙箱。"],
    ["下载 OpenWorker 桌面版，配自己的模型 key 或本地 Ollama。",
     "按任务给权限：哪些工具能碰，哪些动作需要你点确认。",
     "要自己做产品，用 Harness SDK 搭，命令可以跑在 NVIDIA OpenShell 沙箱里。"],
    ["<strong>判断：</strong>「权限与审批」被放到产品第一屏，说明 agent 落地卡在信任而不是能力。",
     "<strong>判断：</strong>同时给桌面应用和 SDK，是吴恩达一贯的教学习惯：先让你用起来，再让你改。",
     "<strong>判断：</strong>2 万★ 对首登项目不算爆发，但这类基础设施的曲线通常在后半年抬头。"],
    ["desktop-agent", "sdk", "permissions", "local-llm", "harness"])

add("Alishahryar1", "free-claude-code", "Python", "77,280", "12,090", "397",
    "🔥 把编码客户端接到任意模型 —— +397★，7.7 万★，第 4 次上榜。12 个 harness（Claude Code、Codex、OpenCode 等）统一路由到任何 provider，AGPL 开源。",
    ["<strong>订阅绑死客户端：</strong>买了哪家的套餐，就只能用哪家的工具。",
     "<strong>换模型要改配置：</strong>每家 SDK 的鉴权、base URL、参数都不一样。",
     "<strong>成本不可控：</strong>同一个任务用贵模型还是便宜模型，只能靠人试。"],
    ["按 README 选 provider，填对应的 key。",
     "把客户端指向本地代理端点，Claude Code、Codex、Pi、OpenCode 都能接。",
     "也能直接用它的 API 或从手机访问，会话与日志由它统一记录。"],
    ["<strong>判断：</strong>它解决的不是技术问题，是商业锁定问题：客户端和模型解耦，议价权回到用户手里。",
     "<strong>判断：</strong>README 主动声明与 Anthropic 无关，这类项目长期在灰色地带，合规风险要自己评估。",
     "<strong>判断：</strong>AGPL v3 是把双刃剑：挡住了商业白嫖，也挡住了企业内嵌。"],
    ["proxy", "model-routing", "claude-code", "agpl", "cost"])

add("ayghri", "i-have-adhd", "Python", "64,668", "3,805", "349",
    "🔥 让 agent 别埋答案 —— +349★，6.5 万★，第 4 次上榜。一个技能，强制先给结论、再给编号步骤，把长篇铺垫砍掉。",
    ["<strong>回答绕三十行才到重点：</strong>你要的是一个改法，它先讲背景。",
     "<strong>格式不可控：</strong>每次让它简短，下次又变回小作文。",
     "<strong>关键步骤被淹没：</strong>真正要执行的命令夹在解释中间，复制都费劲。"],
    ["在 CLI 里说：安装 i-have-adhd 技能，按仓库 AGENTS.md 的说明来。",
     "装好后它按「行动优先、步骤编号」改写输出。",
     "不喜欢就删技能文件，零配置、零依赖。"],
    ["<strong>判断：</strong>6.5 万★ 买的不是功能，是「少废话」这一个反 AI 味的诉求。",
     "<strong>判断：</strong>它反过来说明一个事实：模型输出的默认风格，正在成为工程效率的一部分。",
     "<strong>判断：</strong>这类极小的行为技能能反复上榜，说明提示词层的红利还没吃完。"],
    ["agent-skills", "output-format", "productivity", "prompting", "ux"])

add("ChromeDevTools", "chrome-devtools-mcp", "TypeScript", "60,981", "5,042", "345",
    "🔥 把 Chrome 调试器交给 agent —— +345★，6.1 万★，第 3 次上榜。性能 trace、网络请求、截图、带源码映射的控制台堆栈，一次全给。",
    ["<strong>前端 bug 靠截图猜：</strong>agent 拿到一张图，看不出是布局还是请求慢了。",
     "<strong>性能问题无从下手：</strong>要它优化首屏，它连 trace 都没有。",
     "<strong>自动化一碰就碎：</strong>写死的等待时间，改个页面就全崩。"],
    ["<pre><code>npx chrome-devtools-mcp@latest</code></pre> 加进任意 MCP 客户端配置。",
     "也可以当 CLI 用，直接录制 trace、抓网络请求。",
     "基于 puppeteer，动作会等结果，不用手写 sleep。"],
    ["<strong>判断：</strong>官方出手做 MCP server，意味着「agent 能调试」被当成浏览器的基础能力，不是插件。",
     "<strong>判断：</strong>能拿 trace 和源码映射，才让 agent 的性能建议有依据，否则都是猜。",
     "<strong>判断：</strong>README 明确警告它会把浏览器内容暴露给客户端，接入前先想清楚数据边界。"],
    ["mcp", "chrome-devtools", "debugging", "performance", "automation"])

add("karpathy", "autoresearch", "Python", "101,415", "13,883", "277",
    "🔥 让 agent 通宵做研究 —— +277★，10.1 万★，首登。给 agent 一个小型真实训练环境：改代码、训 5 分钟、看指标、保留或丢弃，循环一整夜。",
    ["<strong>研究时间被切碎：</strong>调一次超参、跑一次训练、看一眼曲线，一天就没了。",
     "<strong>实验记录靠人写：</strong>哪次改动带来了提升，事后全靠回忆。",
     "<strong>agent 缺真实环境：</strong>能写代码的 agent 很多，能跑实验的很少。"],
    ["<pre><code>git clone https://github.com/karpathy/autoresearch</code></pre>，装依赖、下数据。",
     "不写 Python，改写 program.md 来定义你的「自主研究组织」。",
     "睡前启动，早上读实验日志，挑出真正有效的改动。"],
    ["<strong>判断：</strong>「你编程 program.md 而不是编程 Python」，是把研究员的角色从执行挪到设计。",
     "<strong>判断：</strong>单卡 nanochat 这个规模是刻意的：实验能以分钟为单位迭代，才有自动化价值。",
     "<strong>判断：</strong>README 开头那段关于第 10205 代代码的玩笑，本身就是对这套循环的提醒。"],
    ["autonomous-agents", "research", "training", "single-gpu", "nanochat"])

add("cursor", "plugins", "TypeScript", "21,896", "2,757", "274",
    "🔥 Cursor 把 IDE 做成应用商店 —— +274★，2.19 万★，第 8 次上榜。Google 全家桶、Salesforce、GitHub、Playwright、X 都是带 manifest 的插件。",
    ["<strong>集成靠自己搓：</strong>接内部工具时每个团队各写一套胶水，不管版本，彼此不兼容。",
     "<strong>权限边界说不清：</strong>SaaS 授权散在各处脚本里，审计时讲不明白 agent 能碰什么。",
     "<strong>复用只能复制粘贴：</strong>没有可安装、可升级的分发单元。"],
    ["<pre><code>git clone https://github.com/cursor/plugins</code></pre> 每个目录自带 <pre><code>.cursor-plugin/plugin.json</code></pre>。",
     "从插件市场直接安装 third_party 下的 github、playwright、salesforce、google-sheets。",
     "照 create-plugin 脚手架写自己的集成，用 agent-compatibility 校验跨客户端兼容性。"],
    ["<strong>判断：</strong>8 次上榜说明插件分发这条路线已经稳定，剩下的比赛是谁家的 SaaS 先被接进去。",
     "<strong>判断：</strong>manifest 比裸 MCP server 多出版本、作者、市场三件套，集成层竞争正从协议转向应用商店。",
     "<strong>判断：</strong>thermos 这类审查插件已经插手 code review，插件规范迟早要补安全边界。"],
    ["cursor", "plugins", "ai-ide", "mcp", "integrations"])

add("unslothai", "unsloth", "Python", "81,213", "7,675", "181",
    "🔥 本地训练与运行 LLM —— +181★，8.1 万★，第 4 次上榜。桌面版三平台直接装，微调、推理、扩散模型一个界面管完。",
    ["<strong>微调门槛高：</strong>显存算不准、参数看不懂，跑一次 OOM 一晚上没了。",
     "<strong>工具链割裂：</strong>训练一套、量化一套、推理再一套，脚本互相不认。",
     "<strong>云端训练贵：</strong>试错成本按小时计费，调参像在烧钱。"],
    ["从 GitHub releases 下 Windows/macOS/Linux 桌面版。",
     "选模型与数据集，按显存自动挑 LoRA 参数。",
     "训完直接在同一个界面里量化、导出、本地对话。"],
    ["<strong>判断：</strong>4 次上榜、日增不高但稳定，说明它的用户是长期在用而不是尝鲜。",
     "<strong>判断：</strong>把 LoRA、量化、推理塞进一个桌面应用，是把研究工具做成消费软件的那条路。",
     "<strong>判断：</strong>它同时被别的本地模型项目推荐为量化来源，生态位比星标数更值钱。"],
    ["fine-tuning", "lora", "local-llm", "desktop", "quantization"])

add("ggml-org", "llama.cpp", "C++", "137,638", "26,676", "173",
    "🔥 13.8 万★的老底座首次进榜 —— +173★，首登。纯 C/C++ 的 LLM 推理，量化格式 GGUF 就是它推起来的，如今几乎所有本地模型都从它起步。",
    ["<strong>推理引擎绑定显卡：</strong>换一台没有独显的机器，模型就跑不动。",
     "<strong>量化格式各搞一套：</strong>同一份权重在不同引擎里要转来转去。",
     "<strong>成本不可预测：</strong>云端按 token 计费，本地又不知道要多少内存。"],
    ["<pre><code>brew install llama.cpp</code></pre> 或从 releases 下预编译包。",
     "拉一个 GGUF 模型，<pre><code>llama-cli -m model.gguf -p \"你好\"</code></pre> 直接跑。",
     "要服务化就用 llama-server，暴露 OpenAI 兼容接口给客户端。"],
    ["<strong>判断：</strong>发布四年多才第一次进日榜，说明本地推理的受众到今天才够大。",
     "<strong>判断：</strong>GGUF 成了事实标准，这个位置比任何单点功能都难被替代。",
     "<strong>判断：</strong>它和 Strata、unsloth 同一天在榜，本地这条线正在从工具变成基础设施。"],
    ["llm-inference", "gguf", "quantization", "cpp", "local"])

TOPIC = ("🔥 <strong>今日主题：热度从「模型更强」转到「模型装在哪、界面怎么长出来」。</strong>"
         "Strata 一键装 Qwen4-35B，VoiceStudio 本地跑 646 语言的语音，unsloth 桌面版管训练和量化，连四年没进过日榜的 llama.cpp 都上来了——本地推理这条线今天占了四个坑位。"
         "另一半热度在交互层：openui 想把「模型吐界面」变成开放语言（比 JSON 省 67% token），chrome-devtools-mcp 把调试器交给 agent，i-have-adhd 只做一件事——让 agent 先说答案。"
         "判断：接下来一年真正拉开差距的不是谁的模型分高，而是谁的本地栈更省事、谁的界面生成更标准。")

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
assert len(data["days"]) == 108, len(data["days"])

with open(DATA, "w", encoding="utf-8") as fh:
    json.dump(data, fh, ensure_ascii=False, indent=2)

print("gap=%d 写入完成：%s，%d 个项目，总天数 %d" % (gap, TODAY, len(P), len(data["days"])))
for p in P:
    print("  %2d. %-40s %-6s +%-6s %9s★ count=%d" % (
        p["rank"], p["fullName"], p["badge"], p["starsToday"], p["stars"], p["count"]))
