+++
title = "OmAgents"
description = "OmAgents extends four agent hosts with 31 skills, MCP, background jobs, and Deep Research; Steward is a self-hosted multi-repository maintenance agent — Implemented MVP · unreleased."
template = "index.html"
[extra]
body_class = "homepage"
sectionid = "homepage"

[extra.hero]
eyebrow = "OMAGENTS PROJECTS · OPEN AGENT INFRASTRUCTURE"
title = "Build beyond the prompt."
subtitle = "Capabilities for your agents. Momentum for your repositories."
description = "OmAgents adds durable skills, MCP, background work, research, and code intelligence to your agent host. Steward is an implemented, unreleased MVP for allowlisted repository maintenance."
primary_text = "Install OmAgents"
primary_url = "/topics/install/"
secondary_text = "Explore Steward"
secondary_url = "/topics/steward/"
tablist_label = "Choose product"

[extra.projects]
title = "Two projects. One engineering direction."
description = "Extend the agent you already use, or evaluate the implemented maintenance runtime for your repositories."

[extra.omagents]
name = "OmAgents"
status = "Available"
kicker = "01 / CAPABILITY PLANE"
title = "One toolkit. Four native agent hosts. More capability."
description = "An MIT-licensed toolkit that extends OpenCode, Codex, DeepSeek Harness, and Pi without replacing their native tools, subagents, or interfaces. One aligned Core keeps 31 skills, MCP resolution, Deep Research, Python tooling, and shared LSP consistent across hosts; Job Board state and recovery remain host-specific. Install only the package for your host; @omagents/core arrives automatically as a dependency."
hosts = ["OpenCode", "Codex", "DeepSeek Harness", "Pi"]
capabilities = ["31 skills", "MCP", "Host-native jobs", "Deep Research", "Shared LSP"]
quickstart_eyebrow = "Quick start"
quickstart_kind = "INSTALL"
quickstart_title = "Install OmAgents for your host"
quickstart_note = "Choose the package for your host. Every installer takes no host positional argument; @omagents/core is installed automatically as a dependency."
quickstart_command = '''# OpenCode
npx @omagents/omagents

# Codex
npx @omagents/omagents-codex

# DeepSeek Harness
dsh plugin --profile web add @omagents/omagents-dsh

# Pi
npx @omagents/omagents-pi'''
quickstart_endpoint_note = "Node.js ^24.22.3 || >=26.13.1 (DSH) · Python 3.11+ on PATH for Python-backed skills"
quickstart_link_text = "Installation guide"
quickstart_link_url = "/topics/install/"
docs_link_text = "Documentation"
docs_link_url = "/topics/"
install_link_text = "Install OmAgents"
install_link_url = "/topics/install/"
hosts_link_text = "Hosts and support matrix"
hosts_link_url = "/topics/hosts/"
releases_link_text = "Releases"
releases_link_url = "https://github.com/omagents/omagents/releases"
repository_link_text = "OmAgents on GitHub"
repository_link_url = "https://github.com/omagents/omagents"
version = "0.31.0"

