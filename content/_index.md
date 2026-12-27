+++
title = "OmAgents"
description = "OmAgents extends OpenCode, Codex, DeepSeek Harness, and Pi with 31 skills, MCP integrations, durable background jobs, Loop Engineering, adaptive Deep Research, and shared LSP."
template = "index.html"
[extra]
body_class = "homepage"
sectionid = "homepage"

[extra.hero]
eyebrow = "Open source multi-host agent toolkit"
subtitle = "31 skills, MCP, durable background jobs, and Deep Research for OpenCode, Codex, DeepSeek Harness, and Pi"
description = "OmAgents is an MIT-licensed toolkit that extends four agent hosts without replacing their native tools, subagents, or interfaces. A shared Core package keeps skills, MCP resolution, Job Board state, research, and Python tooling consistent across every host."
primary_button_text = "Install"
primary_button_url = "/topics/install/"
secondary_button_text = "Hosts and support matrix"
secondary_button_url = "/topics/hosts/"
tertiary_button_text = "View docs"
tertiary_button_url = "/topics/"
badges = [
  "MIT",
  "31 skills",
  "4 native hosts",
  "Durable Job Board",
  "MCP + Search Proxy",
  "Deep Research",
  "Shared LSP",
]

[extra.quickstart]
eyebrow = "Quick start"
title = "Install OmAgents for your host"
note = "Choose the package for your host. Every installer takes no host positional argument; @omagents/core is installed automatically as a dependency."
command = '''# OpenCode
npx @omagents/omagents

# Codex
npx @omagents/omagents-codex

# DeepSeek Harness
dsh plugin --profile web add @omagents/omagents-dsh

# Pi
npx @omagents/omagents-pi'''
endpoint_note = "Node.js ^24.22.3 || >=26.13.1 (DSH) · Python 3.11+ on PATH for Python-backed skills"
link_text = "Installation guide"
link_url = "/topics/install/"

[extra.release]
title = "Latest release"
heading = "What's new in OmAgents"
description = "All five packages align on one version and release together. Host isolation, typed Job Board results, shared LSP, and adaptive Deep Research are documented in the current guides."
link_text = "Explore releases"
link_url = "https://github.com/omagents/omagents/releases"

[[extra.release_cards]]
eyebrow = "Skills & MCP"
title = "31 skills and a shared MCP catalog"
description = "16 OmAgents skills plus 15 pinned Superpowers skills, lazy loading on native catalogs, and built-in search proxy plus local and remote MCP servers."
link_text = "Skills and routing"
link_url = "/topics/skills/"

[[extra.release_cards]]
eyebrow = "Background work"
title = "Durable Job Board on native lifecycles"
description = "OpenCode, DSH, and Pi keep host-native subagents while adding scoped artifacts, honest cancellation, typed results, and restart reconciliation."
link_text = "Background jobs and Job Board"
link_url = "/topics/parallel-jobs/"

[[extra.release_cards]]
eyebrow = "Research & intelligence"
title = "Adaptive Deep Research and shared LSP"
description = "Bounded research modes, lease-safe dispatch, deterministic evidence audits, and one preview-first LSP engine with Linux-only secure mutation."
link_text = "Deep Research"
link_url = "/topics/deep-research/"

[extra.capabilities_intro]
eyebrow = "Capabilities"
title = "Infrastructure for real agent work"
description = "OmAgents stays out of the methodology layer and gives every host the same deterministic building blocks."

[[extra.capabilities]]
eyebrow = "Skills"
title = "31 language-neutral skills"
description = "OmAgents and Superpowers skills share one catalog across all four hosts (including OpenCode 1.x and 2.x), with compact guided routing and on-demand bodies."
highlights = ["16 OmAgents + 15 Superpowers", "Language-neutral routing"]
icon = "skills"
link_text = "Read the skills guide"
link_url = "/topics/skills/"

[[extra.capabilities]]
eyebrow = "Hosts"
title = "OpenCode, Codex, DSH, and Pi"
description = "Each package adapts to the host it ships for: dual V1/V2 OpenCode entry, Codex installer, typed DSH Host and Web Client, and a real Pi extension."
highlights = ["Native interfaces preserved", "One aligned Core"]
icon = "hosts"
link_text = "Compare hosts"
link_url = "/topics/hosts/"

