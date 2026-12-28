# OpenStor-style automatic product carousel design

- **Status:** Approved user direction for implementation
- **Date:** 2026-12-28
- **Supersedes:** the static product-stage presentation in `2026-12-28-product-stage-homepage-design.md`
- **Visual authority:** the original `openstor/website` `home-hero-grid` and original section rhythm, not a new visual system

## 1. Intent

Restore the original OpenStor-derived homepage appearance: a large product name, left-side product copy/actions/badges, right-side quickstart terminal, then release, capabilities, principles, runtime, documentation, and CTA sections in the original order. Within that exact visual frame, OmAgents and Steward alternate automatically as the organization's two flagship products.

The change is not another abstract architecture redesign. The terminal remains the visual and functional center, while the lower sections mix both products without merging their documentation.

## 2. Required outcome

### Original visual frame

Each slide is a real `home-hero-grid`:

- Left: eyebrow, large product name (`OmAgents` or `Steward`), product title, description, actions, and badges.
- Right: the original rounded quickstart terminal with the same padding, border, shadow, code typography, copy button, and guide action.
- Desktop uses the original `1.15fr / 0.85fr` grid proportions at 1280px and above. The user's equality concern is addressed by giving each product the same complete stage, not by making the terminal smaller or removing it.
- Below the original 1280px breakpoint, the grid becomes one column. Enhanced slides share one grid row, so the larger slide reserves a stable height and automatic/manual changes never move following content. Without JavaScript, both slides remain in document flow.
- Dots sit below the hero grid and indicate the active product. They are clickable anchors with accessible labels, not decorative images.

### OmAgents slide

- Eyebrow: `01 / CAPABILITY PLANE`.
- H1: `OmAgents`.
- Subtitle: `Your host. More capable.`
- Description: the existing concise MIT/native-host explanation.
- Actions: Install OmAgents, Hosts and support matrix, Documentation.
- Badges: `31 skills`, `MCP`, `Durable jobs`, `Deep Research`, `Shared LSP`.
- Terminal: `Quick start · INSTALL`, `OMAGENTS v0.29.0`, the exact four existing install commands and environment note.

### Steward slide

- Eyebrow: `02 / MAINTENANCE PLANE`.
- H1: `Steward`.
- Subtitle: `Repositories that keep moving.`
- Description: self-hosted single-machine maintenance designed for explicitly allowlisted repositories on GitHub, Gitea, and GitLab, with sandboxed Pi workers, trusted publication, and human approval/merge.
- Actions: Read Steward overview, Design spec, Repository.
- Badges: `Design phase`, `Self-hosted`, `Podman sandbox`, `GitHub / Gitea / GitLab`, `Draft PR/MR`, `Human review`.
- Terminal: `DESIGN BLUEPRINT · config/steward.yaml`, a dedicated localized `Runtime not implemented` badge, and the exact approved YAML shape. It is not a running session or an implemented CLI.

## 3. Automatic carousel behavior

Use one small controller, `static/assets/js/home-product-carousel.js`, replacing the current manual-only controller.

- Automatic alternation every 7 seconds. OmAgents is the initial slide.
- Both copy and terminal switch atomically. Dots show `aria-selected`/`aria-current` and allow direct selection.
- Support ArrowLeft, ArrowRight, Home, and End without moving focus during timed changes.
- Autoplay pauses on hero hover, focus inside the hero, and document hidden. Hover and focus pause states are independent; clearing one must not resume the timer while the other remains active. It resumes on mouseleave, focus leaving the hero, and visible document. Page lifecycle events stop/restart the timer safely.
- There is no Pause/Play control. Automatic changes never move focus.
- `prefers-reduced-motion` disables autoplay and transitions from the outset. Manual selection remains available.
- No autoplay when JavaScript is unavailable; both slides and dot anchors remain usable in document order. Static markup does not put `tabindex="-1"` on the Steward tab/dot.
- No timer survives page hide/unload or controller destruction. No remote content or front-matter `innerHTML` rendering.

## 4. Lower homepage content

Retain the original OpenStor section order and visual classes:

1. **Latest from the projects:** three cards—OmAgents 0.29.0 availability, Steward approved design, and the shared native integration direction.
2. **Capabilities:** four cards mixing OmAgents skills/MCP/jobs/research/LSP with Steward sandboxed maintenance and fail-closed publication.
3. **Why the OmAgents organization:** native workflows, inspectable state, and deterministic/human-controlled guardrails.
4. **Runtime and integrations:** the four existing OmAgents host cards with an emerald banner linking Steward providers and docs.
5. **Documentation:** exactly two equal cards, OmAgents Documentation and Steward Documentation.
6. **Final CTA:** Install OmAgents, Explore Steward, and the organization source.

The previous standalone abstract system map, 7/5 product grid, and manual-only product-stage presentation are removed.

## 5. Documentation and menu boundaries

- Keep `/topics/` as an OmAgents-only index and `/topics/steward/` as the Steward documentation home, including their mutually exclusive sidebars and canonical links.
- Keep `/topics/steward/` content and all existing topic URLs unchanged.
- Change the top Projects dropdown into exactly two labeled groups:
  - **OMAGENTS:** Documentation, Releases, Source.
  - **STEWARD:** Documentation, Design spec, Source.
- Preserve the existing top-level Docs, Guides, Research, and Operations menus. Do not merge these into a generic product menu.

## 6. Visual and accessibility constraints

- Preserve the original charcoal/blue/emerald palette, large product-title typography, terminal radii/shadow, badges, section cards, and spacing.
- Do not add a third accent color, live telemetry, fake terminal output, or remote runtime asset.
- Preserve no-JS mobile navigation, filled-button dark text for AA contrast, 44px controls, CJK breaking, JA/KO authorization wording, Turkish scoped meaning, social assets, and canonical links.
- Keep one H1, unique IDs, meaningful tablist/dots, natural mobile height, and an anchor offset so the sticky header never hides a slide title.
- Reduced motion is static from the beginning, with no automatic slide changes.

## 7. Verification

- Exact install/YAML data, localized badges/actions, and all five front-matter shapes.
- Automatic alternation, dot state, click/keyboard activation, independent pause on hover/focus/hidden, resume, and reduced-motion no-timer behavior. No Pause/Play control is rendered.
- No-JS content and keyboard access, both terminal copy buttons, no hidden focusable content, generic hero region naming, and stable mobile geometry across slide changes.
- Original OpenStor class structure and section order; no abstract system map or 7/5 product grid.
- Documentation index/sidebar split and the two Projects menu groups in all languages.
- Zola, links, Python tests, Pagefind, full Chromium matrix, screenshots, and independent internal review before merge and deployment.