[extra.steward]
name = "Steward"
status = "Implemented MVP · unreleased"
badges = ["Implemented MVP · unreleased", "Self-hosted", "Podman sandbox", "GitHub / Gitea / GitLab", "Draft PR/MR", "Human review"]
kicker = "02 / MAINTENANCE PLANE"
title = "Sandboxed maintenance with human approval and merge control."
description = "Steward is a self-hosted, single-machine maintenance agent with an implemented, unreleased MVP for GitHub, Gitea, and GitLab. Sandboxed Pi workers and a trusted Publisher support issue work, Draft PR/MRs, reviews, bounded CI responses, and opt-in dependency reviews. Start in observe mode; production draft-pr requires real-Podman, adversarial acceptance, and the openstor pilot, with no repository CI, approval, merge, or default-branch push."
status_note = "Implemented MVP runtime, CLI, and offline tests; unreleased and pre-pilot. Production draft-pr writes still require real-Podman, adversarial acceptance, and the openstor go/no-go checklist."
quickstart_eyebrow = "DELIVERY IMAGE · DOCKER COMPOSE"
quickstart_status = "Pre-pilot"
quickstart_title = "Run Steward with docker compose"
quickstart_note = "One image runs the daemon and its sandboxed workers. Provide steward.yaml (start from config/steward.example.yaml) and a .env holding the secrets it references as env:NAME, then verify with doctor."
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
quickstart_endpoint_note = "Implemented MVP · unreleased · pre-pilot. The daemon container runs privileged for nested rootless Podman; workers stay network-isolated. Helm chart: see the tutorial."
quickstart_link_text = "Steward installation tutorial"
quickstart_link_url = "/topics/steward/"
providers = ["GitHub", "Gitea", "GitLab"]
workflow_summary = ["Sandboxed Pi workers", "Trusted Publisher", "Draft PR/MR", "Human review"]
overview_link_text = "Read Steward overview"
overview_link_url = "/topics/steward/"
design_link_text = "Design spec"
design_link_url = "https://github.com/omagents/steward/blob/main/docs/specs/2026-12-27-steward-design.md"
plan_link_text = "Implementation plan"
plan_link_url = "https://github.com/omagents/steward/blob/main/docs/plans/2026-12-27-steward-implementation.md"
runbooks_link_text = "Runbooks"
runbooks_link_url = "https://github.com/omagents/steward/tree/main/docs/runbooks"
repository_link_text = "Steward on GitHub"
repository_link_url = "https://github.com/omagents/steward"

[extra.release]
title = "Latest from the projects"
heading = "Two flagship projects. One engineering direction."
description = "OmAgents is available now. Steward has an implemented, unreleased MVP and remains pre-pilot."
link_text = "Explore releases"
link_url = "https://github.com/omagents/omagents/releases"

[[extra.release_cards]]
id = "omagents"
eyebrow = "OMAGENTS · AVAILABLE"
title = "OmAgents 0.31.0"
description = "0.31.0 RC adds Deep Research plan briefs with one-step evidence completion and Pi's live tool strip, alongside 31 skills, MCP, host-native jobs, and shared LSP."
link_text = "OmAgents releases"
link_url = "https://github.com/omagents/omagents/releases"

[[extra.release_cards]]
id = "steward"
eyebrow = "STEWARD · IMPLEMENTED MVP"
title = "Implemented, unreleased MVP runtime"
description = "CLI, provider adapters, sandboxed Pi workers, trusted Publisher, storage, and maintenance flows; pre-pilot, not production-cleared."
link_text = "Read the implementation status"
link_url = "https://github.com/omagents/steward#status"

[[extra.release_cards]]
eyebrow = "SHARED DIRECTION"
title = "Native tools. Inspectable state. Human authority."
description = "Two independent codebases grounded in deterministic guardrails and real workflows, not a second agent loop."
link_text = "Explore both projects"
link_url = "https://github.com/omagents"

[extra.capabilities_intro]
eyebrow = "OMAGENTS · AVAILABLE"
title = "Infrastructure for real agent work"
description = "OmAgents stays out of the methodology layer and gives every host the same deterministic building blocks."

[[extra.capabilities]]
eyebrow = "Skills"
title = "31 language-neutral skills"
description = "The 31-skill catalog stays consistent across all four hosts; OpenCode, DSH, and Pi add compact guided routing and on-demand bodies, while Codex generates install-time configuration."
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
description = "OpenCode, DSH, and Pi expose scoped Boards with cancellation admission, typed results, bounded artifacts, and process-local or Session-log recovery; Codex keeps native subagents."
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

[extra.maintenance]
eyebrow = "STEWARD · IMPLEMENTED MVP"
title = "A maintenance loop with brakes built in."
description = "The implemented runtime keeps workers untrusted, CI on the git platform, and publication fail-closed. Automation can prepare a change and move it to ready for review; it cannot approve or merge it. Production rollout remains gated by adversarial acceptance and the openstor pilot."
workflow_label = "Implemented workflow"

[[extra.steward_steps]]
title = "Authorize"
description = "A verified repository writer or maintainer applies the configured label. The runtime rechecks authorization and content provenance before work."

[[extra.steward_steps]]
title = "Work in a sandbox"
description = "A Pi RPC worker prepares a bounded patch without SCM tokens, daemon secrets, or real model credentials."

