+++
title = "Skills 및 라우팅"
description = "공유 31개 skills 카탈로그, 언어 중립 설명, 호스트별 렌더링, 간결한 가이드 라우팅."
+++

## 언어 중립적 스킬 라우팅

31개 모든 스킬은 각 호스트에서 동일한 언어 중립적 기능 경계를 공유하며 locale 접미사가 붙은 스킬 문서나 언어별 카탈로그 variant는 존재하지 않습니다. Core는 discovery와 rendering 전에 하나의 effective-description overlay를 적용하면서 업스트림 Superpowers 본문과 resource를 보존합니다. 기여자는 `node_modules/superpowers`를 절대 편집하지 않습니다. 모든 effective description은 선언된 `Use`/`Trigger` 문법을 만족해야 하며 최대 320 JavaScript UTF-16 code units여야 합니다.

[라우팅 및 증거 가이드](https://github.com/omagents/omagents/blob/main/docs/skill-routing.md)는 구조적 Office 편집(`officecli`)과 명시적 Python 워크플로 또는 지원되지 않는 평가(`agents-python-tools`), 읽기 전용 audit와 refactoring/deletion/cleanup, 요구 사항 탐색과 planning/execution, review 요청과 이미 받은 feedback, release gate와 completion check, 코드 debugging과 Superpowers session diagnosis를 구분합니다.

정적 corpus 검증은 선언을 확인할 뿐 모델 동작의 증거가 아닙니다. live observation에는 fresh session, 실제 skill-load event, active path/hash 증거가 필요합니다. 원래 사건은 재현되지 않았으므로 인과적 라우팅 개선을 주장하지 않습니다. Pi shadow warning은 Core 사본이 비활성이라는 뜻일 뿐, 우선 적용된 user 사본이 missing 또는 stale이라는 뜻이 아니며 user skill 변경을 허가하지도 않습니다.

## Skills 및 MCP Servers

16개 OmAgents skills는 다음과 같습니다.

`deep-research`, `privilege-escalation`, `agents-python-tools`, `markitdown-converter`, `officecli`, `playwright-web-scraping`, `init-deep`, `remove-ai-slops`, `remove-deadcode`, `github-triage`, `tech-debt-audit`, `ast-grep`, `work-with-pr`, `pre-publish-review`, `hyperplan`, `refactor`.

진단에는 결정론적 독립 실행형 doctor/health CLI를 사용합니다. OpenCode는 `omagents-doctor`, Codex는 `omagents-codex-doctor`, DSH는 `omagents-dsh-doctor`, Pi는 `omagents-pi-doctor`입니다. 기본적으로 읽기 전용 오프라인으로 동작하며 `--json`은 구조화된 health 출력을 제공하고, DSH는 `--runtime-health <path>`로 내보낸 네이티브 health도 읽습니다. 각 보고서의 `health` 맵은 `ready`/`degraded`/`unknown`을 사용하고 진단은 제한된 `code`/`reason`/`remediation`만 포함합니다. 입증되지 않은 capability는 `unknown`으로 유지되며 health/doctor 텍스트에서 물리 경로, URI, 자격 증명 값은 제거됩니다. Pi는 `parallel_status`로 같은 맵을 제공하고 DSH도 `parallel_status`와 `/ps`에서 제공합니다. 모델이 호출하는 진단 skill은 필요하지 않습니다. 네이티브 백그라운드 실행, `/ps`, `parallel_status`, `cancel_task`, 공유 `lsp` 도구, MCP를 통한 codegraph는 전용 라우팅 skill 없이도 직접 사용할 수 있습니다.

Superpowers는 15개 프로세스 skills를 추가로 제공합니다. Core는 `opencode-v1`, `opencode-v2`, `codex`, `dsh`, `pi`용으로 공유 skills를 렌더링하며, 제어 흐름이 다른 경우 완전한 호스트별 override를 사용합니다. Superpowers skills에서는 `docs/superpowers`를 루트로 하는 모든 문서 경로를 `docs`를 루트로 하는 경로로 렌더링하며, 이후 디렉터리(예: `docs/specs/`, `docs/plans/`)를 유지합니다. 렌더링된 모든 Superpowers skill에는 문서 경로에 관한 안내도 함께 전달됩니다. 평탄화 이전의 레거시 디렉터리 트리는 읽기 전용 기록으로 취급되며, 새 문서는 항상 평탄화된 `docs/` 경로에 작성됩니다. 기존 문서는 자동으로 마이그레이션, 이동 또는 삭제되지 않습니다. OpenCode V2, DSH, Pi는 모두 `background` 인자 없이 네이티브 `subagent` 의미를 사용합니다.

<!-- prettier-ignore -->
| MCP                   | 유형                                       | 동작                                                                                                                  |
| :-------------------- | :----------------------------------------- | :-------------------------------------------------------------------------------------------------------------------- |
| `agentmemory`         | 로컬                                       | Session memory 및 audit                                                                                               |
| `codegraph`           | 로컬                                       | 코드베이스 symbol graph 및 탐색                                                                                       |
| `context7`            | 로컬                                       | `@upstash/context7-mcp`를 통한 문서 검색                                                                              |
| `websearch`           | `auto`에서는 로컬, 명시적 `exa`에서는 원격 | 자동 `Exa → Keenable → You.com` Proxy 또는 익명/`EXA_API_KEY` 인증의 호스팅된 Exa MCP 직접 연결                       |
| `keenable` | 원격                                       | `keenable` provider 선택 시 키가 있는 비공개 MCP 또는 키가 필요 없는 공개 엔드포인트 사용                             |
| `youdotcom`           | 원격                                       | `youcom` provider 선택 시 키가 있는 `https://api.you.com/mcp` 또는 키가 필요 없는 `https://api.you.com/mcp/free` 사용 |
| `github` / `grep_app` | 원격                                       | token이 있으면 GitHub Copilot MCP, 없으면 `mcp.grep.app` 공개 코드 검색                                               |

사용자 정의 MCP 설정은 내장 등록보다 우선합니다.
