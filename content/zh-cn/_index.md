+++
title = "OmAgents"
description = "OmAgents 为 OpenCode、Codex、DeepSeek Harness 与 Pi 扩展 31 个 skills、MCP 集成、持久后台任务、循环工程、自适应 Deep Research 与共享 LSP。"
template = "index.html"
[extra]
body_class = "homepage"
sectionid = "homepage"

[extra.hero]
eyebrow = "开源多宿主 agent 工具包"
subtitle = "面向 OpenCode、Codex、DeepSeek Harness 与 Pi 的 31 个 skills、MCP、持久后台任务与 Deep Research"
description = "OmAgents 是 MIT 许可的工具包，为四个 agent 宿主扩展能力，同时不替换它们原生的工具、subagents 或交互界面。共享 Core 包统一 skills、MCP 解析、Job Board 状态、研究与 Python 工具链。"
primary_button_text = "安装"
primary_button_url = "/topics/zh-cn-install/"
secondary_button_text = "宿主与支持矩阵"
secondary_button_url = "/topics/zh-cn-hosts/"
tertiary_button_text = "查看文档"
tertiary_button_url = "/topics/zh-cn/"
badges = [
  "MIT",
  "31 个 skills",
  "4 个原生宿主",
  "持久 Job Board",
  "MCP + Search Proxy",
  "Deep Research",
  "共享 LSP",
]

[extra.quickstart]
eyebrow = "快速开始"
title = "为你的宿主安装 OmAgents"
note = "请选择与宿主匹配的软件包。所有安装器都不接受宿主位置参数；@omagents/core 会作为依赖自动安装。"
command = '''# OpenCode
npx @omagents/omagents

# Codex
npx @omagents/omagents-codex

# DeepSeek Harness
dsh plugin --profile web add @omagents/omagents-dsh

# Pi
npx @omagents/omagents-pi'''
endpoint_note = "Node.js ^24.22.3 || >=26.13.1（DSH）· Python 驱动的 skills 需要 PATH 中有 Python 3.11+"
link_text = "安装指南"
link_url = "/topics/zh-cn-install/"

[extra.release]
title = "最新版本"
heading = "OmAgents 的新特性"
description = "五个软件包统一版本并一起发布。宿主隔离、类型化 Job Board 结果、共享 LSP 与自适应 Deep Research 都已记录在当前指南中。"
link_text = "查看版本发布"
link_url = "https://github.com/omagents/omagents/releases"

[[extra.release_cards]]
eyebrow = "Skills 与 MCP"
title = "31 个 skills 与共享 MCP 目录"
description = "16 个 OmAgents skills 加 15 个固定版本的 Superpowers skills，原生目录按需加载，并内置 Search Proxy 以及本地和远程 MCP servers。"
link_text = "Skills 与路由"
link_url = "/topics/zh-cn-skills/"

[[extra.release_cards]]
eyebrow = "后台工作"
title = "基于原生生命周期的持久 Job Board"
description = "OpenCode、DSH 和 Pi 保留宿主原生 subagents，同时加入受限 artifacts、诚实的取消语义、类型化结果和重启核对。"
link_text = "后台任务与 Job Board"
link_url = "/topics/zh-cn-parallel-jobs/"

[[extra.release_cards]]
eyebrow = "研究与智能"
title = "自适应 Deep Research 与共享 LSP"
description = "有硬性预算的研究模式、lease 安全派发、确定性证据审计，以及一个先预览后应用的共享 LSP 引擎（仅 Linux 支持安全变更）。"
link_text = "Deep Research"
link_url = "/topics/zh-cn-deep-research/"

[extra.capabilities_intro]
eyebrow = "核心能力"
title = "为真实 agent 工作提供基础设施"
description = "OmAgents 不定义方法论，而是为每个宿主提供相同的确定性基础能力。"

[[extra.capabilities]]
eyebrow = "Skills"
title = "31 个语言中立的 skills"
description = "OmAgents 与 Superpowers skills 在全部四个宿主（含 OpenCode 1.x 与 2.x）上共享同一目录，保留紧凑引导路由并按需加载完整正文。"
highlights = ["16 个 OmAgents + 15 个 Superpowers", "语言中立路由"]
icon = "skills"
link_text = "阅读 Skills 指南"
link_url = "/topics/zh-cn-skills/"

[[extra.capabilities]]
eyebrow = "宿主"
title = "OpenCode、Codex、DSH 与 Pi"
description = "每个软件包都针对对应宿主适配：OpenCode 双 V1/V2 入口、Codex 安装器、类型化 DSH Host 与 Web Client，以及真实的 Pi 扩展。"
highlights = ["保留原生界面", "统一版本 Core"]
icon = "hosts"
link_text = "对比宿主"
link_url = "/topics/zh-cn-hosts/"

