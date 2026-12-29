+++
title = "OmAgents"
description = "OmAgents 为四个 Agent 宿主扩展 31 个 skills、MCP、后台任务与 Deep Research；Steward 是自托管多仓库维护 Agent——已实现 MVP · 未发布。"
template = "index.html"
[extra]
body_class = "homepage"
sectionid = "homepage"

[extra.hero]
eyebrow = "OMAGENTS 项目 · 开放 Agent 基础设施"
title = "让 Agent 走出对话框。"
subtitle = "为 Agent 扩展能力，让仓库持续向前。"
description = "OmAgents 为你的 Agent 宿主扩展持久 skills、MCP、后台任务、研究与代码智能。Steward 是面向显式允许仓库、已实现但未发布的 MVP 维护 Agent。"
primary_text = "安装 OmAgents"
primary_url = "/topics/zh-cn-install/"
secondary_text = "探索 Steward"
secondary_url = "/topics/zh-cn-steward/"
tablist_label = "选择产品"

[extra.projects]
title = "两个项目，同一工程方向。"
description = "扩展你正在使用的 Agent，或评估为你的仓库实现的维护运行时。"

[extra.omagents]
name = "OmAgents"
status = "已发布"
kicker = "01 / 能力层"
title = "一个工具包，四个原生 Agent 宿主，一致的能力体验，更少重复配置。"
description = "OmAgents 是 MIT 许可的工具包，为 OpenCode、Codex、DeepSeek Harness 和 Pi 扩展能力，同时保留各宿主原生的工具、subagents 与交互界面。统一版本的 Core 让 31 个 skills、MCP 解析、Deep Research、Python 工具链和共享 LSP 在四个宿主间保持一致；Job Board 状态与恢复语义按宿主区分。只需安装当前宿主对应的软件包，@omagents/core 会作为依赖自动安装，无需单独配置另一套插件体系。"
hosts = ["OpenCode", "Codex", "DeepSeek Harness", "Pi"]
capabilities = ["31 个 skills", "MCP", "宿主原生任务", "Deep Research", "共享 LSP"]
quickstart_eyebrow = "快速开始"
quickstart_kind = "安装"
quickstart_title = "为你的宿主安装 OmAgents"
quickstart_note = "请选择与宿主匹配的软件包。所有安装器都不接受宿主位置参数；@omagents/core 会作为依赖自动安装。"
quickstart_command = '''# OpenCode
npx @omagents/omagents

# Codex
npx @omagents/omagents-codex

# DeepSeek Harness
dsh plugin --profile web add @omagents/omagents-dsh

# Pi
npx @omagents/omagents-pi'''
quickstart_endpoint_note = "Node.js ^24.22.3 || >=26.13.1（DSH）· Python 驱动的 skills 需要 PATH 中有 Python 3.11+"
quickstart_link_text = "安装指南"
quickstart_link_url = "/topics/zh-cn-install/"
docs_link_text = "文档"
docs_link_url = "/topics/zh-cn/"
install_link_text = "安装 OmAgents"
install_link_url = "/topics/zh-cn-install/"
hosts_link_text = "宿主与支持矩阵"
hosts_link_url = "/topics/zh-cn-hosts/"
releases_link_text = "版本发布"
releases_link_url = "https://github.com/omagents/omagents/releases"
repository_link_text = "OmAgents GitHub 仓库"
repository_link_url = "https://github.com/omagents/omagents"
version = "0.31.0"

