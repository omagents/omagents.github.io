# Product-stage Homepage and Split Documentation Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Replace the abstract unified system map with equal, synchronized OmAgents/Steward terminal slides, shorten and balance the product sections, and split documentation entry points without URL migrations.

**Architecture:** Keep Zola/Tera and the approved product front matter. Render two semantic product slides with real OmAgents commands and approved Steward YAML, enhance them with one small vanilla carousel controller, and show both in document flow without JavaScript. Move existing capabilities/workflow/safeguards into equal product matrices and filter documentation indexes/sidebars by product.

**Tech Stack:** Zola 0.23.6, TOML, Tera, SCSS, vanilla JavaScript, Python `unittest`/`tomllib`/HTML parsing, Playwright Chromium for final verification.

**Spec:** `docs/specs/2026-12-28-product-stage-homepage-design.md`

## Global Constraints

- OmAgents remains 0.29.0 with byte-exact install commands. Steward remains design-phase/runtime-not-implemented with the approved YAML shape and no fake CLI.
- All five homepages keep identical front-matter shape and complete localized prose/actions. Existing accessibility/localization/social fixes remain.
- Both slide copy columns and terminal columns are exactly 50/50 on desktop; both mid-page product panels are equal width and height within 1px.
- No autoplay, fake live data, new framework, remote runtime asset, URL migration, or duplicated code-coupled docs.
- Without JavaScript both product slides remain visible and reachable; hidden enhanced slides use `aria-hidden` plus `inert` and cannot receive focus.
- Required final gates are Zola, links, all Python tests, Pagefind, the expanded browser matrix, and an independent internal review before push.

## Review Focus

- Carousel correctness: initial active state, atomic copy/terminal switching, ArrowLeft/ArrowRight/Home/End, roving focus, inactive inert state, and copy buttons in both terminals.
- Progressive enhancement: no-JS mobile/desktop content and native tab anchors, reduced motion, no invisible focusable elements, and no duplicate IDs or layout jump.
- Geometry and visual hierarchy: exact half-width tabs/slides/panels, equal-height product panels, terminal sizing, and the absence of the old system map/7/5 split.
- Documentation boundaries: `/topics/` excludes Steward while `/topics/steward/` remains a complete Steward home with only Steward sidebar content, in all languages.
- Localized content and safety: real OmAgents commands, approved Steward YAML with design-phase notices, no fake CLI/dependency/CI/merge claims, and preserved JA/KO/TR semantics.

---

### Task 1: Product-stage content, semantic slides, and accessible carousel

**Files:**
- Modify: all five `content/**/_index.md` home indexes
- Modify: `templates/index.html`, `templates/includes/head.html`
- Create: `static/assets/js/home-product-carousel.js`
- Test: `build/test_docs_examples.py`

**Interfaces:**
- Consumes: existing `hero`, `omagents`, `steward`, capabilities, steps, safeguards, and localized action data.
- Produces: `[data-product-carousel]`, `product-tab-{omagents,steward}`, `product-panel-{omagents,steward}`, one `#run-with-installers`, and a `home-product-carousel.js` manual activation API.

- [ ] **Step 1: Write failing content/structure/JS-contract tests**

Require `hero.tablist_label`, Steward `quickstart_eyebrow/title/note/command/endpoint_note`, exact approved YAML, and exact OmAgents commands. Require two role tabs/panels with matching labels, one H1, unique IDs, no `.home-system-map`, synchronized slide copy/terminal markup, no initial inert/hidden panel, and section order `projects`, `principles`, `ecosystem`, `documentation`. Require the JS file and assertions for `inert`, `aria-selected`, Arrow keys, Home/End, and no autoplay/innerHTML.

Run `python3 build/test_docs_examples.py -v`. Expected: new assertions FAIL on the old system map and missing carousel/controller.

- [ ] **Step 2: Implement all five content files**

Add localized tablist labels and Steward quickstart fields. Keep current product data and approved corrections. Use the exact approved YAML and a localized not-a-running-session note. Reduce documentation cards to OmAgents and Steward entries without changing any other task's data shape.

- [ ] **Step 3: Implement semantic slides and controller**

Render one H1, equal product-tab anchors, and two role-tabpanel slides with product copy and terminal code. Render the OmAgents quickstart and Steward YAML using the same terminal classes. Load the new deferred script. Implement click/keyboard activation, consistent `aria-selected`/tabindex/`aria-hidden`/`inert`/`.is-active`, no autoplay/history/innerHTML, and no-JS-safe initial markup.

- [ ] **Step 4: Build, verify, and commit**

Run `zola build && python3 build/test_docs_examples.py -v`. Expected: all contracts pass. Commit `feat: add synchronized product-stage carousel`.

### Task 2: Equal product matrices and compact visual system

**Files:**
- Modify: `templates/index.html`, `sass/_site.scss`
- Test: `build/test_docs_examples.py`

