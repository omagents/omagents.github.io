# Unified OmAgents + Steward Homepage Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Replace the OmAgents-only homepage and proposed carousel with one five-language, server-rendered OmAgents + Steward experience that is technically expressive, accessible, and honest about product maturity.

**Architecture:** Keep Zola and the existing site shell. Use localized TOML front matter and semantic HTML for all meaningful content, SCSS plus decorative HTML/SVG connectors for the technical visual system, and no new homepage JavaScript. Python standard-library tests inspect both source contracts and generated HTML; Playwright supplies real-browser evidence after the static gates pass.

**Tech Stack:** Zola 0.23.6, TOML, Tera templates, SCSS, Python 3.11+ (`unittest`, `tomllib`, `html.parser`), existing copy-code JavaScript, Playwright for verification, one committed 1200×630 PNG rendered from SVG with Pillow/browser tooling.

**Spec:** `docs/specs/2026-12-27-unified-homepage-design.md`

## Global Constraints

- OmAgents is available at 0.29.0; its four install commands remain byte-for-byte unchanged.
- Canonical `main`, not a local feature branch, controls public status. Recheck and record OmAgents and Steward source commits before content migration and again before completion.
- Steward remains `Design phase` / `Runtime not implemented` unless canonical `main` changes; never invent an OmAgents package dependency or a Steward installer/live status.
- All five homepages ship together with identical front-matter keys and array lengths and complete localized prose/actions/accessibility labels.
- No carousel, tabs, autoplay, frontend framework, remote runtime asset, telemetry, fake terminal, or new homepage JavaScript.
- Preserve one `#run-with-installers`, existing localized documentation routes, native host boundaries, external platform CI, fail-closed publication, and human approve/merge authority.
- The default CSS state is visible. Honor reduced motion, no-JS reading, keyboard/focus behavior, 320px layouts, 200% zoom, and code-block-only horizontal overflow.
- Required implementation gates are `zola build`, `python3 build/check_links.py`, and `python3 build/test_docs_examples.py`; browser checks not actually run are reported as not verified.

## Review Focus

- Long JA/KO/TR/CJK and Turkish strings: no clipping, page-level horizontal overflow, or missing translation at 320px and 200% zoom (Tasks 1, 2, and 4).
- CSS/JS-disabled and reduced-motion input: both product tracks, statuses, workflows, and actions remain visible in DOM order with no zero-opacity trap (Tasks 2 and 4).
- Steward design-phase content beside real OmAgents commands: no fake CLI, released-provider implication, package dependency, CI ownership, or automatic merge claim (Tasks 1 and 4).
- Navigation/social consumers: localized Projects links resolve and the 1200×630 PNG—not the legacy 1280×320 SVG—is referenced with complete metadata (Task 3).
- Real keyboard/touch/clipboard use: logical focus order, working Projects disclosure and copy button, no invisible focusable content, and no layout shift (Task 4).

---

### Task 1: Five-language semantic homepage and source/generated contracts

**Files:**
- Modify: `content/_index.md`, `content/zh-cn/_index.md`, `content/ja/_index.md`, `content/ko/_index.md`, `content/tr/_index.md`
- Modify: `templates/index.html`
- Test: `build/test_docs_examples.py`

**Interfaces:**
- Consumes: the spec's `[extra.hero]`, `[extra.omagents]`, `[extra.steward]`, `steward_steps`, `steward_safeguards`, `shared_principles`, `provider_cards`, existing capabilities/hosts/docs data, and localized URL conventions.
- Produces: one `.home-hero`, `#projects` containing `#omagents` and `#steward`, `#capabilities`, `#maintenance-loop`, `#principles`, `#ecosystem`, `#documentation`, one `#run-with-installers`, and identical recursive front-matter shape in all five languages.

- [ ] **Step 1: Record the canonical fact gate**

Run `git -C /home/duanhongyi/Sources/omagents/omagents rev-parse main`, `git -C /home/duanhongyi/Sources/omagents/steward rev-parse main`, inspect canonical package/status text, and write the commit IDs plus 0.29.0/design-phase findings into the execution ledger. Expected: OmAgents 0.29.0; Steward canonical `main` remains runtime-not-implemented; otherwise apply the spec's status migration before continuing.

- [ ] **Step 2: Write failing front-matter tests**

Add `test_unified_homepage_frontmatter_contract` using `tomllib`. Assert exact recursive key/array shape against English; nonempty values; localized install/Steward/docs URLs; distinct `install_link_*` and `quickstart_link_*`; all OmAgents and Steward action labels/URLs; `quickstart_eyebrow`; version 0.29.0; exact four-command string; five Steward steps, four safeguards, three shared principles, and three provider cards. Scope fake-CLI/dependency/provider assertions to Steward data only.

