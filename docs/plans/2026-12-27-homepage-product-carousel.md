# Homepage product carousel for OmAgents and Steward

**Status:** Superseded; do not implement. See `docs/specs/2026-12-27-unified-homepage-design.md` for the unified, non-carousel direction.
**Date:** 2026-12-27
**Repository:** `omagents/omagents.github.io`
**Design context:** The website already publishes a five-language Steward documentation topic and links to Steward from the footer and organization profile. The homepage currently presents only OmAgents in its hero and quickstart terminal.

## Goal

Introduce Steward on the homepage without weakening the OmAgents installation funnel or making the two products look like one undifferentiated product. Use a synchronized two-slide hero carousel:

- Slide 1: **OmAgents** — preserve the existing copy, install commands, CTAs, and visual styling.
- Slide 2: **Steward** — present the companion maintenance agent honestly as a design-phase project, with links to the existing Steward topic, repository, and design spec.

The left introduction and right terminal/quickstart card MUST switch together as one slide. Do not make them two independent carousels.

## Non-goals

- Do not change the lower homepage sections (release cards, capabilities, why, hosts, docs, CTA) in this task; adding a Steward documentation card is a possible follow-up, not required here.
- Do not claim Steward has a released runtime, installable package, or working `steward` CLI. Steward is in the design and implementation-plan phase; its terminal card must say so explicitly.
- Do not add automatic timed rotation in this task. The first implementation is a manual tab/carousel switcher. Autoplay can be added later behind an explicit option with pause and reduced-motion behavior.
- Do not invent dependency claims such as “Steward is built on `@omagents/omagents-pi`”; the current design does not establish that dependency.
- Do not add external JS/CSS libraries or a build-step framework; use vanilla JS/CSS consistent with the existing site.

## Recommended UX

### Structure

The existing hero contains a two-column grid: left copy and right `.home-quickstart` terminal card. Replace the single hero content with a two-slide carousel while keeping the same visual language:

```
<section class="home-hero" id="run-with-installers" data-hero-slider>
  <div class="home-hero-backdrop" aria-hidden="true"></div>
  <div class="site-container home-hero-inner">
    <div class="home-hero-tabs" role="tablist" aria-label="...">
      <button role="tab" id="hero-tab-omagents" aria-controls="hero-panel-omagents" aria-selected="true" tabindex="0">OmAgents</button>
      <button role="tab" id="hero-tab-steward" aria-controls="hero-panel-steward" aria-selected="false" tabindex="-1">Steward</button>
    </div>
    <div class="home-hero-slides">
      <!-- panel id=hero-panel-omagents, labelled by hero-tab-omagents -->
      <div class="home-hero-slide home-hero-slide-omagents is-active" ...>
        <div class="home-hero-grid">
          <div class="home-hero-copy">...</div>
          <div class="home-quickstart">...</div>
        </div>
      </div>
      <!-- panel id=hero-panel-steward, labelled by hero-tab-steward, initially hidden/inactive -->
      <div class="home-hero-slide home-hero-slide-steward" ...>
        <div class="home-hero-grid">
          <div class="home-hero-copy">...</div>
          <div class="home-quickstart">...</div>
        </div>
      </div>
    </div>
  </div>
</section>
```

Requirements:

- The product tabs are persistent and visible for both slides.
- Both slides use the existing `.home-hero-grid`, `.home-hero-copy`, `.home-quickstart`, `.home-actions`, `.home-badges`, and code-block styling.
- Move `id="run-with-installers"` from the single quickstart card to the hero section (or another single wrapper) so two slides never create duplicate IDs.
- The first slide is OmAgents by default.
- Use the existing localized tab labels `OmAgents` and `Steward` (both product names stay unchanged in all languages).
- Add localized `tablist_label` text in front matter, e.g. `Choose product`.
- The OmAgents slide keeps its existing install command block exactly as-is. Do not alter `npx @omagents/...` / `dsh plugin ...` commands.
- The Steward slide terminal is an honest **design-phase status panel**, not a fake installer command.
- Keep the existing `.home-quickstart-code` wrapper so `.static/assets/js/copy-code.js` continues to enhance both slides' code blocks.
- Transition: short crossfade or subtle opacity/translate transition, disabled under `prefers-reduced-motion: reduce`.
- No auto-play. Manual tabs + keyboard arrows are the v1 behavior.

