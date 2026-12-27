# OmAgents Website Engineering Guide

This repository (`omagents/omagents.github.io`) hosts the user-facing documentation and public website for the OmAgents project.

## Scope

- This repository is the canonical home for user-facing documentation of the OmAgents project family: the Core package and the OpenCode, Codex, DeepSeek Harness, and Pi host integrations, plus the sibling [`omagents/steward`](https://github.com/omagents/steward) maintenance agent.
- The product repositories keep code-coupled documents: [`omagents/omagents`](https://github.com/omagents/omagents) holds the toolkit `README.md` in all supported languages, `AGENTS.md`, `SECURITY.md`, `CONTRIBUTING.md`, specifications, plans, provenance, release records, and package READMEs; [`omagents/steward`](https://github.com/omagents/steward) holds its five-language READMEs, `AGENTS.md`, `SECURITY.md`, `CONTRIBUTING.md`, `CHANGELOG.md`, design spec, implementation plan, and runbooks.
- Update documentation in this repository in the same change as the corresponding behavior change. During development, product repositories are checked out alongside this repository (`../omagents`, `../steward`, and `../.github`).

## Language

- English is the canonical language for all pages. Simplified Chinese, Japanese, Korean, and Turkish translations live under `content/topics/` with the language slug prefix and under `content/<lang>/` for home pages.
- All five language sets are part of the documentation contract. Do not add a new language without updating `_data/nav.yml`, the home pages, the docs index pages, the templates' language handling, and the verification checks.
- The supported language codes and slug prefixes are `en` (none), `zh` (`zh-cn-`), `ja` (`ja-`), `ko` (`ko-`), and `tr` (`tr-`).

## Authoring rules

- Every page under `content/topics/` is a standalone Markdown file with TOML front matter (`title`, `description`).
- Do not start page bodies with a top-level `#` heading; the documentation template renders the front-matter title as the page heading.
- Add new pages to `_data/nav.yml` in the correct section and order, including every localized slug.
- Internal links use site paths such as `/topics/hosts/` (or the localized path such as `/topics/zh-cn-hosts/`). External links use the canonical repository URL.
- Keep documentation aligned with the implementation: fail-closed behavior, unsupported states, and safety restrictions must be documented as they exist.
- Factual sources are the English and localized README files plus `AGENTS.md` and `SECURITY.md` in `omagents/omagents` and `omagents/steward`, together with the Steward design spec, implementation plan, and runbooks. Do not invent capabilities, compatibility ranges, platform support, or implementation status.

## Build and verification

```sh
zola build
python3 build/check_links.py
python3 build/test_docs_examples.py
```

If a check was not run, report it as "not verified", never as "passed".

## Licensing and provenance

- OmAgents-authored documentation is MIT-licensed unless noted otherwise.
- Site templates, styles, and static assets are adapted from the OpenStor website, which adapted them from the valkey.io website under the BSD 3-Clause License. Preserve `LICENSE-valkey-website` and `NOTICE`.