Run `python3 build/test_docs_examples.py -v`. Expected: the new test FAILS on missing unified keys; the original six tests pass.

- [ ] **Step 3: Write failing generated-HTML tests**

Build the old site once with Zola, then add tests that parse each generated localized home. Assert one H1, unique IDs, hero-scoped dual product names/statuses/two tracks, section order, product-scoped actions and design notices, ordered workflow ending in human review/merge, no tab/slider/JS-only product content, and exactly one `#run-with-installers`. Add standard-library helpers for scoped tag text and IDs rather than global substring-only assertions.

Run `python3 build/test_docs_examples.py -v`. Expected: the new generated-structure test FAILS because `.home-system-map`, unified sections, and Steward content are absent.

- [ ] **Step 4: Implement all five localized content files**

Replace legacy hero/quickstart/release/why data with the complete unified contract. Reuse unchanged localized capabilities/host translations. Author complete EN/ZH/JA/KO/TR hero, product, workflow, safeguards, shared-principle, ecosystem, documentation, CTA, status, and accessibility text. Preserve exact commands, endpoint notes, internal routes, canonical repositories, Steward spec/plan/runbooks links, and the explicit no-package-dependency caption.

- [ ] **Step 5: Implement the semantic Zola template**

Render one H1 and two hero CTAs; a `<figure class="home-system-map">` with two visible semantic tracks, decorative `aria-hidden` connectors, and a caption; visible product panels; existing OmAgents capability cards; a semantic `<ol>` Steward loop plus safeguards; shared principles; host/provider ecosystem; four documentation cards; and a dual-product final CTA. Give every ARIA reference an existing localized target and every external spec/repository link `target="_blank" rel="noopener noreferrer"`.

- [ ] **Step 6: Build and run Task 1 tests**

Run `zola build && python3 build/test_docs_examples.py -v`. Expected: all source/generated homepage contracts and the original tests pass; no Tera/TOML error.

- [ ] **Step 7: Commit Task 1**

```bash
git add content templates/index.html build/test_docs_examples.py
git commit -m "feat: unify homepage content across five languages"
```

### Task 2: Technical visual system and responsive/reduced-motion styling

**Files:**
- Modify: `sass/_site.scss`
- Test: `build/test_docs_examples.py`

**Interfaces:**
- Consumes: Task 1's `.home-system-map`, product-track/panel, `.home-steward-loop`, status, workflow, and section classes.
- Produces: responsive system-map/workflow styling, blue/emerald product tracks, visible-by-default progressive motion, and no-JS/reduced-motion behavior without changing semantic markup.

- [ ] **Step 1: Write failing visual-contract tests**

Assert SCSS/generated CSS contains the Task 1 component selectors; a faint grid/topology treatment; responsive single-column rules; `@media (prefers-reduced-motion: no-preference)` for opt-in reveal/connector motion; `@media (prefers-reduced-motion: reduce)` with animation/transition disabled and opacity restored; no `home-hero-slider.js` or remote runtime dependency; and code-block-contained overflow.

Run `zola build && python3 build/test_docs_examples.py -v`. Expected: the new visual test FAILS on the missing system-map/workflow/motion rules.

- [ ] **Step 2: Implement SCSS**

Use the existing charcoal, blue, and emerald tokens; Open Sans/Fira Mono; a restrained 48–64px hero grid; HTML node cards and `aria-hidden` connector lines; responsive map/workflow layouts; 44px CTA targets where layout permits; visible focus; locale-aware heading/line-break rules; code-only horizontal scrolling; and static-first styles. Limit animations to transform/opacity, opt them into `no-preference`, and fully disable them under `reduce`.

- [ ] **Step 3: Build and run Task 2 tests**

Run `zola build && python3 build/test_docs_examples.py -v`. Expected: all tests pass and compiled CSS contains the visual contract.

- [ ] **Step 4: Commit Task 2**

```bash
git add sass/_site.scss build/test_docs_examples.py
git commit -m "feat: add unified homepage system-map visual language"
```

### Task 3: Projects navigation, dual-product metadata, and social assets

**Files:**
- Modify: `_data/nav.yml`, `templates/default.html`, `templates/includes/head.html`, `config.toml`, `static/img/omagents-banner.svg`, `README.md` if its implementation summary is stale
- Create: `static/img/omagents-banner.png`
- Test: `build/test_docs_examples.py`

**Interfaces:**
- Consumes: Task 1 localized home anchors and Steward topics, existing dropdown/footer patterns, `lang_ctx.home`, canonical repositories, and the current head metadata.
- Produces: a localized Projects dropdown replacing only the Releases top-level link, dual-product footer/meta descriptions, and `og:image="/img/omagents-banner.png"` with PNG dimensions/type/card/alt metadata.

