# Drycc-proportioned Homepage and Product Navigation Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Balance the homepage against Drycc's measured proportions and replace five global navigation entries with two complete product menus.

**Architecture:** Keep the existing Zola carousel and documentation data. Expand localized hero copy, add terminal/spacing overrides, and recompose the existing navigation sections inside OmAgents and Steward dropdowns without changing documentation URLs.

**Tech Stack:** Zola, TOML, Tera, SCSS, Python `unittest`, Playwright Chromium.

**Spec:** `docs/specs/2026-12-28-drycc-homepage-proportions-design.md`

## Global Constraints

- Preserve OmAgents 0.30.0, exact install commands, approved Steward YAML, and design-phase/runtime-not-implemented claims.
- Preserve carousel timing, dots, keyboard, pause states, reduced motion, no-JS, copy buttons, canonical links, and localized documentation.
- Preserve every existing topic destination and all unrelated user edits in the main checkout.
- Keep 44px interactive targets and verify both desktop and mobile geometry.

## Review Focus

- Localized hero copy must remain factual and must not overflow at 320px or 200% zoom.
- The shared-row carousel must not reintroduce vertical layout jumps.
- OmAgents' wide menu must stay inside the viewport and retain every former Docs/Guides/Research/Operations link.
- Steward's plan/runbooks links must be localized in label only and point to canonical GitHub documents.
- No-JS mobile navigation and reduced-motion behavior must remain intact.

---

### Task 1: Rebalance the hero

**Files:** five `content/**/_index.md`, `sass/_site.scss`, `build/test_docs_examples.py`, browser verification script.

- [ ] Add failing assertions for fuller localized copy, compact terminal spacing, 12px dot margin, and 40px desktop hero bottom padding; run the focused tests and observe failure.
- [ ] Expand factual subtitles/descriptions in all five languages and add scoped terminal/hero spacing CSS without changing command/YAML data.
- [ ] Build and run all Python tests; inspect both slides at 1440px and all languages at mobile widths.
- [ ] Commit `fix: balance homepage hero proportions`.

### Task 2: Replace global navigation with two product menus

**Files:** `templates/default.html`, `_data/nav.yml`, `sass/_site.scss`, `build/test_docs_examples.py`.

- [ ] Replace the old Projects-group test with failing assertions for exactly two top-level product dropdowns, all former topic links, canonical Steward links, and no five-entry menu.
- [ ] Render the grouped OmAgents mega-menu and compact Steward menu from existing navigation data; add localized plan/runbooks labels and responsive/menu styling.
- [ ] Build, run link checks and all Python tests, and verify desktop/mobile/no-JS menus.
- [ ] Commit `feat: simplify navigation to product menus`.

### Task 3: Verify, review, and deploy

**Files:** implementation report and only test-reproduced fixes.

- [ ] Run the complete Chromium matrix, Zola, links, Python tests, Pagefind, and `git diff --check`; capture before/after screenshots and record exact evidence.
- [ ] Obtain an agent-internal review and resolve actionable findings with focused regressions.
- [ ] Rebase onto the latest `main`, fast-forward merge, rerun merged-tree gates, push, watch Deploy Website, verify the live site, and clean up the worktree.
