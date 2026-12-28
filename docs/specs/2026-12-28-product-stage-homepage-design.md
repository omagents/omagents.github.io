# Product-stage homepage and split documentation design

- **Status:** Approved direction for implementation
- **Date:** 2026-12-28
- **Supersedes:** the abstract two-track system-map presentation in `2026-12-27-unified-homepage-design.md`
- **User direction:** restore a real terminal through synchronized product slides, make both product areas exactly equal, and keep documentation separated by product

## 1. Why this revision exists

The current deployed page overemphasizes conceptual topology. Its system map and lower repeated sections make the page long and abstract, while the useful OmAgents installation terminal is pushed down. The 7/5 product grid also gives OmAgents more visual weight than Steward. The documentation index still iterates every navigation section, so `/topics/` mixes OmAgents and Steward despite the intended product boundary.

This revision replaces the abstract hero with a synchronized, manually controlled product carousel. Real commands and approved configuration—not animated architecture—provide the technical identity. Lower product panels become strictly equal and the documentation index is split by product without URL migrations.

## 2. Goals and non-goals

### Goals

- Put a real terminal back at the center of the initial desktop viewport.
- Give OmAgents and Steward equal 50/50 product slides and equal 50/50 mid-page product panels.
- Use one shared brand introduction and two complete, synchronized product stages rather than mutually exclusive product websites.
- Preserve exact OmAgents 0.29.0 install commands and an honest, useful Steward design-phase artifact.
- Shorten the homepage by removing duplicated capability/maintenance sections while retaining their essential content in the product matrices.
- Make `/topics/` an OmAgents-only documentation index and `/topics/steward/` the Steward documentation home in every language.
- Preserve all previous accessibility, localization, navigation, contrast, CJK, touch-target, metadata, and external-link fixes.

### Non-goals

- No automatic carousel rotation, product autoplay, or fake `steward --status` output.
- No migration of existing documentation URLs and no duplicated translations of code-coupled Steward specs/plans/runbooks.
- No new JavaScript framework, remote runtime asset, telemetry, or live-status claim.
- No implication that Steward is implemented, depends on an OmAgents package, runs repository CI, or approves/merges automatically.
- No full rewrite of the existing documentation topics.

## 3. Approved approaches

### Selected: synchronized product-stage carousel plus lightweight documentation split

A single H1 and short brand introduction sit above two equal product tabs. Each slide contains product copy and a matching terminal in a strict 50/50 grid. OmAgents is the default. Both product stages are complete and have equal visual weight.

`/topics/` filters out Steward. The existing `/topics/steward/` overview becomes the explicit Steward documentation home, retaining its canonical links to the spec, implementation plan, runbooks, repository, security, and contributing material.

### Rejected: permanently visible side-by-side terminals

Two simultaneous terminals remove the need for a carousel but compete for attention and make mobile reading excessively long. The selected approach retains equal stage dimensions while allowing one focused stage at a time. With JavaScript disabled, both stages remain visible in document order, so no content is lost.

### Rejected: separate `/omagents/` and `/steward/` documentation subtrees

A full route migration would require redirects, new five-language pages, and duplicated code-coupled documentation. Existing Steward overview URLs already provide the necessary documentation home, so this is unnecessary scope and risk.

## 4. Homepage structure

The page has six regions instead of the prior long sequence:

1. **Product-stage hero:** shared introduction, two equal product tabs, synchronized copy/terminal slides.
2. **Equal product panels:** `01 / CAPABILITY PLANE` and `02 / MAINTENANCE PLANE`, strictly half width and equal height on desktop.
3. **Shared principles:** three compact cards for native workflows, inspectable state, and deterministic guardrails.
4. **Ecosystem:** available OmAgents hosts and designed Steward providers, retaining their maturity labels.
5. **Documentation:** two equal cards, OmAgents Documentation and Steward Documentation.
6. **Final CTA:** install OmAgents or explore Steward, plus the organization source link.

The previous standalone `#capabilities` and `#maintenance-loop` sections are removed. OmAgents capability cards move into the left product panel. Steward's compact five-step designed workflow and four safeguards move into the right product panel. Their facts are not dropped.

## 5. Hero and terminal contract

### Shared introduction

- Keep `Build beyond the prompt.` as the single H1.
- Use a shorter, concrete description: OmAgents gives existing hosts durable capabilities; Steward is a design-phase maintenance agent for allowlisted repositories.
- Two tabs have equal width and display product name plus maturity: `OmAgents · Available` and `Steward · Design phase`.
- Do not show the old system map, flow pulses, or package-dependency disclaimer in the hero.

### OmAgents slide

- Product title, concise description, `Install OmAgents` and `Hosts and support matrix` actions.
- A terminal labeled `QUICK START · INSTALL` and `OMAGENTS v0.29.0` with the exact four commands and existing environment note.
- The existing quickstart copy behavior remains intact.

### Steward slide

- Product title, concise description, `Read Steward overview` and `Design spec` actions.
- A terminal labeled `DESIGN BLUEPRINT · config/steward.yaml` and `RUNTIME NOT IMPLEMENTED` with this approved configuration shape, localized only in its surrounding prose:

```yaml
# config/steward.yaml · approved design
version: 1

agent:
  runtime: pi-rpc
  sandbox: podman

repos:
  - url: https://github.com/openstor/openstor
    provider: github
    mode: draft-pr
    required_checks: [test]
    review: true
```

- The adjacent note explicitly says this is the approved configuration model, not a running session. It is not a fake installer or CLI result.

### Slide geometry

- Desktop (≥1024px): copy and terminal each occupy 50%; slide panels use the same minimum height determined by the tallest real content.
- Below 1024px: one column with copy before terminal; natural height, no forced whitespace.
- Both tab buttons occupy exactly half the available width on all viewports.
- Terminal cards use identical padding, border radius, code typography, minimum height, and 44px copy target.

## 6. Carousel behavior and accessibility

Use one small vanilla JavaScript file, `static/assets/js/home-product-carousel.js`, solely for accessible manual switching.

- Tabs are also anchors to their panels, so without JavaScript they scroll to content instead of becoming dead controls.
- Default active slide: OmAgents.
- On initialization, set `aria-selected`, roving `tabindex`, `.is-active`, `aria-hidden`, and `inert` consistently.
- Click, ArrowLeft, ArrowRight, Home, and End switch both copy and terminal atomically. Keyboard activation moves focus to the selected tab without stealing it on pointer click.
- Only the active slide is visible/interactive after enhancement. Hidden slides cannot receive focus.
- CSS hides inactive slides only under the root `js` class. Without JavaScript, both slides remain visible in source order and no panel is inert or `aria-hidden`.
- No timers, autoplay, history mutation, remote data, or innerHTML rendering of front-matter content.
- Respect `prefers-reduced-motion`; no content starts at permanent opacity zero.
- Preserve one H1, logical H2/H3 headings, named tablist/panels, unique IDs, visible focus, and one `#run-with-installers` on the OmAgents terminal.

## 7. Equal mid-page product panels

At desktop widths of 1024px and above:

```scss
.home-projects-grid {
  grid-template-columns: repeat(2, minmax(0, 1fr));
  align-items: stretch;
}

.home-product-panel {
  width: 100%;
  height: 100%;
}
```

- OmAgents: four existing capability cards in a 2×2 matrix; no second installation terminal.
- Steward: a compact five-title designed workflow plus four safeguards in a matching 2×2 matrix; no fake terminal.
- Panel headings, status labels, descriptions, matrix cells, and text-link rows share the same geometry.
- Browser checks assert both panel widths and heights differ by at most 1px at desktop sizes. Below 1024px they stack at natural height.

## 8. Documentation split

| Surface | Required behavior |
| --- | --- |
| `/` and localized homes | Shared product marketing and two equal documentation cards |
| `/topics/` and localized documentation indexes | OmAgents-only cards and description; no Steward card |
| Existing OmAgents topic pages | No content rewrites; sidebar excludes Steward |
| `/topics/steward/` and localized variants | Steward documentation home/overview; sidebar contains Steward only |
| Canonical GitHub spec/plan/runbooks | Remain code-coupled sources; no duplicated website translations |

Implementation details:

- `templates/docs.html` skips `item.id == "steward"` when rendering index cards.
- Documentation sidebar macros show only OmAgents sections except on the Steward page, where only the Steward section appears.
- The English index description removes `and Steward`; all other existing topic content and URLs remain unchanged.
- Homepage documentation cards become exactly two: one for OmAgents installation/capability topics and one for the Steward overview/design/plan/runbooks.
- Global search may remain unified; product-specific search filtering is out of scope.

## 9. Visual discipline

- Real commands/configuration are the visual centerpiece, not abstract architecture.
- Reduce grid/glow prominence; remove connector animations and the large system map.
- Use equal-weight blue and emerald accents, neutral surfaces, consistent border widths, and no green/blue dominance by saturation.
- Desktop H1 is approximately 56–64px; mobile uses responsive CJK-aware sizing without splitting `走出` or clipping JA.
- Keep section spacing compact enough to avoid a long marketing page. Do not reintroduce the old duplicated release/capability/maintenance bands.

## 10. Required verification

- TOML/front-matter parity and exact install/configuration content.
- Generated structure: one H1, unique IDs, synchronized slide markup, two equal documentation cards, no system map, no fake Steward CLI, and the required designed-workflow/human-merge text in the Steward product panel.
- Carousel source and generated behavior: correct ARIA state, keyboard switching, no-JS visibility, copy functionality in both terminals, no hidden focusable content, no layout jump.
- Desktop measurements: both product panels and both slide columns are exactly half width within 1px; panel heights match within 1px.
- Every language at 320px and 200% zoom, including ancestor-clipping checks and target-size checks.
- Existing gates: `zola build`, `python3 build/check_links.py`, `python3 build/test_docs_examples.py`, Pagefind, and the full Chromium matrix.
- Independent internal review before merge, with any Critical/Important findings fixed and re-verified before deployment.

## 11. Explicitly preserved fixes

The root `no-js`/`js` navigation fallback, dark filled-button text, 44px controls, Japanese normal breaking, Chinese `keep-all`, JA/KO authorization wording, Turkish scoped wording, independent safety assertions, social PNG metadata, canonical links, and all prior product-status distinctions must remain intact.
