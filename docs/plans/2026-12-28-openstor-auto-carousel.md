# OpenStor-style Automatic Product Carousel Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Restore the original OpenStor homepage appearance while alternating OmAgents and Steward automatically, adding clickable slide dots, and keeping documentation split by product.

**Architecture:** Reuse the original OpenStor hero/section structure and base SCSS, render two complete product-specific `home-hero-grid` slides, and enhance them with a small autoplay controller that also supports dots, keyboard, independent hover/focus pause/resume, reduced motion, and no-JS fallbacks. Retain the existing documentation split and replace the Projects dropdown with two labeled product groups. There is no Pause/Play button.

**Tech Stack:** Zola, TOML, Tera, SCSS, vanilla JavaScript, Python `unittest`/`tomllib`, Playwright Chromium.

**Spec:** `docs/specs/2026-12-28-openstor-auto-carousel-design.md`

## Global Constraints

- Preserve exact OmAgents 0.30.0 install commands and approved Steward YAML; no fake CLI or runtime claim.
- Restore original OpenStor hero/section order and visual language; no abstract system map, 7/5 grid, or new frontend framework.
- Autoplay every 7 seconds with independent pause on hover/focus/hidden and resume, and no timer under reduced motion. No Pause/Play control.
- Dots indicate and select slides; keyboard and both terminal copy buttons work; no-JS exposes both slides and native dot anchors.
- Documentation remains split: OmAgents `/topics/` and Steward `/topics/steward/`; Projects menu has exactly two labeled product groups.
- Preserve existing no-JS navigation, contrast, 44px controls, CJK/localization, social assets, and canonical links.
- Final gates include full browser interaction evidence and independent internal review before push.

## Review Focus

- Timer correctness: initial state, alternation, independent hover/focus pause states, hidden-page pause, resume, cleanup, and reduced-motion no-timer behavior.
- Dots and keyboard: active indication, click/Arrow/Home/End behavior, no focus theft, and no-JS keyboard/native anchors.
- Layout fidelity: original hero grid/terminal and lower sections, stable shared-row mobile geometry, no anchor occlusion, no layout jump, and no old system map.
- Documentation split: OmAgents-only index and sidebar, Steward-only home/sidebar, and exactly two labeled Projects menu groups.
- Product facts and localized content: exact commands/YAML, design-phase status, no fake dependency/CI/merge claim, and no English fallback.

---

### Task 1: Restore OpenStor layout and implement automatic product carousel

**Files:**
- Modify: all five `content/**/_index.md` files, `templates/index.html`, `templates/includes/head.html`, `sass/_site.scss`, `static/assets/js/home-product-carousel.js`
- Test: `build/test_docs_examples.py`

**Interfaces:**
- Consumes: existing product data, commands/YAML, capabilities, steps/safeguards, shared principles, host/provider cards, and documentation cards.
- Produces: two `.home-hero-grid` slides, dot navigation with active state, a 7-second autoplay controller with pause/resume, and no-JS document-flow slides.

- [ ] **Step 1: Write failing content/layout/controller tests**

Require both real hero grids, original release/capability/why/runtime/docs/CTA classes, exact commands/YAML and localized terminal badges/actions, dot anchors and active-state logic, 7-second timer, independent hover/focus/hidden handling, reduced-motion no-timer behavior, no-JS keyboard/native access, and no old system map. Run `python3 build/test_docs_examples.py -v`; expected failure on missing original layout/autoplay behavior.

- [ ] **Step 2: Implement five-language slide content and template**

Use large product names, product subtitles/descriptions, original actions/badges, original quickstart terminal, and new release cards. Render original lower sections with shared principles, capabilities, host/provider integrations, and two documentation cards.

- [ ] **Step 3: Restore base visual SCSS and implement controller**

Restore the original OpenStor hero/section visual language while preserving current accessibility fixes. Implement dot selection, keyboard activation, atomic copy/terminal switching, 7-second autoplay, independent pause on hover/focus/hidden, resume, visibility cleanup, and reduced-motion no-timer behavior. Keep enhanced slides in a shared grid row on mobile so following content does not jump; keep no-JS document flow and anchor scroll margins.

- [ ] **Step 4: Build, verify, and commit**

Run `zola build && python3 build/test_docs_examples.py -v`. Expected all contracts pass. Commit `feat: restore OpenStor layout with automatic product carousel`.

### Task 2: Split Projects menu into two labeled product groups

**Files:**
- Modify: `templates/default.html`, `_data/nav.yml`
- Test: `build/test_docs_examples.py`

**Interfaces:**
- Consumes: current localized docs/release/source URLs and existing dropdown styles.
- Produces: exactly two labeled groups, OMAGENTS and STEWARD, each with Documentation and product-specific release/design/source links.

- [ ] **Step 1: Write failing menu-group tests**

Require two group labels and exactly these links per group: OmAgents Documentation/Releases/Source and Steward Documentation/Design spec/Source. Require all five localized dropdowns and existing docs menus to remain unchanged. Expected failure on the current ungrouped dropdown.

- [ ] **Step 2: Implement grouped dropdown**

Add localized group labels and render OmAgents and Steward groups with the required links only. Preserve Docs, Guides, Research, Operations, no-JS navigation, and all other site-shell behavior.

- [ ] **Step 3: Build, verify, and commit**

Run `zola build && python3 build/test_docs_examples.py -v && python3 build/check_links.py`. Expected all pass. Commit `feat: group projects navigation by product`.

### Task 3: Full interaction verification, internal review, and deployment

**Files:**
- Create: `docs/reports/2026-12-28-openstor-auto-carousel-implementation.md`
- Modify: only files needed for test-reproduced defects

**Interfaces:**
- Consumes: all Task 1–2 contracts and the built site.
- Produces: verified autoplay/layout/docs behavior, internal review closure, and deployed `main`.

- [ ] **Step 1: Verify autoplay and layout in Chromium**

Test timed alternation with fake timers where useful, dot selection, keyboard, overlapping hover/focus/hidden pause and resume, no timer under reduced motion, no-JS keyboard access, both terminal copies, anchor visibility, localized actions/badges, generic region naming, and no layout jump across mobile slide changes. Inspect every language at 1440×900, 390×844, and 320×800, plus EN/ZH at 1280×800, 1024×768, 768×1024, and 200% zoom. Capture screenshots and console/resource errors.

- [ ] **Step 2: Run final gates and write the report**

Run Zola, links, all Python tests, Pagefind, and the complete browser matrix. Record exact results, original-layout screenshots, autoplay evidence, docs split evidence, and remaining limits. Commit `test: verify OpenStor-style automatic carousel`.

- [ ] **Step 3: Run independent internal review and resolve findings**

Provide spec, plan, final diff, and report to one fresh agent-internal reviewer. Fix Critical/Important issues with focused RED→GREEN tests and rerun every gate. Include overlapping hover/focus, exact documentation destinations, localized badges, generic region naming, and cross-slide mobile geometry regressions. Do not use agy.

- [ ] **Step 4: Merge, push, and verify deployment**

Fast-forward merge to `main`, rerun the complete suite on the merged tree, push `origin main`, watch Deploy Website with `gh run watch --exit-status`, confirm live autoplay markup and controller, then clean up the worktree.