### Steward terminal panel content

Use one of these shapes, localized consistently with the page language:

```console
$ steward --status
Design phase — runtime implementation starts at Task 1.

Docs: https://omagents.github.io/topics/steward/
Repo: https://github.com/omagents/steward
```

Localized docs URL per language:

| Language | Steward topic URL |
| --- | --- |
| English | `/topics/steward/` |
| Simplified Chinese | `/topics/zh-cn-steward/` |
| Japanese | `/topics/ja-steward/` |
| Korean | `/topics/ko-steward/` |
| Turkish | `/topics/tr-steward/` |

Use a `STEWARD · DESIGN PHASE` (localized) pill, a short note that the runtime begins at Task 1, and a primary CTA to the Steward topic. Do not use `pip install steward`, `npx steward`, or any unimplemented command. If showing the planned CLI shape, label it explicitly as planned and keep the status line authoritative; the status terminal above is preferred.

## Front-matter contract

Replace the current single `[extra.hero]` and `[extra.quickstart]` fields in each home page with an ordered `hero_slides` array. Keep all existing lower-section keys unchanged.

Add a small carousel metadata table for localized accessibility labels:

```toml
[extra]
body_class = "homepage"
sectionid = "homepage"

[extra.hero_carousel]
tablist_label = "Choose product"

[[extra.hero_slides]]
id = "omagents"
tab_label = "OmAgents"
eyebrow = "Open source multi-host agent toolkit"
title = "OmAgents"
subtitle = "31 skills, MCP, durable background jobs, and Deep Research for OpenCode, Codex, DeepSeek Harness, and Pi"
description = "OmAgents is an MIT-licensed toolkit that extends four agent hosts without replacing their native tools, subagents, or interfaces. A shared Core package keeps skills, MCP resolution, Job Board state, research, and Python tooling consistent across every host."
primary_button_text = "Install"
primary_button_url = "/topics/install/"
secondary_button_text = "Hosts and support matrix"
secondary_button_url = "/topics/hosts/"
tertiary_button_text = "View docs"
tertiary_button_url = "/topics/"
badges = ["MIT", "31 skills", "4 native hosts", "Durable Job Board", "MCP + Search Proxy", "Deep Research", "Shared LSP"]
quickstart_pill = "QUICK START"
quickstart_title = "Install OmAgents for your host"
quickstart_note = "Choose the package for your host. Every installer takes no host positional argument; @omagents/core is installed automatically as a dependency."
quickstart_command = '''# OpenCode
npx @omagents/omagents

# Codex
npx @omagents/omagents-codex

# DeepSeek Harness
dsh plugin --profile web add @omagents/omagents-dsh

# Pi
npx @omagents/omagents-pi'''
quickstart_endpoint_note = "Node.js ^24.22.3 || >=26.13.1 (DSH) · Python 3.11+ on PATH for Python-backed skills"
quickstart_link_text = "Installation guide"
quickstart_link_url = "/topics/install/"

[[extra.hero_slides]]
id = "steward"
tab_label = "Steward"
eyebrow = "Companion maintenance agent"
title = "Steward"
subtitle = "Self-hosted multi-repository maintenance agent"
description = "Runs sandboxed Pi workers to turn issues into draft change requests, repair failed platform CI, review trusted PRs/MRs, and propose security and cleanup updates with fail-closed publication."
primary_button_text = "Read Steward docs"
primary_button_url = "/topics/steward/"
secondary_button_text = "View repository"
secondary_button_url = "https://github.com/omagents/steward"
tertiary_button_text = "Design spec"
tertiary_button_url = "https://github.com/omagents/steward/blob/main/docs/specs/2026-12-27-steward-design.md"
badges = ["Design phase", "Self-hosted", "Podman sandbox", "GitHub / GitLab / Gitea"]
quickstart_pill = "STEWARD · DESIGN PHASE"
quickstart_title = "Design phase"
quickstart_note = "Runtime code starts at Task 1. Read the design spec and runbooks now; installation commands will replace this panel when the runtime lands."
quickstart_command = '''$ steward --status
Design phase — runtime implementation starts at Task 1.

Docs: https://omagents.github.io/topics/steward/
Repo: https://github.com/omagents/steward'''
quickstart_endpoint_note = "Python 3.12 · Podman · Linux for draft-pr writes"
quickstart_link_text = "Read Steward docs"
quickstart_link_url = "/topics/steward/"
```

