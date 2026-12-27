+++
title = "업데이트 및 구성"
description = "호스트 업데이트 규칙, 프롬프트 캐시 배치, 온디맨드 로딩, 공유 구성 동작을 이해합니다."
+++

## 업데이트

OmAgents의 OpenCode 플러그인은 OpenCode의 플러그인 업데이트 규칙을 따릅니다.

- 설치 프로그램은 플러그인을 bare 패키지 이름(`@omagents/omagents`)으로 기록합니다. bare 이름은 OpenCode가 설치한 버전에 머무르며 자동 업데이트되지 않습니다. `npx @omagents/omagents`를 다시 실행해도 구성(`websearch` 기본값 포함)만 새로고침될 뿐 설치된 플러그인 본체는 업데이트되지 않습니다.
- 언제든지 수동으로 업데이트를 확인하고 설치할 수 있습니다:

  ```bash
  opencode plugin check                      # 사용 가능한 업데이트 보고
  opencode plugin update @omagents/omagents  # 최신 게시 버전 설치
  ```

- 자동 업데이트(시작 시와 24시간마다 확인, 그 자리에서 다시 로드, 새 버전 로드 실패 시 이전 버전 계속 실행)를 활성화하려면 `opencode.json`에서 버전을 따르세요:

  ```json
  { "plugins": ["@omagents/omagents@latest"] }
  ```

  `@omagents/omagents@^0.17`과 같은 버전 범위는 범위 내에서만 이동합니다. 항목을 편집한 후 OpenCode를 다시 시작하세요.

- Codex, DSH, Pi는 각 설치 프로그램을 재실행하여 업데이트합니다: `npx @omagents/omagents-codex`는 복사된 Search Proxy와 provider/자격 증명 스냅샷을 새로 고치고, `dsh plugin --profile web add @omagents/omagents-dsh`는 DSH 번들 행을 새로 고치며, `npx @omagents/omagents-pi`는 `~/.pi/agent/settings.json`의 Pi 패키지 항목을 새로 고칩니다.

## 프롬프트 캐시 호환성

캐시는 호스트의 AI 계층과 모델 경로가 담당하며, OmAgents는 자체 턴별 콘텐츠의 위치만 제어합니다. 이 표는 그 배치를 기록한 것이며 측정된 절감량을 뜻하지 않습니다.

| 호스트       | 토큰 캐시 최적화 | 턴별 OmAgents 콘텐츠                      | 배치                                                              |
| :----------- | :--------------- | :---------------------------------------- | :---------------------------------------------------------------- |
| **OpenCode** | ✅               | Job Board 텍스트 part                     | 마지막 user 메시지 맨 앞. 이전 기록은 바이트 단위로 동일하게 유지 |
| **DSH**      | ✅               | runtime-context 스냅샷(고정 노트 + Board) | 별도의 마지막 user 메시지. 내용이 바뀔 때만 커밋                  |
| **Pi**       | ✅               | Job Board 노트                            | 마지막 user 턴 안, 또는 tool 결과 뒤에 추가                       |
| **Codex**    | —                | 없음                                      | 설치 시 생성되는 정적 skills 및 MCP 구성                          |

✅는 OmAgents의 턴별 콘텐츠가 캐시된 기록 프리픽스를 무효화하지 않는다는 뜻입니다. 캐시 적중률, 토큰 절감, 비용 절감을 보장하지 않습니다.

## 온디맨드 로딩

OpenCode, DSH, Pi는 간결한 가이드 라우팅과 현재 Board/상태 안내를 유지하면서 대규모 카탈로그를 상주 프롬프트에 포함하지 않습니다. Codex는 설치 시 생성되는 정적 skills 및 MCP 구성을 사용하며, 요청마다 주입되는 OmAgents 라우팅 계약이나 Job Board는 없습니다.

- **Skills:** 모든 호스트가 동일한 31개 skills를 받습니다. DSH는 네이티브 skill provider를, Pi는 `resources_discover`를 통해 네이티브 지연 카탈로그를 등록합니다. 둘 다 먼저 각 skill의 이름, 설명, 절대 경로를 제공하고 모델이 선택할 때만 렌더링된 `SKILL.md` 본문을 로드합니다. 전체 `using-superpowers` 워크플로는 상주하지 않습니다. 우선순위가 더 높은 사용자 수준 skill 디렉터리 또는 신뢰된 프로젝트의 프로젝트 수준 디렉터리에 같은 이름의 skill이 이미 있으면 Pi는 OmAgents 사본을 materialize하지 않으므로, 해당 skill을 충돌 경고 없이 유지합니다.
- **MCP 도구:** 내장 server는 각 호스트의 네이티브 MCP 지원을 통해 등록됩니다. DSH는 대규모 카탈로그(`agentmemory`, `github`)를 `on-demand`로 표시하므로 `mcp__<server>__load_tools`가 호출되기 전까지 해당 schema는 어떤 agent의 도구 목록에도 포함되지 않습니다. 작고 연구에 중요한 server는 eager로 유지됩니다. Pi는 동일한 카탈로그를 `mcp__<server>__<tool>`로 노출하고 server 수준 `exposure`(두 대형 카탈로그는 `deferred`, 나머지는 `direct`)를 선언합니다.
- **Python:** 자동 설치되는 것은 `jinja2`뿐이지만 프로비저닝 시점은 호스트마다 다릅니다. OpenCode V2에서는 plugin setup 시 영구 base 프로비저닝을 논블로킹으로 시작하고, V1에서는 `session.created`에서 프로비저닝하며, DSH는 선택된 skill 본문이 base 인터프리터를 참조할 때까지 기다리며, Pi는 `session_start`에서 첫 세션을 차단하지 않고 시작합니다. Codex는 생성된 SessionStart 프로비저닝 훅을 사용합니다. 프로젝트 overlay는 프로젝트가 요청할 때만 생성됩니다.
- **라우팅 계약:** OpenCode, DSH, Pi는 각 provider 요청마다 간결한 Superpowers 및 OmAgents 계약을 주입합니다. 전체 skill 본문을 포함하거나 필수 워크플로를 강제하지 않으면서 올바른 도구와 skill로 안내하며 네이티브 도구 직접 사용이 기본입니다. Pi에서 업스트림 Superpowers와 공존할 때 OmAgents는 안정적인 업스트림 마커를 포함해 업스트림 확장이 양보하게 하고, 업스트림 확장이 먼저 실행된 경우 레거시 전체 bootstrap을 제거한 뒤 간결한 계약을 삽입합니다. 마커가 있다고 단순히 OmAgents를 건너뛰는 것이 아니라 중복 안내를 대체하고 통합합니다.
- **병렬 위임:** Core 정책은 파일 단위로 기계적으로 나누지 않고 유용하고 준비된 독립 문제 영역을 식별하며, 중복 정찰을 피하고 동일 형태의 작은 편집을 일괄 처리하고, 완전한 owner brief와 위험 기반 검증을 요구합니다. Pi 자식 작업은 호출자의 모델과 thinking level을 상속하며, 후속 작업은 같은 lane의 영속 세션에서 새 attempt로 수행하며, 유휴 시 재개하고 실행 중에는 큐에 넣은 뒤 의존성 또는 합성 장벽에서 join합니다.
- **Pi Job Board:** `subagent`는 실제 `pi` 자식 프로세스를 시작하고 즉시 Job Board ID를 반환합니다. 종료 결과는 한 번만 `injected`로 주입됩니다. Pi에는 acknowledgement 경계가 없으므로 OmAgents는 `acknowledged`를 주장하지 않습니다.