**Interfaces:**
- Consumes: Task 1 slide classes and existing capabilities/steps/safeguards arrays.
- Produces: equal product panels with a 2×2 OmAgents capability matrix and compact Steward workflow plus a 2×2 safeguard matrix.

- [ ] **Step 1: Write failing visual/layout tests**

Require `.home-product-slide`, `.home-product-terminal`, `.home-product-facts`, repeat(2,minmax(0,1fr)) desktop panels, stretched/equal-height panels, 44px controls, CJK-specific breaking, reduced-motion behavior, and no old system-map/7/5 styles. Require exactly two documentation cards and the designed-workflow/human-merge content inside `#steward`.

Run `zola build && python3 build/test_docs_examples.py -v`. Expected: new visual/layout contracts FAIL.

- [ ] **Step 2: Implement panel content and SCSS**

Move OmAgents capability cards into the left 2×2 matrix and a compact five-title Steward workflow plus four safeguards into the right matrix. Remove the standalone capabilities/maintenance bands and mid-page installation duplicate. Use strict half-width/equal-height desktop panels, natural-height mobile panels, identical terminal geometry, subdued backgrounds, and preserved responsive/accessibility fixes.

- [ ] **Step 3: Build, verify, and commit**

Run `zola build && python3 build/test_docs_examples.py -v`. Expected: all contracts pass. Commit `feat: balance product panels and simplify homepage`.

### Task 3: Split OmAgents and Steward documentation entry points

**Files:**
- Modify: `templates/docs.html`, `templates/macros/nav.html`, `content/topics/_index.md` if its description mentions Steward
- Test: `build/test_docs_examples.py`

**Interfaces:**
- Consumes: `nav.sections`, current topic slug, existing `/topics/steward/` overview and localized variants.
- Produces: OmAgents-only `/topics/` cards/sidebar and Steward-only `/topics/steward/` sidebar, with unchanged topic URLs/content.

- [ ] **Step 1: Write failing documentation-split tests**

Require the index template to skip `item.id == "steward"`; all five generated OmAgents indexes to have no Steward index card; every localized Steward overview to retain its design/plan/runbooks links but exclude OmAgents-only sidebar topics; and the English index description to omit Steward.

Run `zola build && python3 build/test_docs_examples.py -v`. Expected: the new split test FAILS on mixed indexes/sidebars.

- [ ] **Step 2: Implement index and sidebar filtering**

Skip Steward only in `templates/docs.html`. Adjust sidebar macro logic so ordinary OmAgents topics exclude Steward while the Steward overview shows only Steward navigation. Preserve all localized paths and canonical external documents.

- [ ] **Step 3: Build, verify, and commit**

Run `zola build && python3 build/test_docs_examples.py -v && python3 build/check_links.py`. Expected: all pass. Commit `feat: split OmAgents and Steward documentation entry points`.

### Task 4: Full browser verification, internal review, and deployment

**Files:**
- Create: `docs/reports/2026-12-28-product-stage-implementation.md`
- Modify: only files needed for test-reproduced verification/review defects

**Interfaces:**
- Consumes: all Task 1–3 contracts and the built site.
- Produces: recorded verification evidence, a clean reviewed `main`, and a deployed GitHub Pages result.

- [ ] **Step 1: Run the complete browser matrix**

At all five languages at 1440×900, 390×844, and 320×800, plus EN/ZH at 1280×800, 1024×768, and 768×1024, assert product visibility, no overflow or ancestor-clipped H1, section order, and target sizes. Measure exact half-width/equal-height panels and slide columns. Exercise click and ArrowLeft/ArrowRight/Home/End, focus/inert states, both terminal copy buttons, no-JS mobile/desktop, reduced motion, and 200% zoom. Save screenshots and errors under `/tmp`.

Expected: all assertions pass. Any production defect gets a focused RED test before its fix.

- [ ] **Step 2: Run final gates and write the report**

Recheck canonical product status, then run `zola build`, `python3 build/check_links.py`, `python3 build/test_docs_examples.py -v`, Pagefind, and the complete browser matrix again. Record exact results, screenshots, carousel geometry/interaction evidence, docs split evidence, and unverified limits in the report. Commit `test: verify product-stage homepage`.

- [ ] **Step 3: Run an independent internal review and fix any findings**

Provide the spec, plan, final diff, and report to one fresh agent-internal reviewer. Confirm carousel behavior, equal geometry, documentation split, localized meaning, and all prior fixes. Resolve Critical/Important issues through RED→GREEN tests and rerun every gate. No agy call is used.

- [ ] **Step 4: Merge to main, push, and verify deployment**

After a clean review and green gates, fast-forward merge the feature branch to `main`, rerun the complete suite on the merged tree, push `origin main`, watch the Deploy Website run with `gh run watch --exit-status`, and confirm the live homepage exposes the new carousel. Clean up the worktree only after deployment succeeds.
