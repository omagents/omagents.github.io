+++
title = "Loop Engineering"
description = "공유 Loop Engineering 인프라: 대규모 캠페인을 위한 영구 큐, 예산, 재시도, 구조화된 실패, 증거 기반 완료, fail-closed 검증."
+++

Loop Engineering은 31개 카탈로그 skills 중 하나가 아니라 공유 인프라입니다. `packages/core/skills/_shared/scripts/loop_engine.py`의 공유 엔진이 [Deep Research](/topics/ko-deep-research/)와 선택적 대규모 캠페인 계획에 영구 큐, 재시도, 예산, 검증을 제공합니다. 작고 범위가 명확한 작업은 직접 수행합니다.

## 큐와 캠페인

작고 범위가 명확한 작업은 직접 수행합니다. Deep Research는 run별 queue를 사용하며, 코드 유지보수 변경 모드는 검증된 plan이 실제로 대규모 campaign에 대해 `plan.campaign.required`를 설정할 때만 영구 batch를 생성합니다. queue 상태는 `.omagents/loops/<skill>/tasks.json`에 저장되어 컨텍스트가 지워진 후에도 재개할 수 있습니다. `init`은 새 queue만 생성하고 기존 queue의 덮어쓰기를 거부하며, `ensure --plan`은 정확한 plan 바이트에 재개를 바인딩하면서 기존 결과를 재설정하지 않습니다. `maxAttempts`가 소진되면 사용자 검토와 상향 전까지 새 작업 선택을 멈추고, `maxTasks`는 이후에 추가하는 행만 제한합니다. 두 한계 모두 완료된 증거는 유지됩니다. `next`는 행을 읽기만 하고 claim하지 않으므로 신뢰되는 변경 batch는 프로젝트 루트별로 직렬 실행합니다.

구조화된 실패는 `transient`, `permanent`, `interrupted`, `cancelled`를 구분합니다. 새 가설이나 증거가 있는 transient 실패만 다시 queue에 넣고, 반복된 실패 key는 진전 없는 재시도를 조기에 차단합니다. 레거시 문자열 실패도 총 세 번 실패하면 blocked가 됩니다. `complete --evidence`는 정확한 plan identity, 일치하는 result bytes, 동일 작업에서 검증된 증거를 요구합니다. `status --json`은 `noPending`, `allRowsCompleted`, `allRowsVerified`를 구분합니다. 빈 queue, blocked 행 또는 `next = null`은 성공이 아니며, 성공적인 증거 campaign에는 `allRowsVerified: true`가 필요합니다. 공유 코드 유지보수 도구는 타입이 지정된 findings를 검증하고 정확한 argv로 선언된 검사를 실행하며 로그와 해시를 보존하고 실패를 fail-closed로 처리합니다. lint만으로는 동작 보존을 증명할 수 없습니다.

공유 엔진은 Deep Research의 run 범위 큐와 `refactor`, `remove-ai-slops`, `remove-deadcode`의 선택적 대규모 캠페인 큐를 지원합니다. `tech-debt-audit`는 읽기 전용으로 유지되고, `github-triage`는 별도로 승인된 변경 매니페스트를 저장할 수 있으며, `hyperplan`, `pre-publish-review`, `init-deep`은 재시도 큐를 생성하지 않습니다.
