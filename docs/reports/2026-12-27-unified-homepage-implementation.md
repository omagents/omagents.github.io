# Unified homepage implementation and verification report

- **Date:** 2026-12-27
- **Branch:** `feat/unified-homepage`
- **Spec:** `docs/specs/2026-12-27-unified-homepage-design.md`
- **Plan:** `docs/plans/2026-12-27-unified-homepage.md`

## Implemented result

- Replaced the OmAgents-only homepage with one server-rendered narrative and eight continuous sections: unified hero, dual-product entry, OmAgents capabilities, Steward designed maintenance loop, shared principles, ecosystem, documentation, and dual-product CTA.
- Shipped equivalent front-matter structure and localized prose/actions in English, Simplified Chinese, Japanese, Korean, and Turkish. No product content is hidden in a carousel, tab, or JavaScript template.
- Added a static two-track system map with semantic HTML, decorative internal connectors, responsive layouts, 44px CTA targets, visible-by-default progressive motion, reduced-motion fallbacks, and no new homepage JavaScript.
- Preserved the exact four OmAgents 0.29.0 install commands and one `#run-with-installers` anchor. Steward is consistently presented as design-phase/runtime-not-implemented, with no package dependency, installer, fake terminal, released-provider claim, CI ownership, or automatic-merge implication.
- Replaced the top-level Releases link with a five-language Projects dropdown while preserving all other navigation destinations. Updated footer and social/site descriptions for both projects.
- Replaced the legacy 1280×320 SVG social asset with a 1200×630 SVG source and a committed 1200×630 PNG plus complete Open Graph/Twitter metadata.
- Corrected CJK headline line breaking with `word-break: keep-all`; the Chinese title now breaks between “让 Agent” and “走出对话框。” instead of splitting “走出”.

## Canonical product fact gate

Checked before content migration and again after implementation:

| Project | Canonical `main` commit | Verified public status |
| --- | --- | --- |
| `omagents/omagents` | `57be34b3be8a9c182cb421e9cfe49959b051f0e9` | `package.json` reports 0.29.0; exact install commands preserved |
| `omagents/steward` | `695166b70964c646810394bbb00b727811b800be` | No `src` tree on `main`; README explicitly says runtime code is not implemented |

Local feature branches and unmerged implementation code were not used as public-release evidence.

## Required repository gates

Executed in this order after the final production change:

```text
/tmp/omagents-zola-0.23.6/zola build
→ Building site... Creating 70 pages (0 orphan) and 5 sections; Done in 101ms.

python3 build/check_links.py
→ check_links: OK

python3 build/test_docs_examples.py -v
→ Ran 10 tests in 0.454s; OK

/tmp/omagents-pagefind-1.6.0/pagefind_extended --site public
→ Pagefind v1.6.0 Extended; indexed 5 languages, 75 pages, 17,650 words, 10 filters.

git diff --check
→ no errors
```

The Pagefind archive was verified against both the workflow-pinned SHA-256 and the official release `.sha256` file:

```text
20a992fd64af2ee4fbf39b99245a1135303b6813f79af7ac72a5e27247919b07
```

An earlier local checksum failure was a one-character transcription error in the manually entered expected value, not a CI/workflow defect. No workflow checksum was changed.

## Real-browser verification

- **Engine:** Playwright Chromium `159.0.8154.6`
- **Final result:** **338 checks, 0 failed checks, 0 console/page/resource failures**
- **Evidence:** `/tmp/unified-homepage-final-browser/results.json`, `/tmp/unified-homepage-final-browser/green.log`, and 21 screenshots under `/tmp/unified-homepage-final-browser/`. These are verification scratch files, not published site assets; the execution workspace is removed only after the final review is clean.

### Layout matrix

- All five homepages at 1440×900, 390×844, and 320×800.
- English and Chinese additionally at 1280×800, 1024×768, and 768×1024.
- Assertions covered visible dual product tracks/statuses, product/workflow sections, section order, unique behavior already covered by generated-HTML tests, no document-level horizontal overflow, no H1 text clipped by an ancestor, no rendered invisible focusable elements, and CTA/navigation/disclosure/icon/copy targets at least 44px.
- Character-level regression asserts that “走出” stays on one line at every tested Chinese viewport.

### Interaction and accessibility checks

- Desktop and mobile Projects disclosure and localized links.
- Hero installation and localized Steward CTA navigation.
- Keyboard focus visibility and keyboard activation of Projects.
- JavaScript disabled on desktop and mobile: both tracks, design notice, native Projects disclosure, and localized links remain available; the inert mobile toggle is hidden and navigation stays in document flow. CSS-only reveal finishes with opacity 1.
- Reduced motion: hero/map/connector animation disabled, opacity 1, no hover transform, and transitions disabled.
- 200% zoom emulation for all five languages: 720 CSS px at deviceScaleFactor 2 (representing a 1440px display), with no document overflow or ancestor-clipped H1.
- Clipboard: exact four-command block copied byte-for-byte and success announcement verified.
- Filled-button contrast measured in normal and hover states: blue 5.38:1 / 7.79:1 and emerald 7.80:1 / 10.30:1, all above WCAG AA 4.5:1.
- No browser console errors, uncaught page errors, or failed document/script/stylesheet/image responses after the Zola + Pagefind build sequence.

### Environment diagnosis