Copy the existing localized OmAgents values into the first slide for each of the five home pages; do not retranslate unchanged OmAgents copy. Use localized field names/strings for the second slide as specified below.

### Steward slide copy deck

Use these values for the second slide (OmAgents values come from each existing home page):

| Field | EN | ZH | JA | KO | TR |
| --- | --- | --- | --- | --- | --- |
| `tab_label` | `Steward` | `Steward` | `Steward` | `Steward` | `Steward` |
| `eyebrow` | `Companion maintenance agent` | `项目家族 · 维护 Agent` | `コンパニオン保守エージェント` | `컴패니언 유지보수 에이전트` | `Tamamlayıcı bakım ajanı` |
| `title` | `Steward` | `Steward` | `Steward` | `Steward` | `Steward` |
| `subtitle` | `Self-hosted multi-repository maintenance agent` | `自托管多仓库维护 Agent` | `セルフホスト型マルチリポジトリ保守エージェント` | `자체 호스팅 멀티 리포지토리 유지보수 에이전트` | `Kendi kendine barındırılan çoklu depo bakım ajanı` |
| `description` | `Runs sandboxed Pi workers to turn issues into draft change requests, repair failed platform CI, review trusted PRs/MRs, and propose security and cleanup updates with fail-closed publication.` | `用沙箱化 Pi worker 将 Issue 转为 Draft 变更请求、修复失败的平台 CI、评审可信 PR/MR，并在 fail-closed 发布校验下提出安全更新和清理建议。` | `サンドボックス化された Pi worker で Issue を Draft 変更リクエストに変換し、失敗したプラットフォーム CI を修正し、信頼できる PR/MR をレビューし、fail-closed 検証付きでセキュリティ更新やクリーンアップを提案します。` | `샌드박스 Pi worker를 사용해 Issue를 Draft 변경 요청으로 전환하고, 실패한 플랫폼 CI를 수정하며, 신뢰할 수 있는 PR/MR을 리뷰하고 fail-closed 게시 검증 아래 보안 업데이트와 정리 제안을 수행합니다.` | `Sandbox'lı Pi worker'larıyla issue'ları Draft değişiklik isteklerine dönüştürür, başarısız platform CI'ını onarır, güvenilir PR/MR'ları inceler ve fail-closed yayın doğrulamasıyla güvenlik ve temizlik önerileri sunar.` |
| `primary_button_text` | `Read Steward docs` | `查看 Steward 文档` | `Steward ドキュメントを読む` | `Steward 문서 보기` | `Steward belgelerini oku` |
| `secondary_button_text` | `View repository` | `查看仓库` | `リポジトリを見る` | `리포지토리 보기` | `Depoyu görüntüle` |
| `tertiary_button_text` | `Design spec` | `设计规格` | `設計仕様` | `설계 사양` | `Tasarım belirtimi` |
| `badges` | `Design phase`, `Self-hosted`, `Podman sandbox`, `GitHub / GitLab / Gitea` | `设计阶段`, `自托管`, `Podman 沙箱`, `GitHub / GitLab / Gitea` | `設計段階`, `セルフホスト`, `Podman サンドボックス`, `GitHub / GitLab / Gitea` | `설계 단계`, `자체 호스팅`, `Podman 샌드박스`, `GitHub / GitLab / Gitea` | `Tasarım aşaması`, `Kendi kendine barındırılan`, `Podman sandbox`, `GitHub / GitLab / Gitea` |
| `quickstart_pill` | `STEWARD · DESIGN PHASE` | `STEWARD · 设计阶段` | `STEWARD · 設計段階` | `STEWARD · 설계 단계` | `STEWARD · TASARIM AŞAMASI` |
| `quickstart_title` | `Design phase` | `设计阶段` | `設計段階` | `설계 단계` | `Tasarım aşaması` |
| `quickstart_note` | `Runtime code starts at Task 1. Read the design spec and runbooks now; installation commands will replace this panel when the runtime lands.` | `运行时代码从 Task 1 开始实现。现在可先阅读设计规格与运维手册；运行时落地后将用安装命令替换此面板。` | `ランタイムコードは Task 1 から始まります。今は設計仕様と運用手順を参照してください。ランタイム完成後にこのパネルをインストールコマンドへ置き換えます。` | `런타임 코드는 Task 1부터 시작합니다. 지금은 설계 사양과 런북을 읽어보세요. 런타임이 완성되면 이 패널을 설치 명령으로 교체합니다.` | `Çalışma zamanı kodu Task 1'de başlar. Şimdilik tasarım belirtimini ve kılavuzları okuyun; çalışma zamanı hazır olduğunda bu panel kurulum komutlarıyla değiştirilecek.` |
| `quickstart_endpoint_note` | `Python 3.12 · Podman · Linux for draft-pr writes` | `Python 3.12 · Podman · Linux 用于 draft-pr 写入` | `Python 3.12 · Podman · draft-pr 書き込みは Linux` | `Python 3.12 · Podman · draft-pr 쓰기는 Linux` | `Python 3.12 · Podman · draft-pr yazmaları için Linux` |
| `quickstart_link_text` | `Read Steward docs` | `查看 Steward 文档` | `Steward ドキュメントを読む` | `Steward 문서 보기` | `Steward belgelerini oku` |

