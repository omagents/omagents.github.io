# OmAgents Website

Source for the [omagents.github.io](https://omagents.github.io) documentation website (`omagents/omagents.github.io`). The site is built with [Zola](https://www.getzola.org/) 0.23. Its unified OmAgents + Steward homepage uses a static, two-track system map and the same dark visual system as the OpenStor website, while remaining on Zola templates and Markdown content here. Search is built in CI with [Pagefind](https://pagefind.app/) using the extended binary for Chinese, Japanese, Korean, and Thai segmentation.

This repository is the canonical home for user-facing OmAgents documentation across the project:

- installation and host guides
- skills, MCP, and Search Proxy guides
- background Job Board behavior on OpenCode, DSH, and Pi
- Loop Engineering, adaptive Deep Research, and shared LSP guides
- Python environment, security, and development guides
- Steward self-hosted multi-repository maintenance agent overview and safety model

Code-coupled documents (`README.md` in five languages, `AGENTS.md`, `SECURITY.md`, `CONTRIBUTING.md`, specifications, plans, and runbooks) remain in [`omagents/omagents`](https://github.com/omagents/omagents) and [`omagents/steward`](https://github.com/omagents/steward). Update user-facing documentation in this repository in the same change as the corresponding behavior change.

## Languages

English is canonical. The site ships complete documentation sets for five languages:

| Code | Language | Slug prefix | Home |
| --- | --- | --- | --- |
| `en` | English | none | `/` |
| `zh` | Simplified Chinese | `zh-cn-` | `/zh-cn/` |
| `ja` | Japanese | `ja-` | `/ja/` |
| `ko` | Korean | `ko-` | `/ko/` |
| `tr` | Turkish | `tr-` | `/tr/` |

Language definitions, localized UI strings, navigation sections, and localized topic slug pairs live in `_data/nav.yml`.

## Build locally

1. Install [Zola](https://www.getzola.org/documentation/getting-started/installation/) 0.23.
2. Run:

```sh
zola build
# or for live preview:
zola serve
```

Open <http://127.0.0.1:1111/>.

Search is built in CI after `zola build` with Pagefind's extended binary, which is required for Chinese, Japanese, and Korean word segmentation. To try it locally, download `pagefind_extended` from the Pagefind releases and run `zola build && pagefind_extended --site public --serve`.

## Content layout

- `content/_index.md`, `content/zh-cn/_index.md`, `content/ja/_index.md`, `content/ko/_index.md`, and `content/tr/_index.md` with `templates/index.html` — localized unified home pages with OmAgents installation and Steward design-phase entry points.
- `content/topics/` — documentation topics, including the Steward topic (`steward`, `zh-cn-steward`, `ja-steward`, `ko-steward`, `tr-steward`). English pages use bare slugs; localized pages use their language prefix (`zh-cn-`, `ja-`, `ko-`, `tr-`).
- `_data/nav.yml` — languages, localized UI labels, documentation menu sections, and localized topic slug pairs.
- `templates/` and `sass/` — site layout and dark theme shared with the OpenStor website visual system; base documentation utilities and fonts retain valkey.io provenance.
- `static/assets/js/language.js` — header language dropdown, browser-language default, and saved preference across all five languages.
- `static/assets/js/docs-sections.js` and `copy-code.js` — H2 section cards and code-block copy buttons on documentation pages.
- `build/` — documentation checks run in CI.
- `docs/plans/` — implementation plans for website changes (not published as site content).
- `docs/specs/` — reviewed website design specifications, including the unified homepage direction.
- `docs/reports/` — implementation verification reports with actual build, link, test, and browser evidence.

## Checks

```sh
zola build
python3 build/check_links.py
python3 build/test_docs_examples.py
```

If a check was not run, report it as "not verified", never as "passed".

## Deployment

Every push to `main` builds the site and deploys it to GitHub Pages at `omagents.github.io`. Pull requests run the build and checks without deploying.

## License and provenance

Site documentation content is MIT licensed. Templates, styles, and static assets are adapted from the [OpenStor website](https://github.com/openstor/website), which adapted them from the valkey.io website under the BSD 3-Clause License. See [LICENSE](LICENSE), [LICENSE-valkey-website](LICENSE-valkey-website), and [NOTICE](NOTICE).