[[extra.capabilities]]
eyebrow = "并行执行"
title = "可检查的后台任务"
description = "宿主原生 subagents 驱动受限 Job Board，支持取消准入、类型化多任务结果、有界 artifact 读取和重启恢复。"
highlights = ["/ps、parallel_status、cancel_task", "类型化结果 + 64 KiB 读取"]
icon = "jobs"
link_text = "Job Board 指南"
link_url = "/topics/zh-cn-parallel-jobs/"

[[extra.capabilities]]
eyebrow = "研究"
title = "Deep Research 与代码智能"
description = "带硬性预算与 Jinja2 报告的自适应研究模式，以及提供诊断、导航和先预览后应用编辑的共享 LSP 工具。"
highlights = ["证据支撑的研究", "先预览后应用的 LSP 编辑"]
icon = "research"
link_text = "Deep Research 指南"
link_url = "/topics/zh-cn-deep-research/"

[extra.why_intro]
eyebrow = "为什么选择 OmAgents"
title = "不引入第二套 agent loop 的能力扩展"
description = "默认尊重原生，在关键之处保持确定性，并让常驻提示词保持精简。"

[[extra.why]]
title = "默认尊重原生"
description = "宿主工具、subagents 与界面仍由宿主掌控。OmAgents 增加状态、skills、MCP 和护栏，但不增加第二套 agent loop、第二个 router 或强制方法论。"

[[extra.why]]
title = "关键之处保持确定性"
description = "代码负责状态、预算、租约、验证、类型化结果和 fail-closed 检查；模型负责语义、叙述和审查质量判断。"

[[extra.why]]
title = "能力扩展，不让提示词膨胀"
description = "紧凑的引导路由与 Board/状态上下文保持精简。完整 skills 与大型 MCP schemas 按需加载，每轮内容也不会破坏已缓存的历史前缀。"

[extra.hosts_runtime]
eyebrow = "运行时"
title = "一个 Core，四个明确的宿主集成"
description = "宿主软件包只依赖统一版本的 Core 包，互不依赖。选择你正在使用的宿主，保留其原生工作流。"

[[extra.hosts_runtime_cards]]
title = "OpenCode"
description = "双 V1/V2 plugin 入口、原生后台 task 与 subagent 拦截、/ps、Board 工具和自仓库去重守卫。OpenCode 1.x 支持冻结至 2027-05-01。"

[[extra.hosts_runtime_cards]]
title = "Codex"
description = "独立安装器生成 skills、MCP 配置、hooks 及可选的 LSP server 副本。Codex 原生 subagents 保持不变。"

[[extra.hosts_runtime_cards]]
title = "DeepSeek Harness"
description = "类型化 Host 与原生 React Web Client：进程内 Board、经授权的 Remote watch 流、按需 MCP 加载、惰性原生 skill providers 和 /ps。"

[[extra.hosts_runtime_cards]]
title = "Pi"
description = "真实 pi 子会话、按 parent Session 持久化的 Board、subagent_log、wait_for_jobs join、wake-on-idle、静默启动，以及可选的文件历史。"

[extra.hosts_runtime_cta]
title = "从对应宿主的安装器开始"
description = "阅读安装指南，了解准确命令、版本要求与更新行为。"
primary_text = "安装指南"
primary_url = "/topics/zh-cn-install/"
secondary_text = "宿主支持矩阵"
secondary_url = "/topics/zh-cn-hosts/"

[extra.documentation]
eyebrow = "文档"
title = "覆盖所有宿主的操作指南"
description = "指南覆盖安装、宿主差异、核心能力、研究、LSP、Python、安全与发布检查。"

[[extra.documentation_cards]]
title = "文档"
description = "浏览全部主题：安装、宿主、skills、MCP、并行任务、循环工程、Deep Research、LSP、Python、安全与开发。"
button_text = "按主题浏览文档"
button_url = "/topics/zh-cn/"

[[extra.documentation_cards]]
title = "宿主与安装"
description = "为 OpenCode、Codex、DeepSeek Harness 或 Pi 选择正确的软件包，并了解每个集成安装了什么。"
button_text = "安装指南"
button_url = "/topics/zh-cn-install/"

[[extra.documentation_cards]]
title = "Job Board 与 MCP"
description = "检查后台任务、安全取消、读取受限 artifacts，并了解内置 MCP 目录与 Search Proxy 回退机制。"
button_text = "后台任务"
button_url = "/topics/zh-cn-parallel-jobs/"

[[extra.documentation_cards]]
title = "安全与开发"
description = "查看信任边界、仅限 Linux 的安全读取与变更能力，以及发布使用的离线验证门禁。"
button_text = "安全指南"
button_url = "/topics/zh-cn-security/"

[extra.cta]
title = "准备扩展你的宿主了吗？"
description = "安装 OpenCode、Codex、DeepSeek Harness 或 Pi 软件包，然后浏览文档与 GitHub 源码。"
primary_text = "安装指南"
primary_url = "/topics/zh-cn-install/"
secondary_text = "在 GitHub 上查看"
secondary_url = "https://github.com/omagents/omagents"
+++