Localized `tablist_label` values: EN `Choose product`, ZH `选择产品`, JA `製品を選択`, KO `제품 선택`, TR `Ürün seç`.

Localized terminal status strings (first line stays `$ steward --status`; docs URL uses the localized slug from the table above):

- EN: `Design phase — runtime implementation starts at Task 1.`
- ZH: `设计阶段 —— 运行时实现从 Task 1 开始。`
- JA: `設計段階 — ランタイム実装は Task 1 から始まります。`
- KO: `설계 단계 — 런타임 구현은 Task 1부터 시작합니다.`
- TR: `Tasarım aşaması — çalışma zamanı uygulaması Task 1'de başlar.`

Also update each home page's `description` front-matter value (the meta description) to mention both products, for example EN: `"OmAgents extends OpenCode, Codex, DeepSeek Harness, and Pi with 31 skills, MCP, background jobs, Loop Engineering, Deep Research, and LSP; Steward brings sandboxed multi-repository maintenance."` Localize this sentence in the other four home pages. Update `config.toml` `site_description` similarly if needed for pages that fall back to it, but keep the canonical `OmAgents` site title.

## Template changes

File: `templates/index.html`

Replace the current `{% set hero = ... %}` / `{% set quick = ... %}` hero markup with:

1. Read `section.extra.hero_carousel` and `section.extra.hero_slides`.
2. Render the tablist at the top of the hero.
3. Loop over `section.extra.hero_slides` and render each slide panel:
   - use `slide.id` for `hero-panel-{{ slide.id }}` and `hero-tab-{{ slide.id }}`;
   - first slide gets active class/`aria-selected="true"`/`tabindex="0"`; others get `aria-selected="false"`/`tabindex="-1"`/`aria-hidden="true"`/`inert` and inactive styling;
   - render copy fields, action buttons (primary/secondary/tertiary), badges, and the quickstart card using the `quickstart_*` fields;
   - keep the `quickstart_command` in `<pre><code>` inside `.home-quickstart-code` so `copy-code.js` works.
4. Keep the lower sections (`release`, `capabilities`, `why`, `hosts_runtime`, `docs`, `cta`) unchanged.

Do not use a template include for each slide unless needed; a loop with clear field names is preferred.

## CSS changes

File: `sass/_site.scss` (extend near the existing `.home-hero` and `.home-quickstart` rules)

Add styles for:

- `.home-hero-tabs`: flex row, small gap, bottom margin; pill/segmented control matching the existing dark surface/border language.
- `.home-hero-tab`: accessible focus-visible outline; active state using the existing blue accent; inactive muted; cursor pointer; reset button styles.
- `.home-hero-slides`: CSS grid with all slides occupying the same grid area so switching between slides does not cause a layout height jump.
- `.home-hero-slide`: base opacity/visibility/pointer-events transition; `.is-active` makes the slide visible/interactive. Ensure inactive slides cannot receive pointer/focus events (also backed by JS `inert`/`aria-hidden`).
- `.home-hero-slide .home-hero-grid`: preserve existing responsive grid behavior; ensure top alignment and spacing remain consistent.
- Optional subtle `transform: translateY(4px)`/opacity transition on slide entry; disable under `@media (prefers-reduced-motion: reduce)`.
- Mobile: tabs wrap or scroll if needed; hero grid remains single-column below 1280px as today; no horizontal overflow.

