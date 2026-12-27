+++
title = "개발 및 릴리스"
description = "리포지토리 구조, 빌드 및 테스트 명령, 오프라인 cache와 패키징 설치 게이트, 브라우저 검증, 패키지 릴리스 순서."
+++

## 개발

[`omagents/omagents`](https://github.com/omagents/omagents) 저장소는 `packages/core`, `packages/opencode`, `packages/codex`, `packages/dsh`, `packages/pi`를 포함하는 비공개 npm-workspaces 루트입니다. 저장소의 `.opencode/plugins/index.js`는 개발 전용 re-export이며 제품 코드는 각 패키지에 있습니다. Deep Research 템플릿은 `packages/core/skills/deep-research/templates/`에 있습니다.

```bash
# 모든 루트 및 workspace 테스트
npm test

# 오프라인 라이프사이클 평가(core, LSP navigation/recovery 또는 all)
npm run test:eval -- --suite all

# DSH 빌드 및 테스트
npm run build --workspace @omagents/omagents-dsh && npm test --workspace @omagents/omagents-dsh

# 오프라인 cache seal 검증 후 패킹된 artifact와 브라우저 흐름 검증
npm run cache:seal:offline
npm run pack:all
npm run test:packed
npm run test:browser
```

네트워크를 사용할 수 있는 것은 명시적 준비 명령 `npm run cache:seed`와 `npm run browser:install`뿐입니다. `npm run test:packed`는 기존 오프라인 seal을 요구하며 종속성이나 fingerprint가 없으면 즉시 실패합니다. `npm run test:browser`는 `OMAGENTS_PLAYWRIGHT_EXECUTABLE` 또는 미리 준비된 고정 Chromium만 허용합니다.

모든 릴리스는 하나의 정렬된 버전을 사용하고 **다섯 패키지를 모두 함께 빌드, 테스트, 패킹 및 게시**해야 합니다. 순서는 다음으로 고정됩니다.

`@omagents/core → @omagents/omagents → @omagents/omagents-codex → @omagents/omagents-dsh → @omagents/omagents-pi`

모든 호스트가 Core에 의존하므로 Core를 먼저 게시합니다. 호스트를 순차적으로 게시하는 것은 로그와 실패 처리를 결정적으로 하기 위해서만이며 호스트 간 의존성은 없습니다. 검증 요구 사항과 현재 플랫폼/브라우저 확인 범위는 [CONTRIBUTING.md](https://github.com/omagents/omagents/blob/main/CONTRIBUTING.md)를 참조하세요.

## 제거

선택한 호스트의 plugin 관리 기능으로 해당 OmAgents 패키지를 제거하거나 비활성화하세요. DSH에서는 패키지 루트를 가리키는 `@omagents/omagents-dsh` Loader 행을 비활성화하면 Host와 Web Client가 모두 비활성화됩니다. Pi에서는 `pi remove @omagents/omagents-pi`를 실행하거나 `~/.pi/agent/settings.json`에서 해당 항목을 삭제하세요. Core는 설치된 호스트의 의존성으로만 남습니다. Python 환경은 자동 삭제되지 않습니다.

## 라이선스

MIT — [LICENSE](https://github.com/omagents/omagents/blob/main/LICENSE)를 참조하세요.
