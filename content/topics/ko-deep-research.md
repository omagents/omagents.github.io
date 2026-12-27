+++
title = "Deep Research 및 Loop Engineering"
description = "run 범위 큐, 적응형 research 모드, lease 안전 dispatch, 증거 감사, 신뢰된 research 도구, Jinja2 보고서."
+++

## Loop Engineering 및 Deep Research

작고 범위가 명확한 작업은 직접 수행합니다. Deep Research는 run별 queue를 사용하며, 코드 유지보수 변경 모드는 검증된 plan이 실제로 대규모 campaign에 대해 `plan.campaign.required`를 설정할 때만 영구 batch를 생성합니다. queue 상태는 `.omagents/loops/<skill>/tasks.json`에 저장되어 컨텍스트가 지워진 후에도 재개할 수 있습니다. `init`은 새 queue만 생성하고 기존 queue의 덮어쓰기를 거부하며, `ensure --plan`은 정확한 plan 바이트에 재개를 바인딩하면서 기존 결과를 재설정하지 않습니다. `maxAttempts`가 소진되면 사용자 검토와 상향 전까지 새 작업 선택을 멈추고, `maxTasks`는 이후에 추가하는 행만 제한합니다. 두 한계 모두 완료된 증거는 유지됩니다. `next`는 행을 읽기만 하고 claim하지 않으므로 신뢰되는 변경 batch는 프로젝트 루트별로 직렬 실행합니다.

구조화된 실패는 `transient`, `permanent`, `interrupted`, `cancelled`를 구분합니다. 새 가설이나 증거가 있는 transient 실패만 다시 queue에 넣고, 반복된 실패 key는 진전 없는 재시도를 조기에 차단합니다. 레거시 문자열 실패도 총 세 번 실패하면 blocked가 됩니다. `complete --evidence`는 정확한 plan identity, 일치하는 result bytes, 동일 작업에서 검증된 증거를 요구합니다. `status --json`은 `noPending`, `allRowsCompleted`, `allRowsVerified`를 구분합니다. 빈 queue, blocked 행 또는 `next = null`은 성공이 아니며, 성공적인 증거 campaign에는 `allRowsVerified: true`가 필요합니다. 공유 코드 유지보수 도구는 타입이 지정된 findings를 검증하고 정확한 argv로 선언된 검사를 실행하며 로그와 해시를 보존하고 실패를 fail-closed로 처리합니다. lint만으로는 동작 보존을 증명할 수 없습니다.

Deep Research에서 `--workspace <dir>`는 공개 결과물에만 사용합니다. plan, raw findings, checkpoint, 파생 artifact, provenance 및 run별 queue는 `.omagents/deep-research/<run-id>/`에 저장됩니다. 이러한 상태를 포함하는 workspace에서는 새 run이 거부됩니다. legacy workspace는 자동 마이그레이션 없이 계속 읽고 재개할 수 있습니다. Jinja2 템플릿은 `packages/core/skills/deep-research/templates/`에 있으며 루트 수준 `templates/` 디렉터리는 없습니다.

### 적응형 Research 모드와 증거

`--mode auto`는 명시적인 `quick`/`brief`/`simple`/`fact[-\s]?check` 요청에 `quick`을, 명시적인 `deep dive`/`exhaustive`/`comprehensive`/`multi[-\s]round`/`full research` 요청에 `deep`을 선택하고 그 외에는 `standard`를 사용합니다. 명시적으로 지정한 모드가 항상 우선합니다. 모든 모드에는 검증되는 엄격한 예산이 있습니다.

| 예산                       | `quick` | `standard` |  `deep` |
| :------------------------- | ------: | ---------: | ------: |
| Items / 초기 tasks         |   1 / 1 |      6 / 6 | 24 / 24 |
| task당 sources             |       2 |          4 |       8 |
| 동시 children              |       1 |          3 |       6 |
| task당 search / fetch 호출 |   3 / 2 |      8 / 6 | 16 / 12 |
| 증거 assignment당 초       |     300 |      1,800 |   7,200 |
| 기본 gap rounds            |       0 |          1 |       3 |

Landscape discovery와 현재 연도 검색 지침은 쿼리에 discovery나 최신성이 필요할 때만 실행됩니다. quick은 자동으로 discovery를 시작하지 않습니다. `--discover`는 discovery를 강제하고 `--skip-pre-research`는 억제합니다. 안정적인 역사 또는 아키텍처 질문에는 자동 연도 필터를 추가하지 않습니다.

Dispatch lease는 task, attempt, dispatch, 네이티브 job의 식별자를 보존하므로 재개 시 기존 lease를 반환하며 중복 작업을 다시 dispatch하지 않습니다. 권위 있는 `failed`, `interrupted`, `cancelled` 결과를 실제로 관찰한 경우에만 새 dispatch ID와 증가한 attempt로 명시적 requeue가 가능합니다. `completed`와 `no_evidence`는 실패한 작업으로 requeue할 수 없습니다.

Task는 소스가 뒷받침하는 사용 가능한 증거가 있거나, attempted queries, 이유, 예산 내에서 검증된 search/fetch/elapsed `usage`를 포함한 명시적 `no_evidence` 결과가 있을 때만 완료됩니다. 결정론적 audit는 synthesis 전에 증거를 검사하고, 최종 검증은 synthesis 후 citations, 필수 sections, chart blocks, checkpoint/run 식별자를 확인합니다. 의미 충돌, 소스 독립성, 추가 gap은 문자열 비교가 아니라 부모 모델이 판단합니다.

### 신뢰된 Research dispatch

Pi는 신뢰된 research 경로를 네이티브 도구로도 노출합니다. `research_create_run`은 현재 project root 안에서 정확한 run 식별자를 등록하고, `research_seal_run`은 정규 plan 바이트를 seal하며, `research_dispatch`는 키가 지정된 background child에서 하나의 불변 action을 시작하고, `research_status`는 작업을 시작하지 않고 등록과 attempt 상태를 읽습니다. completion export는 신뢰된 수집 전에 findings와 증거를 다시 검증한 뒤 결정론적 artifact 식별자로 타입화된 결과를 기록합니다. 같은 dispatch를 반복하면 원래 attempt를 재사용하고, 권위 있는 최종 결과만 새 generation을 엽니다. OpenCode와 DSH는 `research_dispatch`를 명시적 `unsupported` 능력으로만 노출합니다. 모델이 호출하는 subagent 표면으로는 지속적인 시작 전 배리어를 증명할 수 없기 때문이며, 위의 일반 deep-research 흐름은 바뀌지 않습니다.

신뢰된 등록 읽기는 증거와 seal된 plan 바이트를 descriptor 상대 조상 읽기로 고정할 때 Linux 전용입니다. JavaScript 리더는 Linux `/proc/self/fd`가 필요하고, Python 등록 읽기는 조상 고정이 불가능한 경우(Windows 포함) 실패 폐쇄합니다. 따라서 macOS와 Windows에서 신뢰된 등록 경로는 `unsupported`를 반환합니다. 등록/status는 기존 상태를 보고할 수 있지만 고정 읽기가 필요한 completion 수집은 사용할 수 없습니다. 기존 비등록 deep-research는 단일 FD 폴백을 유지하며 변경되지 않습니다.
