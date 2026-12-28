# Current Product Content Refresh Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Align all public product content with OmAgents 0.31.0 RC and Steward's implemented, unreleased MVP runtime.

**Architecture:** Keep the current Zola templates, carousel, and documentation routes. Update localized front matter, navigation metadata, installation version text, and five Steward status paragraphs; centralize factual expectations in the existing Python contract tests.

**Tech Stack:** Zola, TOML, Tera, Markdown, Python `unittest`, Playwright Chromium.

**Spec:** `docs/specs/2026-12-28-current-product-content-refresh-design.md`

## Global Constraints

- OmAgents remains four hosts and 31 skills; install commands and DSH/Pi requirements stay unchanged.
- Steward is implemented but unreleased and pre-pilot, never described as production-cleared.
- No fabricated release, provider success, daemon log, live compatibility claim, or production quickstart.
- Preserve all unrelated and pre-existing uncommitted website edits.
- All five languages must carry equivalent maturity and safety meaning.

## Review Focus

- No stale 0.30.0, design-phase, runtime-not-implemented, or blanket durable-jobs claim remains in user-facing content.
- Steward terminal commands are real and explicitly observe-only, with required config/secrets and no unsafe draft-pr example.
- Localized status, provider limits, and Job Board persistence remain technically accurate.
- Existing carousel proportions, menu behavior, documentation split, and dirty workspace additions survive integration.

---

### Task 1: Refresh OmAgents to 0.31.0 RC

**Files:** five home `_index.md` files, five install topics, `_data/nav.yml`, `config.toml`, `build/test_docs_examples.py`.

- [ ] Add failing 0.31.0/version/feature and host-specific persistence assertions; observe RED.
- [ ] Update localized version markers, release highlights, and durable-job wording while preserving commands and support boundaries.
- [ ] Build, run links and all Python tests, then commit `docs: refresh OmAgents 0.31.0 content`.

### Task 2: Present Steward's implemented MVP honestly

**Files:** five home `_index.md` files, five Steward topics, `_data/nav.yml`, `config.toml`, `build/test_docs_examples.py`.

- [ ] Add failing implemented-MVP/unreleased/pre-pilot, localized badge, real CLI, and topic-status assertions; observe RED.
- [ ] Replace design-only content with implemented capabilities and source-install/observe preflight content in all five languages. Keep production gates and provider limits.
- [ ] Build, run links and all Python tests, then commit `docs: present Steward implemented MVP`.

### Task 3: Verify, review, and deploy

**Files:** implementation report and only test-reproduced fixes.

- [ ] Run Zola, links, Python tests, Pagefind, carousel/navigation/layout browser checks, and `git diff --check`; capture screenshots and stale-text scans.
- [ ] Obtain independent internal review and resolve Critical/Important findings with RED→GREEN tests.
- [ ] Fast-forward merge while preserving dirty workspace additions, rerun merged-tree gates, push, watch deployment, verify live content, and clean up.
