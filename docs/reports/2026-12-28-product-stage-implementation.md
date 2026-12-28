# Product-stage homepage and documentation split — implementation report

- **Date:** 2026-12-28
- **Branch:** `feat/homepage-v2-product-stage`
- **Spec:** `docs/specs/2026-12-28-product-stage-homepage-design.md`
- **Plan:** `docs/plans/2026-12-28-product-stage-homepage.md`
- **Review method:** independent agent-internal reviewer; no `agy` result is used

## Implemented changes

- Replaced the abstract two-track system map with a synchronized, manually controlled OmAgents/Steward carousel. One H1 and a concise shared introduction sit above two equal product tabs.
- Restored the real OmAgents installation terminal with the exact four commands for OpenCode, Codex, DeepSeek Harness, and Pi at 0.29.0.
- Added a matching Steward terminal containing the approved `config/steward.yaml` shape. It is explicitly labeled as an approved configuration model, not a running session or an implemented CLI.
- Added click, ArrowLeft, ArrowRight, Home, and End activation. Copy and terminal switch atomically with `aria-selected`, roving tabindex, `aria-hidden`, and `inert`. There is no autoplay or history mutation.
- Without JavaScript, both slides remain visible in source order and the tab anchors still navigate to their panels. The existing no-JS mobile navigation fallback is preserved.
- Replaced the 7/5 product split with strict 50/50 slide columns and equal-width/equal-height desktop product panels. OmAgents uses a 2×2 capability matrix; Steward uses a compact designed workflow plus a matching 2×2 safeguard matrix.
- Removed the duplicated standalone capability and maintenance bands and the second mid-page installation terminal, shortening the page while retaining the underlying facts.
- Reduced documentation cards to two equal entries: OmAgents Documentation and Steward Documentation.
- Split `/topics/` into an OmAgents-only documentation index while retaining `/topics/steward/` as the Steward documentation home. Sidebar navigation is mutually exclusive and all existing topic URLs and canonical spec/plan/runbook links remain unchanged.
- Preserved the earlier no-JS navigation, contrast, 44px targets, CJK line breaking, JA/KO authorization wording, Turkish scoped wording, independent workflow assertions, social assets, and external-link behavior.

## Canonical product status

| Project | Canonical `main` | Verified status |
| --- | --- | --- |
| `omagents/omagents` | `57be34b3be8a9c182cb421e9cfe49959b051f0e9` | 0.29.0; exact four install commands retained |
| `omagents/steward` | `695166b70964c646810394bbb00b727811b800be` | README explicitly says runtime code is not implemented; design-phase copy retained |

## Final verification

Executed after the final production change:

```text
/tmp/omagents-zola-0.23.6/zola build
→ Creating 70 pages (0 orphan) and 5 sections; done in 99ms

python3 build/check_links.py
→ check_links: OK

python3 build/test_docs_examples.py -v
→ Ran 12 tests in 0.453s; OK

/tmp/omagents-pagefind-1.6.0/pagefind_extended --site public
→ Indexed 5 languages, 75 pages, 17,340 words, 10 filters

python3 /tmp/product-stage-browser-verify.py
→ 432 checks, 0 failed checks, 0 console/page/resource failures

git diff --check
→ no errors
```

## Browser evidence

- **Engine:** Chromium `159.0.8154.6`
- **Evidence:** `/tmp/product-stage-browser/results.json`, `/tmp/product-stage-browser/run.log`, and screenshots under `/tmp/product-stage-browser/`.

### Layout and geometry

- All five homepages at 1440×900, 390×844, and 320×800.
- English and Chinese additionally at 1280×800, 1024×768, and 768×1024.
- Product tabs differ by at most 1px in width; active slide copy and terminal differ by at most 1px in width.
- Desktop product panels differ by at most 1px in width and height. Below 1024px they stack at natural height.
- Switching products does not change the slide container height by more than 1px.
- No document overflow, ancestor-clipped H1, invisible focusable element, or target smaller than 44px in the covered controls.
- Japanese at 320px remains unclipped; Chinese `走出` remains on one line.

### Carousel and interaction

- OmAgents is selected initially; Steward is hidden and inert.
- Clicking Steward selects it and makes OmAgents inert, then ArrowLeft/ArrowRight/Home/End select the expected tabs and move focus correctly.
- The copy/terminal switch is atomic; no layout jump was measured.
- The OmAgents copy button preserves the exact four-command block. The Steward copy button preserves the exact approved YAML block.
- With JavaScript disabled on desktop and mobile, both slides remain visible and not inert; tab anchors navigate to their panels and the mobile navigation fallback remains available.
- Reduced motion disables slide animation/transitions while the active slide remains fully visible.
- All five languages pass the 200% zoom emulation without overflow or clipped H1.
- Filled-button contrast remains above WCAG AA: blue 5.38:1 / 7.79:1 and emerald 7.80:1 / 10.30:1 in normal/hover states.

### Documentation split

- `/topics/` contains four OmAgents cards and no Steward card.
- `/topics/steward/` excludes the OmAgents installation topic from its sidebar while retaining the current Steward overview.
- The overview retains the canonical design spec, implementation plan, deployment runbook, and onboarding checklist links.

## Test-first and debugging record

- New carousel/front-matter/structure/JS tests failed on the old system map and missing controller before implementation.
- Equal-layout checks failed on the pre-implementation `ed97429` baseline, including the 7/5 split, and pass on the revised files.
- Documentation-split tests failed on the mixed index/sidebar before filtering. Implementation then exposed a per-section landing-value issue and a Tera loop-scope issue; computing `steward_landing` once with `set_global` fixed both.
- Browser checks initially produced locator-arity errors and a link-text-versus-href assertion error. These were corrected as test bugs rather than production defects. The final matrix is fully green.
- Both default OmAgents and settled Steward slides, plus the equal product panels, were opened as images and visually inspected.

## Independent review findings and resolution

An independent internal reviewer (`product-stage-review`, pi-6) reproduced all declared gates from a clean archive and returned **With fixes**. Four issues were corrected with focused RED→GREEN evidence:

- The static Steward tab had `tabindex="-1"`, making it unreachable without JavaScript. That static attribute was removed; the controller still applies roving values during enhancement. A no-JS keyboard test now tabs to Steward and activates it with Enter.
- Product slides had no anchor offset, so the sticky header obscured the destination title. Slides now use `scroll-margin-top: 9rem`, and both direct-hash and no-JS activation assert that the H2 starts below the actual header bottom.
- Inactive enhanced slides contributed their natural height to the mobile grid, producing avoidable whitespace. Below 1024px, inactive enhanced slides are `display: none` while the active slide is `display: block`. No-JS still shows both. Mobile assertions now require the container to match the active slide's natural height after each switch.
- Terminal badges drifted from the approved labels. OmAgents now renders localized `quickstart_eyebrow + quickstart_kind` and `OMAGENTS v0.29.0`; Steward renders a dedicated localized `quickstart_status` rather than reusing the design-phase badge.

No deferred minors remain. The final expanded matrix is **432 checks with zero failures**, including the new keyboard, anchor-position, mobile-height, and rendered-label assertions. The full review is preserved at `/tmp/product-stage-internal-review.md`.

## Not verified / remaining limits

- No external social-crawler preview, dedicated NVDA/JAWS/VoiceOver session, independent native-language editorial review, Lighthouse/Web Vitals score, or search-relevance evaluation is claimed.
- This report describes the implementation before the independent internal review; any review findings and their resolution will be appended before deployment.
