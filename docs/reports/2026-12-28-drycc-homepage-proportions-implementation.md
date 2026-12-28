# Drycc-proportioned homepage and product navigation implementation report

- **Date:** 2026-12-28
- **Branch:** `fix/drycc-homepage-proportions`
- **Spec:** `docs/specs/2026-12-28-drycc-homepage-proportions-design.md`
- **Plan:** `docs/plans/2026-12-28-drycc-homepage-proportions.md`
- **Review:** independent agent-internal review required before merge; no `agy`

## Delivered changes

- Expanded localized OmAgents and Steward positioning copy using only established product facts. Preserved OmAgents 0.30.0, exact install commands, approved Steward YAML, and design-phase/runtime-not-implemented status.
- Added homepage-terminal-specific compact spacing without shrinking terminal typography or removing content. English at 1440px now has approximately 576px left copy and a 576px shared terminal row, compared with the former 431px copy and 666px terminal.
- Reduced carousel dot top margin to 12px, desktop hero bottom padding to 40px, and desktop release-section top padding to 64px. The 44px dot targets and stable shared-row slide geometry remain intact.
- Replaced Docs/Guides/Research/Operations/Projects with exactly two dropdowns: OmAgents and Steward.
- OmAgents uses a four-column menu containing the documentation index, all 12 former topic destinations, Releases, and Source. Steward contains Documentation, Design spec, Implementation plan, Runbooks, and Source.
- Centered the wide OmAgents panel against the whole header container after browser tests found a 3–7px right overflow with button-relative centering.
- Preserved search, language selection, GitHub, mobile navigation, no-JS disclosures, carousel timing/keyboard/pause behavior, clipboard content, reduced motion, and documentation separation.

## RED → GREEN evidence

- Static hero/frontmatter/spacing tests failed before implementation and pass afterward.
- Hero browser checks against the old `main` build: **109 checks, 25 failures**. Refined build: **109/109**.
- Navigation browser checks against the old `main` build: **10 checks, 10 failures** on the legacy menu. Refined build: **80/80** after fixing the reproduced wide-panel viewport overflow.
- Carousel regression script initially exposed a 3px overflow only under artificial `style.zoom=200%`. Investigation showed that this method scales the desktop header without updating media queries. The test was corrected to an equivalent 720px CSS viewport; no production patch was made for the harness artifact.

## Final verification evidence

- Zola: 70 pages, 0 orphans, 5 sections.
- `python3 build/check_links.py`: OK.
- `python3 build/test_docs_examples.py -v`: 13 tests, OK.
- Pagefind: 5 languages, 75 pages, 17,368 words, 10 filters.
- `/tmp/drycc-hero-browser-verify.py`: 109/109.
- `/tmp/drycc-nav-browser-verify.py`: 80/80.
- `/tmp/drycc-carousel-browser-verify.py`: 18/18, zero console/page/resource errors.
- `git diff --check`: clean.

Screenshots and machine-readable results are under `/tmp/drycc-hero-browser/`, `/tmp/drycc-nav-browser/`, and `/tmp/drycc-carousel-browser/`. The hero suite covers all five languages at 1440/390/320px plus EN/ZH at 1280/1024/768px. The navigation suite covers desktop, mobile, and no-JS disclosures in all five languages. The carousel suite covers automatic 7-second alternation, dots/keyboard, independent hover/focus pause, reduced motion, exact clipboard content, no-JS slides, and the 200%-equivalent viewport.

## Internal review closure

The independent review at `/tmp/drycc-homepage-internal-review.md` independently reproduced all 207 browser checks and ran 605 additional focused assertions with 160 geometry measurements. It found one Important factual issue: the new OmAgents copy incorrectly implied identical durable Job Board semantics on all four hosts. All five descriptions now explicitly state that Job Board state and recovery are host-specific, with localized RED→GREEN contract assertions.

The review's typography finding was regraded as Important because it violated the explicit no-font-shrink constraint and affected meaningful runtime/version text. The new 12px declaration was removed, restoring the inherited 16px label size; a static regression assertion now forbids that font shrink. The full suite again passes: 13 Python tests, link checks, 109/109 hero checks, 80/80 navigation checks, and 18/18 carousel checks with zero errors. Pagefind now indexes 17,368 words.

Deferred minor: the retained local browser scripts still measure only Steward for desktop proportion assertions and check menu bounds only at 1440px. The independent reviewer covered both products and intermediate widths for this change; broadening the retained scripts is left for a later test-only pass.

## Not verified

No external social-crawler preview, native screen-reader session, independent native-language editorial review, non-Chromium browser, Lighthouse/Web Vitals score, or search-relevance evaluation is claimed. Deployment and post-merge verification remain separate steps.