[[extra.capabilities]]
eyebrow = "Parallel execution"
title = "Background jobs you can inspect"
description = "Host-native subagents feed a scoped Job Board with cancellation admission, typed multi-task results, bounded artifacts, and restart recovery."
highlights = ["/ps, parallel_status, cancel_task", "Typed results + 64 KiB reads"]
icon = "jobs"
link_text = "Job Board guide"
link_url = "/topics/parallel-jobs/"

[[extra.capabilities]]
eyebrow = "Research"
title = "Deep Research and code intelligence"
description = "Adaptive research modes with hard budgets and Jinja2 reports, plus a shared LSP tool with diagnostics, navigation, and preview-first edits."
highlights = ["Evidence-backed research", "Preview-first LSP edits"]
icon = "research"
link_text = "Deep Research guide"
link_url = "/topics/deep-research/"

[extra.why_intro]
eyebrow = "Why OmAgents"
title = "Capability without a second agent loop"
description = "Native by default, deterministic where it counts, and small in the resident prompt."

[[extra.why]]
title = "Native by default"
description = "Host tools, subagents, and interfaces stay in charge. OmAgents adds state, skills, MCP, and guardrails without adding a second agent loop, second router, or mandatory methodology."

[[extra.why]]
title = "Deterministic where it counts"
description = "Code owns state, budgets, leases, validation, typed results, and fail-closed checks. Models judge semantics, narrative, and review quality."

[[extra.why]]
title = "Capability without prompt sprawl"
description = "Compact guided routing and Board/state context stay small. Full skills and large MCP schemas load on demand, and per-turn content avoids invalidating the cached history prefix."

[extra.hosts_runtime]
eyebrow = "Runtime"
title = "One Core, four explicit host integrations"
description = "Host packages depend only on the aligned Core package, never on another host. Choose the host you already use and keep its native workflow."

[[extra.hosts_runtime_cards]]
title = "OpenCode"
description = "Dual V1/V2 plugin entry, native background task and subagent interception, /ps, Board tools, and a self-repo dedup guard. OpenCode 1.x support is frozen through 2027-05-01."

[[extra.hosts_runtime_cards]]
title = "Codex"
description = "Standalone installer generates skills, MCP configuration, hooks, and the optional LSP server copy. Native Codex subagents remain untouched."

[[extra.hosts_runtime_cards]]
title = "DeepSeek Harness"
description = "Typed Host and native React Web Client: process-local Board, authorized Remote watch stream, on-demand MCP loading, lazy native skill providers, and /ps."

[[extra.hosts_runtime_cards]]
title = "Pi"
description = "Real pi child sessions with a persistent per-parent Session Board, subagent_log, wait_for_jobs joins, wake-on-idle, quiet startup, and opt-in file history."

[extra.hosts_runtime_cta]
title = "Start with the installer for your host"
description = "Read the installation guide for exact commands, version requirements, and updating behavior."
primary_text = "Installation guide"
primary_url = "/topics/install/"
secondary_text = "Host support matrix"
secondary_url = "/topics/hosts/"

[extra.documentation]
eyebrow = "Documentation"
title = "Operational guides for every host"
description = "Guides cover installation, host differences, capabilities, research, LSP, Python, security, and release checks."

[[extra.documentation_cards]]
title = "Documentation"
description = "Browse every topic: installation, hosts, skills, MCP, parallel jobs, Loop Engineering, Deep Research, LSP, Python, security, and development."
button_text = "Documentation by topic"
button_url = "/topics/"

[[extra.documentation_cards]]
title = "Hosts & installation"
description = "Choose the right package for OpenCode, Codex, DeepSeek Harness, or Pi and understand what each integration installs."
button_text = "Installation guide"
button_url = "/topics/install/"

[[extra.documentation_cards]]
title = "Job Board & MCP"
description = "Inspect background work, cancel safely, read scoped artifacts, and understand the built-in MCP catalog and Search Proxy fallback."
button_text = "Background jobs"
button_url = "/topics/parallel-jobs/"

[[extra.documentation_cards]]
title = "Security & development"
description = "Review trust boundaries, Linux-only secure reads and mutation, and the offline verification gates used for releases."
button_text = "Security guide"
button_url = "/topics/security/"

[extra.cta]
title = "Ready to extend your host?"
description = "Install the package for OpenCode, Codex, DeepSeek Harness, or Pi, then explore the guides and source on GitHub."
primary_text = "Installation guide"
primary_url = "/topics/install/"
secondary_text = "View on GitHub"
secondary_url = "https://github.com/omagents/omagents"
+++