- [ ] **Step 1: Write failing shell/social tests**

Assert all five `nav.yml` UI sets contain Projects labels and dual-product footer blurbs; generated home and representative docs pages expose the Projects disclosure and correct localized OmAgents/Steward/release/source links; `config.toml` and home descriptions mention both products without claiming a Steward release; social metadata references the PNG with 1200×630 dimensions, PNG type, `summary_large_image`, and dual-product `og:image:alt`/`twitter:image:alt`; the SVG source is 1200×630 and the PNG signature/IHDR dimensions match.

Run `zola build && python3 build/test_docs_examples.py -v`. Expected: shell/social tests FAIL on missing Projects labels, PNG, and metadata.

- [ ] **Step 2: Implement navigation and metadata**

Add five-language Projects UI strings and footer blurbs. Replace the Releases link with a dropdown containing OmAgents home `#omagents`, localized Steward overview with design-phase text, OmAgents releases, and both source repositories. Preserve all other nav/footer behavior. Update site/home descriptions and add complete social tags without external runtime assets.

- [ ] **Step 3: Render the social image**

Redraw `omagents-banner.svg` at 1200×630 with both product names and the canonical English `Build beyond the prompt.` tagline. Use the installed Playwright Chromium to render the local SVG and capture the exact 1200×630 PNG (Pillow may verify/crop only, not upscale a legacy asset). Record the renderer and dimensions in the implementation report. Do not add a runtime generation dependency.

- [ ] **Step 4: Build and run Task 3 tests**

Run `zola build && python3 build/test_docs_examples.py -v && python3 build/check_links.py`. Expected: all tests and internal links pass.

- [ ] **Step 5: Commit Task 3**

```bash
git add _data/nav.yml templates/default.html templates/includes/head.html config.toml static/img/omagents-banner.svg static/img/omagents-banner.png build/test_docs_examples.py README.md
git commit -m "feat: integrate projects navigation and social metadata"
```

### Task 4: Browser matrix, final gates, and implementation evidence

**Files:**
- Create: `docs/reports/2026-12-27-unified-homepage-implementation.md`
- Modify: only files needed for test-reproduced defects found during verification

**Interfaces:**
- Consumes: all Task 1–3 source/generated contracts and the running Zola site.
- Produces: recorded browser/build/link/test evidence, canonical-source recheck, final review package, and a releasable branch.

- [ ] **Step 1: Run the real-browser matrix**

Serve the built site locally. With installed Playwright Chromium inspect all five homepages at 1440×900 and 390×844, plus EN and ZH at 1280×800, 1024×768, 768×1024, and 320px. Assert no document horizontal overflow, visible hero tracks/statuses/product sections, correct section order, working internal CTAs and Projects disclosure, no invisible focusable elements, and 44px CTA targets where applicable. Test 200% zoom, JavaScript disabled, reduced motion, keyboard focus/order, and clipboard success. Save screenshots and console/page-error results in the execution workspace, not as published site assets.

Expected: every executed assertion passes. Any production fix first gets a focused static/browser test that fails for the observed defect, then passes after the minimal fix.

- [ ] **Step 2: Recheck canonical product facts and run every repository gate**

Record fresh canonical `main` commit IDs and product status. Run:

```sh
zola build
python3 build/check_links.py
python3 build/test_docs_examples.py -v
```

Expected: all commands exit 0. Run the browser suite again after any fix. Do not claim unrun checks.

- [ ] **Step 3: Write the implementation report and commit verification fixes**

Record architecture/copy decisions, canonical commits, exact commands/results, Playwright browser/version/viewports, accessibility/no-JS/reduced-motion/clipboard results, PNG renderer/dimensions, screenshots location, and remaining unverified limits. Commit any test-reproduced fixes and the report with `test: verify unified homepage experience` or `fix: ...` as appropriate.

- [ ] **Step 4: Run the whole-branch fresh review and resolve its gate**

Generate the executing-plans review package from the branch merge base through HEAD. Dispatch one fresh reviewer with the spec, plan, review focus, ledger rulings, and verification report. Re-grade findings by user effect. Fix Critical/Important findings in one RED→GREEN pass and rerun all gates; ledger any Minor deferrals or explicit rulings without hiding them.

- [ ] **Step 5: Finish and push only after final verification**

Use the finishing-a-development-branch workflow. The user has authorized pushing after completion, but no push occurs until the final suite, browser checks, and review gate are green and the working tree contains only intentionally untracked review scratch outside the branch.