Do not break existing hero styles used elsewhere. Preserve existing `.home-quickstart` styling and code block copy button layout.

## JavaScript changes

New file: `static/assets/js/home-hero-slider.js`

Include it in `templates/includes/head.html` alongside existing site scripts:

```html
<script src="/assets/js/home-hero-slider.js" defer></script>
```

Behavior:

- Find the first `[data-hero-slider]`; return quietly if absent (script runs on all pages).
- Read tabs `[role="tab"]` and panels `[role="tabpanel"]`.
- On click or `ArrowLeft` / `ArrowRight` / `Home` / `End`, activate the corresponding tab and panel:
  - set `aria-selected` and `tabindex` on tabs;
  - toggle `is-active` on panels;
  - set/remove `aria-hidden` and `inert` on inactive/active panels;
  - focus the newly selected tab when activation came from the keyboard; do not steal focus on pointer click unless appropriate.
- Keep the active panel visible when JS is unavailable: render slide 1 active in HTML; inactive slide is hidden via CSS/attributes. No auto-rotation or timers.
- Do not use `innerHTML` with front-matter content; all values are server-rendered by Zola.
- If the user clicks a tab before DOMContentLoaded, script must not throw; attach on `DOMContentLoaded` (or check readyState).

## Tests and verification

Update `build/test_docs_examples.py` home-page test (currently `test_homepages_have_localized_descriptions_and_no_legacy_keys`) to assert for all five home pages:

- both `id = "omagents"` and `id = "steward"` appear in `[[extra.hero_slides]]`;
- `[extra.hero_carousel]` with a non-empty `tablist_label` exists;
- the home page `description` front-matter value mentions both `OmAgents` and `Steward` (case-insensitive or localized equivalent);
- Steward slide includes `Design phase`/localized design-phase wording and the Steward topic/repository links; no fake install command such as `pip install steward` or `npx steward` appears on the homes;
- existing requirement `[extra.hosts_runtime]` remains;

Add a focused test if practical:

- no duplicate `id="run-with-installers"` in generated `public/index.html` and localized homes;
- both OmAgents install commands (`npx @omagents/omagents`, `npx @omagents/omagents-pi`) remain present in the English home page;
- `home-hero-slider.js` exists and is referenced from the head include.

Verification commands required:

```sh
zola build
python3 build/check_links.py
python3 build/test_docs_examples.py
```

Manual/browser checks (at least inspect generated HTML; use a browser if available):

- default first slide is OmAgents with the exact existing install commands;
- clicking `Steward` switches both left copy and right terminal together;
- `Steward` slide shows design-phase status and never looks like an installable package;
- keyboard: Tab reaches product tabs, ArrowLeft/ArrowRight/Home/End switch slides, inactive slide is not focusable;
- copy buttons appear and work in both slides' code blocks (including the initially inactive slide after switching);
- no layout jump between slides on desktop and mobile;
- `prefers-reduced-motion` disables transitions.

If a check cannot be run, report it as “not verified”, never as “passed”.

## Files expected to change

- `content/_index.md`
- `content/zh-cn/_index.md`
- `content/ja/_index.md`
- `content/ko/_index.md`
- `content/tr/_index.md`
- `templates/index.html`
- `templates/includes/head.html`
- `sass/_site.scss`
- `static/assets/js/home-hero-slider.js` (new)
- `build/test_docs_examples.py`
- `config.toml` (site description mention of Steward, if updated)
- `README.md` (optional: note `docs/plans/` if plans become a regular directory)

## Acceptance criteria

1. Homepage contains two synchronized product slides, OmAgents and Steward, visible through persistent product tabs.
2. Default slide is OmAgents; OmAgents copy and exact install commands are unchanged.
3. Steward slide is honest about design-phase status and links to the existing five-language Steward topic, repository, and design spec.
4. Left introduction and right terminal/quickstart card switch together; no independent mismatch state exists.
5. Manual switching is keyboard-accessible, no autoplay, reduced-motion safe, and causes no layout jump or horizontal overflow.
6. All five localized home pages have complete, localized copy and meta descriptions; links resolve.
7. Website build and both Python checks pass; actual verification output is recorded in the implementation report.