[extra.steward]
name = "Steward"
status = "已实现 MVP · 未发布"
badges = ["已实现 MVP · 未发布", "自托管", "Podman 沙箱", "GitHub / Gitea / GitLab", "Draft PR/MR", "人工评审"]
kicker = "02 / 维护层"
title = "让仓库持续向前，并让每一次变更都始终经过沙箱验证、可信发布与人工审批。"
description = "Steward 是自托管、单机的维护 Agent，已为 GitHub、Gitea 与 GitLab 实现未发布的 MVP 运行时。沙箱化 Pi worker 与可信 daemon Publisher 支持授权 Issue 工作、Draft PR/MR、可信评审、有界原生 CI 响应和可选依赖更新兼容性评审。请从仅调用 API 的 observe 模式开始；生产 draft-pr 写入仍需 real-Podman、对抗性验收与 openstor go/no-go 清单，Steward 不运行仓库 CI，也不 approve、merge 或直接推送默认分支。"
status_note = "MVP 运行时、CLI 与离线测试已实现；尚未发布，也尚未通过 pilot。生产 draft-pr 写入仍需 real-Podman、对抗性验收与 openstor go/no-go 清单。"
quickstart_eyebrow = "交付镜像 · DOCKER COMPOSE"
quickstart_status = "尚未通过 pilot"
quickstart_title = "用 docker compose 运行 Steward"
quickstart_note = "同一个镜像同时运行 daemon 与其沙箱 worker。准备 steward.yaml（可从 config/steward.example.yaml 起步）和 .env（存放配置中以 env:NAME 引用的密钥），然后用 doctor 验证。"
quickstart_command = '''# 1. Get the delivery image and the compose file
docker pull ghcr.io/omagents/steward:canary
curl -fsSL -o docker-compose.yaml \
  https://raw.githubusercontent.com/omagents/steward/main/deploy/compose/docker-compose.yaml
curl -fsSL -o steward.yaml \
  https://raw.githubusercontent.com/omagents/steward/main/config/steward.example.yaml

# 2. In steward.yaml set agent.image to the image you pulled and fill in
#    providers/repos; secrets referenced as env:NAME go into .env
printf 'STEWARD_GITHUB_TOKEN=<your-token>
STEWARD_MODEL_API_KEY=<your-model-key>
' > .env

# 3. Migrate once, then start (compose has no init step; the Helm chart does)
docker compose -f docker-compose.yaml run --rm steward steward db migrate --config /etc/steward/steward.yaml
docker compose -f docker-compose.yaml up -d

# 4. Verify
docker compose -f docker-compose.yaml exec steward steward doctor --config /etc/steward/steward.yaml'''
quickstart_endpoint_note = "已实现 MVP · 未发布 · 尚未通过 pilot。daemon 容器以特权运行以支持嵌套 rootless Podman；worker 保持网络隔离。Helm chart 见教程。"
quickstart_link_text = "Steward 安装教程"
quickstart_link_url = "/topics/zh-cn-steward/"
providers = ["GitHub", "Gitea", "GitLab"]
workflow_summary = ["沙箱化 Pi worker", "可信 Publisher", "Draft PR/MR", "人工评审"]
overview_link_text = "查看 Steward 概览"
overview_link_url = "/topics/zh-cn-steward/"
design_link_text = "设计规格"
design_link_url = "https://github.com/omagents/steward/blob/main/docs/specs/2026-12-27-steward-design.md"
plan_link_text = "实施计划"
plan_link_url = "https://github.com/omagents/steward/blob/main/docs/plans/2026-12-27-steward-implementation.md"
runbooks_link_text = "Runbooks"
runbooks_link_url = "https://github.com/omagents/steward/tree/main/docs/runbooks"
repository_link_text = "Steward GitHub 仓库"
repository_link_url = "https://github.com/omagents/steward"

[extra.release]
title = "项目最新进展"
heading = "两款拳头产品，同一工程方向。"
description = "OmAgents 已发布可用。Steward 已实现未发布的 MVP，尚未通过 pilot。"
link_text = "查看版本发布"
link_url = "https://github.com/omagents/omagents/releases"

[[extra.release_cards]]
id = "omagents"
eyebrow = "OMAGENTS · 已发布"
title = "OmAgents 0.31.0"
description = "0.31.0 RC 新增 Deep Research 计划简报、一步完成证据写入的 helper 与 Pi 实时工具条，并保留 31 个 skills、MCP、宿主原生任务和共享 LSP。"
link_text = "OmAgents 版本发布"
link_url = "https://github.com/omagents/omagents/releases"

[[extra.release_cards]]
id = "steward"
eyebrow = "STEWARD · 已实现 MVP"
title = "已实现、未发布的 MVP 运行时"
description = "CLI、provider 适配器、沙箱化 Pi worker、可信 Publisher、存储与维护流程已实现；尚未通过 pilot，也未达到生产就绪。"
link_text = "查看实现状态"
link_url = "https://github.com/omagents/steward#status"

[[extra.release_cards]]
eyebrow = "共同方向"
title = "原生工具、可检查状态、人工权威。"
description = "两个独立代码库，坚持确定性护栏与真实工作流，而不是第二套 Agent Loop。"
link_text = "查看两个项目"
link_url = "https://github.com/omagents"

[extra.capabilities_intro]
eyebrow = "OMAGENTS · 已发布"
title = "为真实 Agent 工作提供基础设施"
description = "OmAgents 不定义方法论，而是为每个宿主提供相同的确定性基础能力。"

[[extra.capabilities]]
eyebrow = "Skills"
title = "31 个语言中立的 skills"
description = "31 个 skills 的目录在四个宿主间保持一致；OpenCode、DSH 与 Pi 提供紧凑引导路由和按需正文，Codex 则在安装时生成配置。"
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
description = "OpenCode、DSH 与 Pi 提供受限 Board，支持取消准入、类型化结果、有界 artifact 读取，以及进程内或 Session 日志恢复；Codex 保留原生 subagents。"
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

[extra.maintenance]
eyebrow = "STEWARD · 已实现 MVP"
title = "内置制动的维护闭环。"
description = "已实现的运行时让 worker 保持不可信、CI 留在 Git 平台、发布校验 fail-closed。自动化可以准备变更并将其转为待评审状态，但不能批准或合并。生产 rollout 仍需通过对抗性验收与 openstor pilot。"
workflow_label = "已实现工作流"