Playwright initially failed to import `greenlet` because the Nix process environment omitted the GCC C++ runtime directory. Using the system `libstdc++` was incompatible and reproduced as a segfault. The matching Nix GCC 16.2 runtime resolved the import and Chromium then ran successfully. Verification therefore prepends only this runtime path to the affected commands:

```text
/nix/store/3r57nrabqka34f0rscv7i167sivz3fly-gcc-16.2.0-lib/lib
```

This is a local verification-environment setting, not a website or CI runtime dependency.

## Whole-branch independent review and fix pass

A fresh senior reviewer examined the complete `436e730..29cccef` diff, the spec, plan, ledger, and verification report. The initial verdict was **With fixes**: no Critical issue, but Japanese clipping, mobile no-JS navigation, button contrast, and JA/KO authority wording required correction. The parent also re-graded the reported Minor items by actual effect: the 44px target failure, English fallback, Turkish scoped meaning, and self-referential safety assertion were treated as required fixes rather than deferred polish.

All findings were resolved in one RED→GREEN pass:

- Japanese now uses normal line breaking instead of the Chinese `keep-all` rule. Every language is tested at 320px and at 200% zoom, including ancestor-clipping assertions rather than document overflow alone.
- The HTML starts with `no-js`; shared navigation switches to `js` when available. At small viewports without JavaScript, navigation remains in document flow and the inert toggle is hidden, so Projects remains reachable.
- Filled primary buttons use `var(--os-bg-deep)` text in normal and hover states; measured ratios are recorded above.
- Navigation, disclosure, icon, menu-toggle, and code-copy controls have 4.4rem minimum dimensions where applicable.
- Japanese uses `認可` / `権限` for authorization. Korean uses `권한 부여` / `권한` and `ready validator 검증을 통과하면`, leaving `승인` exclusively to people. JA/KO hero prose no longer retains English `PROJECTS` or `telemetry`.
- Turkish uses `kapsamlandırılmış` for scoped Job Board/state instead of `kapsamlı` (comprehensive).
- Generated workflow assertions use independent per-locale expected designed-workflow and human-review/merge strings, and assert both within `#maintenance-loop` instead of deriving the expected final title from the tested data alone.

The expanded 337-check browser matrix and all repository gates passed after the first review fix pass. That pass did not dispatch a re-review; the new regression tests and full green suite were its closure evidence. A later user-requested internal final review is documented below.

## Final internal re-review and residual fixes

A separate fresh internal reviewer (`unified-homepage-final-review`, pi-5) independently verified the earlier clipping, no-JS, contrast, metadata, workflow-test, and localization fixes. It confirmed those closures and found two residual issues, recorded in `/tmp/unified-homepage-internal-final-review.md`:

- The JA/KO shared-principle text still translated `unauthorized publication` as `承認されない` / `승인되지 않은` (unapproved), conflating work authorization with human change approval. It now uses `認可されていない` / `권한이 부여되지 않은`, with focused assertions that do not reject legitimate `承認済みの設計` / `승인된 설계` wording elsewhere.
- Capability-card links, language-menu links, and the Pagefind trigger remained below 44px. They now have 4.4rem minimum dimensions, and the browser target assertion includes `.home-card-link`, `.lang-switch-menu a`, and `pagefind-modal-trigger`.

The final expanded browser matrix is **338 checks with zero failures**, and all repository gates passed again. No `agy` result was used because its account quota remained unavailable; the independent agent-internal reviews and executable regression evidence are the final review record.

## Additional semantics and external-link evidence

- Chromium `Accessibility.getFullAXTree` confirmed one level-one H1 (`Build beyond the prompt.`), a named figure (`SYSTEM MAP · CONCEPT`), and a named `Designed workflow` list with five children. Evidence: workspace `accessibility-results.json`. This is an accessibility-tree check, not a dedicated screen-reader session.
- The Steward design spec, implementation plan, runbooks directory, and OmAgents Releases URL each returned HTTP 200 in a live external-link check.

## Social asset evidence

`static/img/omagents-banner.svg` was rendered with headless Chromium `159.0.8154.6` at device scale factor 1. `static/img/omagents-banner.png` is a 1200×630 RGB PNG. The generated image was opened and visually inspected: both projects and the shared tagline are legible, no product dependency or live/version claim appears, and the layout does not rely on SVG support in social consumers.

## Test-first record

- Front-matter contract failed first on missing `extra.omagents`, then passed after all five content files and the semantic template were implemented.
- Generated structure failed first on missing `.home-system-map`, then passed.
- Visual contract failed on missing topology/motion rules, then passed.
- Shell/social contract failed on missing dual-product site metadata and later exercised missing navigation/PNG behavior, then passed.
- Browser character-level regression failed at 1440×900, 390×844, 1280×800, and 320×800 because “走出” was split, then passed after the CJK rule and a committed static `word-break: keep-all` assertion were added.

## Not verified / remaining limits

- No external social-crawler fetch or platform-specific card preview was performed.
- Semantic, keyboard, and reduced-motion checks are not a substitute for a dedicated NVDA/JAWS/VoiceOver screen-reader session; none was run.
- Japanese, Korean, and Turkish copy is complete and structurally tested but has not received an independent fluent/native-language editorial review.
- No Lighthouse/Web Vitals score is claimed. The browser checks found no horizontal overflow or resource errors, but they are not a performance benchmark.
- Search indexing and resource loading were verified; no subjective ranking or search-relevance evaluation was performed.