[[extra.steward_steps]]
title = "Validate and publish a draft"
description = "The daemon-side Publisher performs fresh validation and creates or updates the draft change request."

[[extra.steward_steps]]
title = "Observe platform CI"
description = "Native platform CI executes externally. The runtime reads results and available logs and permits only bounded repair attempts on the same branch."

[[extra.steward_steps]]
title = "Human review and merge"
description = "Fresh green checks plus the ready validator can lead to ready for review. Approval and merge remain human actions."

[[extra.steward_safeguards]]
title = "Untrusted worker, trusted publisher"
description = "Workers prepare untrusted patches; only the daemon-side Publisher can push or call write APIs after fresh validation."

[[extra.steward_safeguards]]
title = "Platform CI stays external"
description = "GitHub Actions, GitLab CI, and Gitea Actions run repository CI. Steward never integrates or executes it."

[[extra.steward_safeguards]]
title = "Fail-closed publication"
description = "Uncertainty, stale heads, invalid diffs, missing logs, or unavailable scanners stop automation instead of guessing."

[[extra.steward_safeguards]]
title = "Draft only, human merge"
description = "Steward never approves or merges. Change requests remain drafts until checks and the ready validator pass."

[extra.shared_intro]
eyebrow = "SHARED ENGINEERING PRINCIPLES"
title = "Different boundaries. The same discipline."
description = "Two independent codebases, grounded in native workflows, inspectable state, and deterministic guardrails."

[[extra.shared_principles]]
title = "Native where it matters"
description = "OmAgents preserves host tools and interfaces; Steward uses Pi and the git platform's native change-request and CI surfaces."

[[extra.shared_principles]]
title = "State you can inspect"
description = "OmAgents exposes scoped job state with host-specific persistence; Steward uses work-keyed tickets, idempotency, and recovery."

[[extra.shared_principles]]
title = "Deterministic guardrails"
description = "Code owns budgets, validation, and state transitions. Uncertain or unauthorized Steward publication stops instead of guessing."

[extra.ecosystem]
eyebrow = "ECOSYSTEM"
title = "Bring your host. Bring your git platform."
description = "OmAgents is available across four agent hosts. Steward's implemented MVP targets three provider APIs with an explicit per-repository allowlist and external platform CI."
hosts_title = "Available host integrations"
providers_title = "Implemented provider adapters · pre-pilot"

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

[[extra.provider_cards]]
title = "GitHub"
description = "Implemented draft PRs, native Actions checks and logs, trusted reviews, and fail-closed publication; live target verification remains required."

[[extra.provider_cards]]
title = "Gitea"
description = "Implemented WIP/draft PR handling, native status checks, explicit WIP prefixes, and provider-aware validation. Failure logs are unavailable in the MVP, so blind fixes are not attempted."

[[extra.provider_cards]]
title = "GitLab"
description = "Implemented Draft MRs, native pipelines, quick-action neutralization, and fail-closed publication; live target verification remains required."

[extra.documentation]
eyebrow = "DOCUMENTATION"
title = "Choose your next layer"
description = "Start with an available host integration, explore the agent capability surface, or evaluate Steward's implemented MVP and deployment boundaries."

[[extra.documentation_cards]]
title = "OmAgents Documentation"
description = "Installation, hosts, skills, MCP, background jobs, Deep Research, LSP, Python tooling, security, and development."
button_text = "Browse OmAgents docs"
button_url = "/topics/"

[[extra.documentation_cards]]
title = "Steward Documentation"
description = "Overview, implementation status, safety model, design and plan, deployment and provider-E2E runbooks, and source repository."
button_text = "Explore Steward"
button_url = "/topics/steward/"

[extra.cta]
title = "Start where your work is."
description = "Extend the agent in your terminal, evaluate the implemented maintenance MVP for repositories, or follow both projects on GitHub."
primary_text = "Install OmAgents"
primary_url = "/topics/install/"
secondary_text = "Explore Steward"
secondary_url = "/topics/steward/"
tertiary_text = "View both projects on GitHub"
tertiary_url = "https://github.com/omagents"
+++
