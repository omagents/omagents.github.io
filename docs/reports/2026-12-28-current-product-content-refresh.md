# Current product content refresh implementation report

- **Date:** 2026-12-28
- **Branch:** `docs/current-product-content`
- **Spec:** `docs/specs/2026-12-28-current-product-content-refresh-design.md`
- **Plan:** `docs/plans/2026-12-28-current-product-content-refresh.md`
- **Evidence inventories:** `/tmp/omagents-current-facts.md`, `/tmp/steward-current-facts.md`, `/tmp/steward-latest-deployment-facts.md`
- **Final source snapshots:** OmAgents `9d46cf4`; Steward `771bf83`

## Product facts applied

### OmAgents

- Updated all 0.30.0 markers to **0.31.0 RC** across five homepages and five installation guides.
- Kept four native hosts, 31 skills (16 OmAgents + 15 Superpowers), and the exact four install commands.
- Added the 0.31.0 Deep Research plan-brief/one-step-evidence-completion and Pi live-tool-strip highlights.
- Replaced blanket durable-jobs wording with background jobs and host-specific persistence. Codex has no OmAgents Board, OpenCode/DSH use process-local Boards, and Pi persists per parent Session.
- Clarified that OpenCode/DSH/Pi provide compact guided routing while Codex generates install-time configuration.

### Steward

- Replaced design-phase/runtime-not-implemented content with **implemented MVP, unreleased, pre-pilot / not production-cleared** in all five languages.
- Described implemented CLI, provider adapters, sandboxed Pi workers, trusted Publisher, storage, maintenance workflows, and opt-in dependency review without claiming a published release or successful live rollout.
- Replaced the old approved-YAML terminal with a real source install and observe-only preflight: Python 3.12+, `pip install -e .`, config validation, local DB migration, doctor, and an API-only issue scan. It shows no fabricated PR, provider write, or daemon success.
- Changed the terminal guide action to the deployment runbook.
- Updated all five Steward topic status paragraphs while leaving room for the main checkout's pre-existing dependency-review additions to survive integration.
- Preserved external CI, no approval/merge/default-branch writes, Gitea failure-log limits, and real-Podman/adversarial/openstor production gates.

## Verification

- RED→GREEN contract tests for version, release highlights, localized MVP/unreleased/pre-pilot status, badges, exact CLI text, topic status, and observe deployment link.
- Zola: 70 pages, 0 orphans, 5 sections.
- `python3 build/check_links.py`: OK.
- `python3 build/test_docs_examples.py -v`: **15 tests, OK**.
- Pagefind: 5 languages, 75 pages, 19,094 words, 10 filters.
- `/tmp/drycc-hero-browser-verify.py`: **109/109** across all five languages and desktop/mobile/tablet widths.
- `/tmp/drycc-nav-browser-verify.py`: **80/80** across desktop, mobile, and no-JS menus.
- `/tmp/drycc-carousel-browser-verify.py`: **18/18**, including 7-second alternation, independent hover/focus pause, reduced motion, exact OmAgents/Steward clipboard content, no-JS, and 200%-equivalent viewport; zero console/page/resource errors.
- `git diff --check`: clean.
- Stale scans found no 0.30.0, design-phase/runtime-not-implemented, or blanket durable-jobs markers in `content/`, `_data/`, or `config.toml`.

Screenshots and results are under `/tmp/product-hero/`, `/tmp/product-nav/`, and `/tmp/drycc-carousel-browser/`. Independent internal review and deployment remain separate gates.

## Review and integration closure

- The independent review found that the fresh-clone preflight omitted config creation. All five terminals now explicitly require creating `$HOME/.config/steward/config.yaml` with `mode: observe` and `sandbox: process` before `steward validate-config`, with a RED→GREEN ordering/prerequisite contract.
- All five Steward topics now distinguish available failure logs and state the Gitea MVP failure-log limitation. The current-delivery contract also verifies the single `ghcr.io/omagents/steward` image, Helm/Compose, `privileged: true`, uid/gid 10001, and `--network=none`, while rejecting the retired seccomp/`/dev/fuse` wording.
- Latest deployment fact validation at Steward `771bf83` confirmed that editable pip installation is a developer workflow, while production deployment uses the delivery image through Helm or Compose. The daemon container is privileged for nested rootless Podman; workers remain isolated and production acceptance/pilot gates remain.
- The final integration includes the main checkout's pre-existing Deep Research, Pi live-strip, dependency-review, and Helm/Compose guide additions rather than discarding them. These workspace additions are preserved and incorporated, not presented as newly invented claims.
- The implementation report's earlier Pagefind count was corrected from the reproduced 17,483 to the final merged-tree count of **19,094 words**, which includes those guide additions. The final suite has **15 Python tests** and the same 207 browser checks, all passing.

## Not verified

No npm/PyPI publication, stable release, live provider E2E, production daemon, real-Podman run, openstor pilot completion, native screen-reader session, non-Chromium engine, native-language editorial review, social-crawler preview, or Web Vitals score is claimed.
