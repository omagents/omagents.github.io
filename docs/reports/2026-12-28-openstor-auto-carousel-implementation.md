# OpenStor-style automatic carousel implementation report

- **Date:** 2026-12-28
- **Branch:** `feat/openstor-auto-carousel`
- **Spec:** `docs/specs/2026-12-28-openstor-auto-carousel-design.md`
- **Plan:** `docs/plans/2026-12-28-openstor-auto-carousel.md`
- **Review method:** independent agent-internal reviewer; no `agy` result is used

## Delivered result

- Restored the original OpenStor-derived `home-hero-grid`: large product name, left copy/actions/badges, right quickstart terminal, and the original release/capabilities/why/runtime/documentation/CTA section rhythm.
- OmAgents shows the exact four install commands at 0.30.0. Steward shows the approved `config/steward.yaml` shape with an explicit runtime-not-implemented badge, not a fake running session.
- Added automatic alternation every 7 seconds. OmAgents starts first, Steward follows, then OmAgents returns. Copy and terminal switch atomically.
- Added two small dots with current-product indication and native anchor links. Clicking a dot selects the product directly. ArrowLeft, ArrowRight, Home, and End work without timed focus theft.
- Autoplay pauses on hero hover and focus, resumes on mouseleave/focusout, and also pauses on document hide. It does not run under `prefers-reduced-motion`; manual selection still works.
- Removed the pause/play button entirely. There is no extra control competing with the dots or the original visual layout.
- Restored original release/capability/why/runtime/docs sections while mixing both flagship products: OmAgents availability, Steward approved design, shared native workflows, and deterministic/human-controlled guardrails.
- Split `/topics/` into OmAgents-only documentation and kept `/topics/steward/` as the Steward documentation home with its own sidebar and canonical links.
- Split the top Projects dropdown into exactly two groups: OMAGENTS (Documentation, Releases, Source) and STEWARD (Documentation, Design spec, Source).
- Preserved no-JS mobile navigation, AA button contrast, 44px controls, CJK line breaking, JA/KO authorization wording, Turkish scoped meaning, independent workflow assertions, social assets, and canonical links.

## Final verification

Executed after the independent review fixes:

```text
/tmp/omagents-zola-0.23.6/zola build
→ Creating 70 pages (0 orphan) and 5 sections; done in 95ms

python3 build/check_links.py
→ check_links: OK

python3 build/test_docs_examples.py -v
→ Ran 13 tests in 0.454s; OK

/tmp/omagents-pagefind-1.6.0/pagefind_extended --site public
→ Indexed 5 languages, 75 pages, 17,288 words, 10 filters

python3 /tmp/openstor-auto-carousel-browser-verify.py
→ 413 checks, 0 failed checks, 0 console/page/resource failures

git diff --check
→ no errors
```

## Browser evidence

- **Engine:** Chromium `159.0.8154.6`
- **Evidence:** `/tmp/openstor-auto-carousel-browser/results.json`, `/tmp/openstor-auto-carousel-browser/run.log`, and screenshots under `/tmp/openstor-auto-carousel-browser/`.

### Layout

- All five homepages at 1440×900, 390×844, and 320×800.
- English and Chinese additionally at 1280×800, 1024×768, and 768×1024.
- The original `1.15fr / 0.85fr` hero ratio is verified at desktop sizes.
- Below 1024px, enhanced slides share one grid row; the larger slide reserves a stable height, and cross-slide assertions confirm that following content does not move.
- Original release/capabilities/why/runtime/docs section order and classes are present.
- No document overflow, ancestor-clipped H1, invisible focusable element, or covered target below 44px.
- Chinese and Japanese titles remain unclipped, and the original terminal styling remains intact.

### Automatic behavior

- Initial OmAgents selection, automatic Steward selection after 7 seconds, and return to OmAgents after another 7 seconds.
- Dot selection updates `aria-selected`, `aria-current`, active classes, and inert state.
- Hover and focus have independent pause states. Overlapping-state regressions confirm that clearing one does not resume rotation while the other remains active; mouseleave/focusout resume only when both are clear.
- Document-hidden simulation pauses switching; visible resumes it.
- Reduced motion never starts the timer, but dot selection works.
- No pause/play control is rendered, including reduced-motion mode.
- Both terminal copy buttons preserve byte-exact install/YAML blocks.
- No-JS desktop/mobile exposes both slides and native dot anchors. Keyboard Tab reaches Steward and Enter resolves the anchor without hiding the title behind the sticky header.
- Filled-button contrast remains blue 5.38:1 / 7.79:1 and emerald 7.80:1 / 10.30:1.

### Documentation and navigation

- `/topics/` contains four OmAgents cards and no Steward card.
- `/topics/steward/` excludes the OmAgents installation topic from its sidebar while retaining the current Steward overview.
- The Projects dropdown contains exactly two group labels, OmAgents and Steward, with the required links and the design-phase status label. OmAgents Docs and the third hero action use the exact localized documentation index, not a release card or the English index.
- Steward badges are localized in all five languages, and the hero region retains a generic product-selection accessible name on either slide.

## Not verified / remaining limits

- No external social-crawler preview, dedicated NVDA/JAWS/VoiceOver session, independent native-language editorial review, Lighthouse/Web Vitals score, or search-relevance evaluation is claimed.
- Independent internal review completed at `/tmp/openstor-auto-carousel-internal-review.md`. Its overlapping-pause, documentation-link, mobile-geometry, localization, region-name, and spec/plan findings were fixed with RED→GREEN regressions; the final browser matrix is 413/413.
- Focused final re-review at `/tmp/openstor-auto-carousel-final-review.md` concluded **Ready to merge: Yes**, with no Critical, Important, or Minor findings. It independently ran 62 additional targeted Chromium checks.
- The reviewed branch was rebased onto user commit `ca053ed` (`docs: update release candidate version to 0.30.0`). Homepage version badges and release cards now align with 0.30.0; all other user documentation edits remain untouched.