[[extra.steward_steps]]
title = "授权"
description = "经过验证的仓库写入者或维护者应用指定 label。运行时会在工作前重新检查授权与内容来源。"

[[extra.steward_steps]]
title = "在沙箱中工作"
description = "Pi RPC worker 在没有 SCM token、守护进程机密或真实模型凭证的环境中准备有界补丁。"

[[extra.steward_steps]]
title = "校验并发布 Draft"
description = "守护进程侧的 Publisher 执行最新校验，并创建或更新 Draft 变更请求。"

[[extra.steward_steps]]
title = "观察平台 CI"
description = "原生平台 CI 在外部执行。运行时读取结果与可用日志，并仅允许在同一分支上进行有界修复。"

[[extra.steward_steps]]
title = "人工评审与合并"
description = "最新检查全部通过且 ready 校验器接受后，变更才能转为待评审。批准与合并始终由人执行。"

[[extra.steward_safeguards]]
title = "不可信 worker，可信 Publisher"
description = "worker 只生成不可信补丁；只有守护进程侧的 Publisher 能在最新校验后推送或调用写入 API。"

[[extra.steward_safeguards]]
title = "平台 CI 保持外部化"
description = "GitHub Actions、GitLab CI 与 Gitea Actions 执行仓库 CI。Steward 不集成也不执行 CI。"

[[extra.steward_safeguards]]
title = "Fail-closed 发布校验"
description = "遇到不确定性、过期 head、无效 diff、日志缺失或扫描器不可用时，自动化停止而非猜测。"

[[extra.steward_safeguards]]
title = "仅 Draft，人工合并"
description = "Steward 从不批准或合并。只有检查与 ready 校验器通过后，变更请求才会离开 Draft 状态。"

[extra.shared_intro]
eyebrow = "共同工程原则"
title = "边界不同，纪律一致。"
description = "两个独立代码库，共同坚持原生工作流、可检查状态与确定性护栏。"

[[extra.shared_principles]]
title = "关键之处尊重原生"
description = "OmAgents 保留宿主工具与界面；Steward 使用 Pi 以及 Git 平台原生的变更请求和 CI 界面。"

[[extra.shared_principles]]
title = "状态始终可检查"
description = "OmAgents 暴露受限任务状态，持久化语义按宿主区分；Steward 使用 work-key 工单、幂等与恢复机制。"

[[extra.shared_principles]]
title = "确定性护栏"
description = "代码负责预算、校验与状态转换。面对不确定或未授权的 Steward 发布，系统停止而非猜测。"

[extra.ecosystem]
eyebrow = "生态系统"
title = "带上你的宿主，也带上你的 Git 平台。"
description = "OmAgents 已覆盖四个 Agent 宿主。Steward 已实现的 MVP 面向三个平台 API，采用显式的逐仓库允许列表与外部平台 CI。"
hosts_title = "已发布的宿主集成"
providers_title = "已实现的 Git 平台适配器 · 尚未通过 pilot"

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

[[extra.provider_cards]]
title = "GitHub"
description = "已实现 Draft PR、原生 Actions 检查与日志、可信评审和 fail-closed 发布；仍需验证目标环境。"

[[extra.provider_cards]]
title = "Gitea"
description = "已实现 WIP/Draft PR、原生状态检查、显式 WIP 前缀与平台感知校验。MVP 无法读取失败日志，因此不会盲目修复。"

[[extra.provider_cards]]
title = "GitLab"
description = "已实现 Draft MR、原生流水线、quick-action 中和与 fail-closed 发布；仍需验证目标环境。"

[extra.documentation]
eyebrow = "文档"
title = "选择你的下一层"
description = "从已发布的宿主集成开始，探索 Agent 能力面，或评估 Steward 已实现的 MVP 与部署边界。"

[[extra.documentation_cards]]
title = "OmAgents 文档"
description = "安装、宿主、skills、MCP、后台任务、Deep Research、LSP、Python 工具链、安全与开发。"
button_text = "浏览 OmAgents 文档"
button_url = "/topics/zh-cn/"

[[extra.documentation_cards]]
title = "Steward 文档"
description = "概览、实现状态、安全模型、设计与实施计划、部署和 provider E2E runbooks，以及源代码仓库。"
button_text = "探索 Steward"
button_url = "/topics/zh-cn-steward/"

[extra.cta]
title = "从你的工作现场开始。"
description = "扩展终端中的 Agent，评估为仓库实现的维护 MVP，或在 GitHub 上同时关注两个项目。"
primary_text = "安装 OmAgents"
primary_url = "/topics/zh-cn-install/"
secondary_text = "探索 Steward"
secondary_url = "/topics/zh-cn-steward/"
tertiary_text = "在 GitHub 上查看两个项目"
tertiary_url = "https://github.com/omagents"
+++
