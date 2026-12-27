# Unified OmAgents + Steward homepage design

- **Status:** Proposed; implementation not started
- **Date:** 2026-12-27
- **Repository:** `omagents/omagents.github.io`
- **Supersedes:** `docs/plans/2026-12-27-homepage-product-carousel.md`
- **Primary direction:** One seamless homepage for two independent projects, with an honest available/design-phase distinction and a restrained, technical, future-facing visual system.

## 1. Intent

The website is the public home of both [`omagents/omagents`](https://github.com/omagents/omagents) and [`omagents/steward`](https://github.com/omagents/steward). The homepage must feel like one coherent publication, not an OmAgents page with a Steward advertisement inserted into it.

The proposed narrative is:

> **Build beyond the prompt. Capabilities for your agents. Momentum for your repositories.**

OmAgents gives existing agent hosts a larger, durable capability surface. Steward is designed to maintain explicitly allowlisted repositories through sandboxed Pi workers, draft change requests, external platform CI, and human-controlled delivery. They belong to one engineering direction, but they are separate codebases and can be understood, adopted, and evaluated independently.

The desired impression is **technical, precise, quietly ambitious, and future-facing**. The site should look like a well-instrumented systems console, not a generic neon AI landing page. Motion and graphics must explain architecture and flow rather than simulate nonexistent live activity.

## 2. Current state and why the carousel is rejected

The existing carousel plan would preserve the current OmAgents slide and add a manually selected Steward slide. That approach conflicts with the new direction in four ways:

1. Only one product is visible at a time, so the homepage still has a primary product and a hidden product.
2. The lower release, capability, principles, runtime, documentation, and final CTA sections remain OmAgents-specific.
3. Switching the complete hero creates layout, accessibility, and copy-button complexity without improving the story.
4. A second terminal styled like an installer increases the risk that design-phase Steward appears runnable.

The replacement is a **single unified hero with both product tracks visible**, followed by a page-wide narrative in which each product receives a concrete section and both products share principles, ecosystem, documentation, and closing actions.

## 3. Source-of-truth constraints

Website copy must remain grounded in the sibling repositories.

**Public-status rule:** maturity and version claims come from each project's canonical `main` branch and published release/install documentation, never from whichever feature branch happens to be checked out locally. Unmerged implementation code does not change the public status. Before implementation, re-read canonical `main` (for example with `git -C ../steward show main:README.md` and the equivalent OmAgents source) and repeat this fact check. If canonical `main` has advanced, apply the coordinated status migration in section 15 instead of mixing old and new states. A local development branch that conflicts with its own stale README is not evidence of a public release.

### OmAgents facts that may be presented as current capabilities

- OmAgents extends OpenCode, Codex, DeepSeek Harness (DSH), and Pi.
- It provides 31 skills (16 OmAgents + 15 pinned Superpowers skills), MCP integrations, durable background work on supported hosts, adaptive Deep Research, Python tooling, and shared LSP/code intelligence.
- It preserves native host tools and interfaces rather than adding a second agent loop or mandatory methodology.
- The four existing install commands remain valid and must remain byte-for-byte unchanged:
  - `npx @omagents/omagents`
  - `npx @omagents/omagents-codex`
  - `dsh plugin --profile web add @omagents/omagents-dsh`
  - `npx @omagents/omagents-pi`
- `@omagents/core` is an automatic dependency, not a separately installed host plugin.
- The current package/documentation version is `0.29.0`. If shown, it is static release content and must be updated during the next aligned release.

Sources: canonical `main` versions of `../omagents/README.md` and `../omagents/package.json`, plus the existing published installation/host topics.

### Steward facts that must remain explicitly aspirational/design-phase

- Steward currently contains an approved design spec, implementation plan, and runbooks; runtime code is not implemented.
- It is designed as a self-hosted, single-machine, multi-repository maintenance agent for GitHub, Gitea, and GitLab with an explicit repository allowlist.
- Its design uses Pi RPC workers in a Podman sandbox and a daemon-side trusted Publisher.
- Repository CI remains on the git platform. Steward is designed to read check/pipeline results and logs, not to integrate or execute repository CI itself.
- The designed workflow produces draft PRs/MRs, performs bounded CI repair, and can transition eligible changes to ready for review. It never approves or merges.
- Its publication model is fail-closed; workers do not receive SCM tokens, daemon secrets, or real model credentials.
- Production `draft-pr` writes are designed for Linux + Podman. Do not present these as currently installable/runtime requirements without the adjacent design-phase label.

Sources: canonical `main` versions of `../steward/README.md`, `../steward/ROADMAP.md`, `docs/specs/2026-12-27-steward-design.md`, and the five existing Steward topics. At this design checkpoint, `main` contains docs but no runtime source tree and explicitly says runtime code is not implemented; an unmerged `feat/steward-mvp` working branch does not alter that public status.

### Relationship boundary

The projects share an organization and engineering philosophy. **The current sources do not establish a runtime dependency of Steward on any OmAgents package.** Steward is designed to use Pi directly.

Accordingly:

- Do not write “Steward is built on OmAgents,” “powered by `@omagents/omagents-pi`,” or “install OmAgents to run Steward.”
- Do not draw a solid runtime/data-flow arrow from OmAgents Core to Steward.
- A small map caption will state: “Two independent projects, one engineering direction. Steward is designed to use Pi directly; no OmAgents package dependency is implied.”
- The unified story is conceptual and user-facing, not a claim of completed technical integration.

## 4. Goals, non-goals, and anti-goals

### Goals

1. Communicate both project names, scopes, and maturity states in the initial hero without requiring interaction.
2. Preserve a direct OmAgents installation journey and the exact four host commands.
3. Give Steward an equally intentional but honest path to its overview, design spec, implementation plan, runbooks, and repository.
4. Make the entire homepage—not just the hero—participate in the two-project narrative.
5. Create a memorable technical identity through topology, system labels, fine grids, controlled data-flow motion, and monospaced instrumentation.
6. Keep all five language homepages structurally and semantically equivalent.
7. Preserve progressive enhancement, keyboard access, reduced motion, mobile readability, and the existing Zola/Pagefind deployment.

### Non-goals

- No new JavaScript framework, carousel library, animation library, WebGL scene, video, or third-party runtime dependency.
- No dedicated Steward logo or rebranding of the OmAgents organization in this change.
- No new documentation language or restructuring of the existing topic hierarchy.
- No live GitHub/NPM APIs, runtime telemetry, dynamically fetched stars/downloads, or fake status endpoint.
- No implementation of Steward itself and no implication that its planned CLI already works.
- No change to the actual architecture or package dependency of either product.

### Anti-goals

- Product tabs, slides, autoplay, a split-screen “two websites glued together” hero, or content hidden until scroll/hover.
- Generic claims such as “revolutionary AGI,” “fully autonomous software engineering,” or “zero human intervention.”
- Fake terminal output such as `$ steward --status`, fake logs, fake online indicators, or a dashboard labeled `LIVE`.
- Animated particles, excessive glow, constant parallax, animated backgrounds that impair reading, or motion as a substitute for content.
- English-first deployment with localized pages left as placeholders.

## 5. Approaches considered

### A. Synchronized two-product carousel

Low implementation cost, but rejects the requirement for seamless, comprehensive integration. One product remains hidden and the rest of the page remains fragmented. **Rejected.**

### B. Two equal product halves throughout the homepage

Both projects remain visible, but the repeated left/right split produces competing headlines, CTAs, colors, and reading paths. It is a side-by-side portfolio rather than one story, and long localized text makes the layout fragile. **Rejected.**

### C. Unified agent-infrastructure narrative with explicit product planes — selected

One hero introduces the shared direction. A two-track system map establishes both scopes without inventing integration. Product-specific sections provide concrete actions, while shared principles and a combined ecosystem section make the page feel continuous. OmAgents blue and Steward emerald come from the existing brand mark and site palette.

This is the selected design call based on the requested outcome. The builder may refine connector geometry and spacing, but must not reintroduce mutually exclusive product panels or a dependency claim.

## 6. Information architecture

The page contains eight sections in this order. IDs remain language-neutral so localized deep links are stable.

| Order | Section / ID | Purpose | Product ownership |
| --- | --- | --- | --- |
| 1 | Unified hero, no required ID | Shared proposition, dual CTAs, two-track conceptual system map | Both |
| 2 | `#projects` with `#omagents` and `#steward` | Two visible entry points; real OmAgents install commands and honest Steward design brief | Both, clearly bounded |
| 3 | `#capabilities` | Existing OmAgents capability content, including the useful material from the old release cards | OmAgents / available |
| 4 | `#maintenance-loop` | Steward’s designed workflow and safety boundaries | Steward / design phase |
| 5 | `#principles` | Shared engineering discipline | Both |
| 6 | `#ecosystem` | Four available host integrations plus three designed provider integrations | Both |
| 7 | `#documentation` | Balanced routes into both documentation sets and source | Both |
| 8 | Final CTA | Two explicit next actions plus organization source link | Both |

The old standalone “Latest release” band is removed as a separate section. Its non-duplicative content moves into the OmAgents product panel and capability cards; its releases link remains in the OmAgents panel and Projects navigation. This avoids presenting Steward as if it had a matching release.

### Reading rhythm

The page alternates emphasis without changing visual language:

1. **Orientation:** both projects and their status.
2. **Action:** install OmAgents or inspect Steward’s design.
3. **Depth:** OmAgents capabilities.
4. **Depth:** Steward maintenance and safety design.
5. **Synthesis:** shared principles.
6. **Fit:** hosts and providers.
7. **Continuation:** docs, repositories, and final CTAs.

This creates seamless integration through narrative and reuse, not through an unsupported claim that the runtimes are already connected.

## 7. Homepage wireframes

### 7.1 Desktop hero (≥1280px)

```text
┌──────────────────────────────────────────────────────────────────────────────┐
│ OMAGENTS PROJECTS / OPEN AGENT INFRASTRUCTURE                               │
│                                                                              │
│ Build beyond the prompt.                   ┌─ SYSTEM MAP / CONCEPT ─────────┐ │
│ Capabilities for your agents.              │  01  CAPABILITY · AVAILABLE    │ │
│ Momentum for your repositories.            │  OpenCode Codex DSH Pi         │ │
│                                            │         ↓                      │ │
│ OmAgents extends four agent hosts with     │      OMAGENTS                  │ │
│ skills, MCP, durable work, research and    │  skills · MCP · jobs · LSP     │ │
│ code intelligence. Steward is a design-    │                              │ │
│ phase maintenance agent for repositories.  │  02  MAINTENANCE · DESIGN      │ │
│                                            │  GitHub Gitea GitLab           │ │
│ [ Install OmAgents ] [ Explore Steward ]   │         ↓                      │ │
│                                            │       STEWARD                  │ │
│ OMAGENTS · AVAILABLE    STEWARD · DESIGN   │  Pi sandbox → Draft → Human    │ │
│                                            └──────────────────────────────┘ │
│                       Independent projects; no package dependency implied.  │
└──────────────────────────────────────────────────────────────────────────────┘
```

The system map is a **static, server-rendered conceptual figure with decorative motion on its internal edges**, not telemetry. Both tracks appear together. There is no connector between the OmAgents and Steward modules; only the enclosing figure and caption establish their shared direction.

### 7.2 Product entry section

```text
┌──────────────────────────── OMAGENTS · AVAILABLE ────────────────────────────┐
│ Your host. More capable.                                                    │
│ Short description · four host badges · docs / releases / GitHub             │
│ ┌─ QUICK START ────────────────────────────────────────────────────────────┐ │
│ │ # OpenCode                         [copy]                                │ │
│ │ npx @omagents/omagents                                                 │ │
│ │ # Codex                                                                │ │
│ │ npx @omagents/omagents-codex                                           │ │
│ │ # DeepSeek Harness                                                     │ │
│ │ dsh plugin --profile web add @omagents/omagents-dsh                    │ │
│ │ # Pi                                                                   │ │
│ │ npx @omagents/omagents-pi                                              │ │
│ └────────────────────────────────────────────────────────────────────────┘ │
└──────────────────────────────────────────────────────────────────────────────┘
                                    ↓ same continuous surface, no tab metaphor
┌──────────────────────────── STEWARD · DESIGN PHASE ──────────────────────────┐
│ Repositories that keep moving.                                              │
│ Designed for allowlisted repositories, sandboxed Pi workers, trusted        │
│ publication, external CI, and human merge authority.                        │
│ RUNTIME NOT IMPLEMENTED — read the approved design and implementation plan. │
│ [ Steward overview ] [ Design spec ] [ Repository ]                         │
└──────────────────────────────────────────────────────────────────────────────┘
```

At wide desktop sizes the two product panels may form a 7/5 grid if the complete OmAgents command block remains readable and the Steward design notice is not below the fold of the panel. At narrower widths they stack in the order OmAgents → Steward. The builder chooses wide grid versus stacked layout based on the actual copy; no independent scrolling areas are allowed.

### 7.3 Steward designed maintenance loop

```text
AUTHORIZE → SANDBOXED PI WORK → VALIDATE + DRAFT → PLATFORM CI → HUMAN REVIEW
               ↑                    │                 │
               └──── bounded fix ←──┴── failed checks ┘
                                      │
                               green + fresh validator
                                      ↓
                               READY FOR HUMAN REVIEW
```

Every part of this section carries the `DESIGNED WORKFLOW` label. The last node is explicitly `HUMAN REVIEW + MERGE`, never `MERGED BY STEWARD`. Platform CI is drawn outside the Steward trust boundary. The loop is rendered as a semantic ordered list with decorative connectors, so it remains understandable without CSS, motion, or SVG.

### 7.4 Mobile (<768px)

- One column; hero copy precedes the system map.
- H1 uses `clamp()` and language-aware line breaking, not a fixed two-line assumption.
- Both CTAs stack full-width at very narrow sizes.
- The map keeps both tracks but removes decorative labels before removing meaningful product/status text.
- Workflow steps become a vertical ordered list; connectors are simple vertical rules.
- Install commands scroll horizontally inside the code block only; the page itself never scrolls horizontally.
- No product is hidden in a disclosure, tab, carousel, or horizontal snap container.

## 8. Visual system

### 8.1 Brand and color

Retain the current charcoal/dark shell and OmAgents mark. Use the two colors already present in the mark:

- **OmAgents / capability:** blue (`--os-blue-*`).
- **Steward / maintenance:** emerald (`--os-emerald-*`).
- **Shared surfaces:** neutral charcoal with a restrained blue-to-emerald accent only on shared connectors, rules, or the final CTA.

Do not introduce a third product color or use red/green “live health” semantics. `AVAILABLE` and `DESIGN PHASE` are text labels, not color-only states. Design-phase uses a neutral/emerald outlined pill rather than a success checkmark.

### 8.2 Typography

- Keep Open Sans for prose and headings and Fira Mono for commands, map coordinates, status labels, and small instrumentation.
- Hero H1: `clamp(4rem, 6vw, 7.6rem)` on Latin text, with locale-specific overrides where CJK line breaking or font metrics require them.
- Body copy remains at least `1.6rem`; secondary text must meet WCAG AA contrast against its actual surface.
- Uppercase monospaced labels are decorative microcopy, never the sole carrier of essential information.
- Do not add a remote font or a new font download.

### 8.3 Surfaces and topology

- Hero background: deep neutral surface, a faint 48–64px CSS grid, and two soft radial accents. Grid contrast stays low enough that body text and focus outlines dominate.
- Product/map panels: 1px borders, 16–24px radii, sparse coordinates (`01`, `02`), and compact monospaced labels.
- Nodes are HTML elements with meaningful text. Decorative connector paths may be inline SVG or CSS pseudo-elements and are `aria-hidden="true"`.
- Avoid large glassmorphic blurs, animated noise, canvas particles, and drop-shadow animation.

### 8.4 Motion language

Motion is brief, directional, and explanatory:

- On initial render, hero copy and map may use a 240–420ms opacity/translate reveal with no more than 8px displacement. The unanimated/default CSS state is fully visible; opt into the reveal only inside `@media (prefers-reduced-motion: no-preference)` so an unsupported animation never leaves content transparent.
- Connector dashes or a small pulse may travel **within each product track** on a slow 6–10s cycle to suggest direction. No pulse crosses between products.
- Cards may retain the existing 2px hover lift. No pointer-follow camera, scroll-jacking, autoplay, timed copy changes, or looping terminal text.
- Under `prefers-reduced-motion: reduce`, all reveals and connector animations are disabled and the complete static page is immediately visible.
- Without CSS or JavaScript, all content and links remain in a sensible reading order.
- Animate only `transform` and `opacity`; do not animate layout, filters, large shadows, or background dimensions.

No new homepage JavaScript is required for this design. Existing copy-code behavior remains progressive enhancement.

## 9. Content design

### 9.1 Canonical English hero copy

| Field | Copy |
| --- | --- |
| Eyebrow | `OMAGENTS PROJECTS · OPEN AGENT INFRASTRUCTURE` |
| H1 | `Build beyond the prompt.` |
| Subtitle | `Capabilities for your agents. Momentum for your repositories.` |
| Description | `OmAgents extends OpenCode, Codex, DeepSeek Harness, and Pi with skills, MCP, durable jobs, research, and code intelligence. Steward is a design-phase, self-hosted maintenance agent built around sandboxed Pi workers, draft changes, and human-controlled delivery.` |
| Primary CTA | `Install OmAgents` → localized installation topic |
| Secondary CTA | `Explore Steward` → localized Steward topic |
| Map label | `SYSTEM MAP · CONCEPT, NOT LIVE TELEMETRY` |
| OmAgents track | `01 / CAPABILITY PLANE · AVAILABLE` |
| Steward track | `02 / MAINTENANCE PLANE · DESIGN PHASE` |
| Map caption | `Two independent projects, one engineering direction. Steward is designed to use Pi directly; no OmAgents package dependency is implied.` |

“Concept, not live telemetry” may be visually shortened to `CONCEPT MAP` if the full phrase is too long; it must not be replaced by `LIVE`.

### 9.2 Simplified Chinese hero copy

| Field | Copy |
| --- | --- |
| Eyebrow | `OMAGENTS 项目 · 开放 Agent 基础设施` |
| H1 | `让 Agent 走出对话框。` |
| Subtitle | `为 Agent 扩展能力，让仓库持续向前。` |
| Description | `OmAgents 为 OpenCode、Codex、DeepSeek Harness 与 Pi 扩展 skills、MCP、持久任务、研究与代码智能。Steward 是处于设计阶段的自托管维护 Agent，围绕沙箱化 Pi worker、Draft 变更与人工可控的交付而设计。` |
| Primary CTA | `安装 OmAgents` |
| Secondary CTA | `探索 Steward` |
| Map label | `系统概念图 · 非实时运行数据` |
| OmAgents track | `01 / 能力层 · 已发布` |
| Steward track | `02 / 维护层 · 设计阶段` |
| Map caption | `两个独立项目，同一工程方向。Steward 的设计直接使用 Pi，不表示依赖任何 OmAgents 软件包。` |

### 9.3 Other localized homepages

Japanese, Korean, and Turkish must receive complete, natural translations of every new string; English fallback is not acceptable for prose, CTAs, status, workflow, principles, or accessibility labels. Product names, host/provider names, commands, package names, protocol names, and technical identifiers remain unchanged where current localization conventions require it.

Reuse the existing localized OmAgents capability, host, installation-note, and documentation translations whenever the underlying text is unchanged. Do not retranslate unchanged copy merely to make the diff larger. New translations must preserve the distinction between:

- `available/released` for OmAgents;
- `design phase`, `designed to`, and `runtime not implemented` for Steward;
- `human review/merge` versus automatic ready-for-review;
- `platform CI` versus Steward-owned execution.

The builder may refine wording with fluent review, but may not weaken these meanings. All five pages ship together.

### 9.4 Product entry copy

**OmAgents**

- Kicker: `01 / CAPABILITY PLANE · AVAILABLE`
- Title: `Your host. More capable.`
- Body: reuse the current concise OmAgents explanation; do not repeat the full hero paragraph.
- Preserve the exact quickstart commands, environment note, copy button, installation guide, host matrix, releases, and repository routes. Render installation as the primary button, host matrix as the secondary button, and releases/repository as secondary text links; do not hardcode any of these localized URLs in the template. Use `install_link_*` for the product-panel primary action and `quickstart_link_*` only for the installation-guide action inside the quickstart card; they are distinct actions even when their URLs coincide.
- Keep `id="run-with-installers"` exactly once on the OmAgents quickstart wrapper for backward-compatible deep links.

**Steward**

- Kicker: `02 / MAINTENANCE PLANE · DESIGN PHASE`
- Title: `Repositories that keep moving.`
- Body: `A self-hosted, single-machine maintenance agent designed for explicitly allowlisted repositories on GitHub, Gitea, and GitLab. Sandboxed Pi workers prepare changes; a trusted publisher validates every write; people retain approval and merge authority.`
- Prominent status: `Runtime not implemented. The approved design, implementation plan, and runbooks are available now.`
- Actions: localized Steward overview as the primary button, canonical design spec as the secondary button, and implementation plan, runbooks directory, and repository as secondary text links. Define every label/URL in localized front matter; do not hardcode them in the template. There is no install command, copyable fake status command, version badge, or “Get started now” wording.

### 9.5 OmAgents capability section

Retain the four existing capability cards:

1. 31 language-neutral skills.
2. Four explicit host integrations.
3. Inspectable background jobs.
4. Deep Research and code intelligence.

Fold any non-duplicative information from the old release cards into these cards. The section eyebrow becomes `OMAGENTS · AVAILABLE`; existing technical claims and links remain unchanged unless a product-source comparison finds drift.

### 9.6 Steward workflow and safeguards

Section title: **`A maintenance loop with brakes built in.`**

Section lede: **`The approved design keeps workers untrusted, CI on the git platform, and publication fail-closed. Automation can prepare a change and move it to ready for review; it cannot approve or merge it.`**

Five ordered steps:

1. **Authorize** — a verified repository writer/maintainer applies the configured label; the design rechecks authorization and content provenance.
2. **Work in a sandbox** — a Pi RPC worker prepares a bounded patch without SCM or daemon credentials.
3. **Validate and publish a draft** — the daemon-side Publisher performs fresh validation and creates/updates the draft change request.
4. **Observe platform CI** — native platform CI executes externally; the design reads results/logs and permits only bounded repair attempts on the same branch.
5. **Human review and merge** — fresh green checks plus the ready validator can lead to ready-for-review; approval and merge remain human actions.

Four safeguard cards:

- **Untrusted worker, trusted publisher.**
- **Platform CI stays external.**
- **Fail-closed publication.**
- **Draft only, human merge.**

These are presented as approved design invariants, not verified runtime behavior.

### 9.7 Shared principles

Section title: **`Different boundaries. The same discipline.`**

Three cards replace the OmAgents-only “Why” section:

1. **Native where it matters** — OmAgents preserves host tools and interfaces; Steward’s design uses Pi and the git platform’s native change-request and CI surfaces.
2. **State you can inspect** — OmAgents exposes durable/scoped job state on supported hosts; Steward’s design uses work-keyed tickets, idempotency, and recovery.
3. **Deterministic guardrails** — code owns budgets, validation, and state transitions; uncertain or unauthorized Steward publication stops instead of guessing.

Do not add a fourth vague marketing card. If a principle cannot be grounded in both sources, it does not belong in this section.

### 9.8 Ecosystem, documentation, and final CTA

**Ecosystem title:** `Bring your host. Bring your git platform.`

- Reuse the four current OmAgents host cards under `AVAILABLE HOST INTEGRATIONS`.
- Add GitHub, Gitea, and GitLab cards under `DESIGNED PROVIDER INTEGRATIONS`.
- Provider cards describe their role in the approved design, not current support. The explicit allowlist and external-CI boundary remain visible in the lede.

**Documentation:** use four balanced cards:

1. OmAgents installation and hosts.
2. OmAgents capabilities and research (link to localized docs index or the most relevant existing topic).
3. Steward overview and approved design (one button to the localized Steward topic, which already links the canonical spec, plan, runbooks, and repository).
4. Security and operating boundaries (one button to the existing localized security topic; Steward-specific safeguards are already covered by `#maintenance-loop` and the Steward overview). Do not imply a second link in card prose without defining a second action field.

**Final CTA title:** `Start where your work is.`

- Primary: `Install OmAgents`.
- Secondary: `Explore Steward`.
- Tertiary/text link: `View both projects on GitHub` → `https://github.com/omagents`.

## 10. Site-shell integration

Homepage-only changes are insufficient for a two-project website.

### Navigation

Keep the brand as the OmAgents organization umbrella. Replace the current top-level `Releases` **link** with a `Projects` dropdown so the number of top-level items does not grow:

- OmAgents → localized `/#omagents` equivalent.
- Steward → localized Steward topic, with localized `Design phase` text.
- OmAgents releases → existing releases URL.
- OmAgents source and Steward source → their canonical repositories.

The existing Docs, Guides, Research, and Operations destinations remain. Mobile uses the same disclosure behavior and does not add overflow. Add localized `projects` and related accessibility labels in `_data/nav.yml`; do not hardcode English UI labels in `default.html`.

### Footer and metadata

- Update all five `footer_blurb` strings to mention OmAgents capabilities and Steward’s design-phase repository maintenance role.
- Keep the existing OmAgents, Steward, website, and organization repository links.
- Update homepage meta descriptions and `config.toml` fallback description to mention both projects without claiming Steward is released.
- Keep `config.toml` site title `OmAgents` as the organization umbrella.
- Update `static/img/omagents-banner.svg` as the editable source for a shared social preview containing `OmAgents`, `Steward`, and `Build beyond the prompt.` Change its canvas to 1200×630 (2:1) and update its accessible label to include both projects. Do not put a mutable version, `LIVE`, or runtime status in the image.
- Publish a committed `static/img/omagents-banner.png` rendered from that SVG at exactly 1200×630; social consumers have inconsistent SVG support. Reference `/img/omagents-banner.png` from `og:image`, not the SVG. Asset generation is a one-time author action with the renderer recorded in the implementation report, not a new runtime or CI dependency.
- Add `twitter:card = summary_large_image`, `og:image:type = image/png`, `og:image:width = 1200`, `og:image:height = 630`, and `og:image:alt` plus `twitter:image:alt` containing both product names. Use one canonical English `Build beyond the prompt.` tagline in the shared image rather than claiming that English is language-neutral; metadata alt text may be localized where practical.

## 11. Front-matter and template contract

Do not use `hero_slides`, tab panels, `aria-selected`, or a home hero slider. Use stable, server-rendered product objects and repeated cards. Exact naming may be refined slightly by the builder, but the data boundaries below are required.

```toml
[extra.hero]
eyebrow = "OMAGENTS PROJECTS · OPEN AGENT INFRASTRUCTURE"
title = "Build beyond the prompt."
subtitle = "Capabilities for your agents. Momentum for your repositories."
description = "..."
primary_text = "Install OmAgents"
primary_url = "/topics/install/"
secondary_text = "Explore Steward"
secondary_url = "/topics/steward/"
map_label = "SYSTEM MAP · CONCEPT"
map_caption = "Two independent projects..."

[extra.omagents]
name = "OmAgents"
status = "Available"
kicker = "Capability plane"
title = "Your host. More capable."
description = "..."
hosts = ["OpenCode", "Codex", "DeepSeek Harness", "Pi"]
capabilities = ["31 skills", "MCP", "Durable jobs", "Deep Research", "Shared LSP"]
quickstart_eyebrow = "Quick start"
quickstart_title = "Install OmAgents for your host"
quickstart_note = "..."
quickstart_command = '''# OpenCode
npx @omagents/omagents

# Codex
npx @omagents/omagents-codex

# DeepSeek Harness
dsh plugin --profile web add @omagents/omagents-dsh

# Pi
npx @omagents/omagents-pi'''
quickstart_endpoint_note = "..."
quickstart_link_text = "Installation guide"
quickstart_link_url = "/topics/install/"
install_link_text = "Install OmAgents"
install_link_url = "/topics/install/"
hosts_link_text = "Hosts and support matrix"
hosts_link_url = "/topics/hosts/"
releases_link_text = "Releases"
releases_link_url = "https://github.com/omagents/omagents/releases"
repository_link_text = "OmAgents on GitHub"
repository_link_url = "https://github.com/omagents/omagents"
version = "0.29.0"

[extra.steward]
name = "Steward"
status = "Design phase"
kicker = "Maintenance plane"
title = "Repositories that keep moving."
description = "..."
status_note = "Runtime not implemented. The approved design, implementation plan, and runbooks are available now."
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

[[extra.steward_steps]]
title = "Authorize"
description = "..."

[[extra.steward_safeguards]]
title = "Platform CI stays external"
description = "..."

[[extra.shared_principles]]
title = "Native where it matters"
description = "..."

[[extra.provider_cards]]
title = "GitHub"
description = "Designed provider integration; runtime not implemented."
```

Retain localized arrays for existing capabilities and host cards. Replace `extra.why` with `shared_principles`; remove `release_cards` only after their unique content and release link are represented elsewhere. All five home files must expose exactly the same keys and array lengths. Handle locale-specific line breaking in CSS through the document language, not through extra language-only content fields.

### Semantic template outline

```html
<main>
  <section class="home-hero" aria-labelledby="home-hero-title">
    <!-- one h1; two CTAs; two visible status labels -->
    <figure class="home-system-map" aria-labelledby="system-map-title"
            aria-describedby="system-map-caption">
      <!-- semantic product tracks and decorative, hidden connectors -->
      <figcaption id="system-map-caption">...</figcaption>
    </figure>
  </section>
  <section id="projects" aria-labelledby="projects-title">...</section>
  <section id="capabilities" aria-labelledby="capabilities-title">...</section>
  <section id="maintenance-loop" aria-labelledby="maintenance-title">...</section>
  <section id="principles" aria-labelledby="principles-title">...</section>
  <section id="ecosystem" aria-labelledby="ecosystem-title">...</section>
  <section id="documentation" aria-labelledby="documentation-title">...</section>
  <section class="home-cta" aria-labelledby="home-cta-title">...</section>
</main>
```

Use one H1 and logical H2/H3 nesting. Every `aria-labelledby`/`aria-describedby` target must exist and have localized text; where a section has no visible heading, provide a localized `.sr-only` H2 rather than dropping the accessible name. Product map content must not exist only in SVG text or CSS generated content. External repository/spec links use `target="_blank" rel="noopener noreferrer"` consistently with the current shell; internal links do not open new tabs.

## 12. File-level implementation blueprint

| File | Required change |
| --- | --- |
| `content/_index.md` and four localized home indexes | Replace hero/quickstart/release/OmAgents-only lower content with the unified contract; preserve exact commands and valid localized URLs |
| `templates/index.html` | Render unified hero, two-track map, product entry panels, Steward loop/safeguards, shared principles, combined ecosystem, balanced docs and CTA |
| `templates/default.html` | Replace Releases slot with localized Projects dropdown; preserve existing navigation and footer structure |
| `templates/includes/head.html` | Reference the PNG social image and add its dimensions/type/card/alt metadata; no carousel or animation script |
| `sass/_site.scss` | Add system-map, product-track, Steward-loop, status, responsive, reduced-motion, contrast, and locale-sensitive rules; remove dead old hero/release rules only after template migration |
| `_data/nav.yml` | Add five-language Projects UI strings and update five footer descriptions |
| `config.toml` | Update fallback description to include both projects accurately |
| `static/img/omagents-banner.svg` | Editable 1200×630 shared social-preview source; no live/version claim |
| `static/img/omagents-banner.png` | New committed 1200×630 PNG used by social metadata; generated from the SVG with no runtime dependency |
| `static/assets/js/copy-code.js` | Prefer no change. If the quickstart wrapper class changes, extend the selector without removing `.home-quickstart-code` compatibility |
| `build/test_docs_examples.py` | Add structural/front-matter/generated-HTML checks described below |
| `README.md` | Update the homepage description only if its implementation summary becomes stale |

Do not add `home-hero-slider.js`. Do not add package-manager files solely for animation or testing. The old carousel plan remains as superseded history and must not be implemented.

## 13. Verification design

### 13.1 Required repository gates

Run in this order after implementation:

```sh
zola build
python3 build/check_links.py
python3 build/test_docs_examples.py
```

If a command is not run, report it as **not verified**, never as passed. This design task does not claim these implementation gates have run.

### 13.2 Static and generated-HTML checks

Using Python standard-library TOML/HTML parsing where practical, assert for all five homepages:

- Exactly one H1 and unique element IDs.
- The `.home-hero` itself contains both product names, both map tracks, and both maturity states in the initial server-rendered HTML; neither product track is inside a tab panel, hidden slide, or JS-only template. Global string presence is not sufficient because the header/footer already contain both names.
- The hero precedes section order `#projects`, `#capabilities`, `#maintenance-loop`, `#principles`, `#ecosystem`, `#documentation`.
- `#omagents`, `#steward`, and one `#run-with-installers` exist; each product panel contains its own name and actions, and all required localized action URLs are present.
- Within their respective hero/product contexts, OmAgents has `Available`/localized equivalent and Steward has `Design phase`/localized equivalent plus `Runtime not implemented`/localized equivalent.
- The Steward loop is explicitly labeled as designed and ends in human review/merge.
- The exact four OmAgents commands remain. Compare front-matter command content against the expected command sequence rather than merely checking for `npx`.
- No `data-hero-slider` or `hero_slides` appears anywhere. Within `[extra.steward]`, Steward steps/safeguards/provider cards, and generated `#steward`/`#maintenance-loop`, assert no `pip install steward`, `npx steward`, `$ steward --status`, `Steward is built on OmAgents`, or `@omagents/omagents-pi`; do not run the package-name assertion against the OmAgents install block.
- Within Steward capability/provider descriptions, GitHub, Gitea, and GitLab are always attached to designed-integration language, not released-support language. Repository/navigation/footer links are explicitly outside this assertion.
- Localized front-matter keys and required array counts match English exactly; no empty new translation fields or language-only keys exist.
- Internal product/docs links resolve to the correct localized routes; external links use the canonical repositories and current dated spec/plan paths.
- The social PNG exists at 1200×630, social metadata references it with the correct dimensions/type, and the social alt text plus meta description include both projects without a live/runtime claim.
- No new external runtime script, stylesheet/font, DOM image, telemetry, or API request is introduced. Canonical/Open Graph metadata URLs are not counted as browser runtime asset requests.

A source-only test is insufficient for visibility, duplicate-ID, semantic-order, and design-phase-context assertions; inspect `public/` after Zola builds it. These tests enforce internal consistency, not live product status: the canonical-`main` fact review in sections 3 and 15 remains a required manual implementation gate because sibling repositories are not available to website CI.

### 13.3 Browser/manual acceptance matrix

Use a real browser when implementation begins; unavailable browser checks are reported as not verified.

- Viewports: 1440×900, 1280×800, 1024×768, 768×1024, 390×844, and 320px width.
- Languages: EN, ZH-CN, JA, KO, TR; specifically inspect long CTAs, CJK line breaks, Turkish text expansion, code overflow, and status labels.
- Keyboard/touch: logical tab order, visible focus, Projects disclosure, all CTAs, code copy, and homepage interactive targets at least 44×44 CSS px where the layout permits; no keyboard trap or focus-dependent reveal.
- JavaScript disabled: both products, map labels, Steward status, workflow, and all links remain readable.
- Reduced motion: no reveal/pulse/hover motion; no content remains at opacity zero.
- Zoom: 200% browser zoom without clipped content or two-dimensional page scrolling; the explicitly allowed horizontal scrolling inside install code blocks is the only exception.
- Copy: each of the four OmAgents install commands remains selectable; the copy button copies the intended block and announces success/failure as before.
- Screen-reader semantics: one H1, named sections, meaningful figure caption, ordered workflow, decorative SVG hidden.
- Visual continuity: no carousel jump, layout shift during animation, independent panel scrollbar, or abrupt product-theme change.
- Network/performance: no new third-party requests; no animation-induced layout thrashing. If Lighthouse/Web Vitals are measured, record the actual environment and numbers; do not claim a score in advance.

## 14. Acceptance criteria

1. A first-time visitor can identify both projects, what each is for, and that OmAgents is available while Steward is in design phase without clicking or scrolling through a carousel.
2. The hero presents a single coherent proposition and both product tracks; it does not imply an OmAgents→Steward runtime dependency.
3. The OmAgents installation path and exact commands remain intact and immediately usable.
4. Steward has prominent overview/design/plan/runbooks/repository routes and no installer, fake terminal, release badge, live status, or autonomous-merge implication.
5. Every lower homepage section participates in the unified narrative: product actions, OmAgents depth, Steward depth, shared principles, combined ecosystem, balanced docs, and dual CTA.
6. The site feels future-facing through real architecture, technical typography, controlled connectors, and precise status language rather than hype or heavy effects.
7. All five homepages and all new site-shell UI strings ship together with equivalent meaning and valid localized links.
8. Keyboard, screen-reader, reduced-motion, JavaScript-disabled, mobile, zoom, and overflow behavior meet the checks above.
9. No new frontend framework, remote runtime asset, telemetry request, or autoplay behavior is introduced.
10. The three declared repository gates pass during implementation, or any unrun/failing gate is explicitly reported.

## 15. Rollout and future status migration

Implement as one reviewed website change, with local commits allowed in this order but no partial-language deployment:

1. **Canonical fact gate:** re-read canonical `main` product metadata/README/status sources, record the checked commit IDs, and apply section 15 first if the public status changed. Confirm the OmAgents version and exact install commands and Steward's published maturity independently of local feature branches.
2. **Content and semantic structure:** migrate all five front-matter files and the homepage template with static styling; validate facts and links, including every front-matter action defined in section 11.
3. **Shared visual system:** add map, workflow, status, responsive, and reduced-motion styling; verify the no-animation version first.
4. **Site shell:** Projects navigation, footer/meta descriptions, and 1200×630 SVG/PNG social assets.
5. **Verification and review:** generated-HTML checks, browser matrix, final canonical-source fact review, and final design review.

When Steward later gains a runtime, perform a separate coordinated documentation change. Replace every design-phase status and designed-provider label from the Steward source of truth; only then add a verified quickstart. Update hero, product panel, workflow wording, ecosystem, navigation status, metadata, tests, and all five languages together. Do not merely swap one badge while leaving design-phase copy elsewhere.

## 16. Decisions left to the builder

The builder may decide:

- exact connector SVG/CSS geometry, spacing tokens, and whether the wide product section is 7/5 or stacked;
- precise animation durations within the stated bounds;
- final Japanese/Korean/Turkish wording with fluent review, provided semantic distinctions remain intact;
- the smallest standard-library test helpers needed for generated-HTML assertions;
- which already-available local renderer produces the committed social PNG, provided the source/output dimensions and lack of a new runtime dependency remain unchanged.

The builder may not change the selected narrative, hide either product, weaken status/safety language, introduce a package dependency claim, or ship only a subset of languages without returning to design review.
