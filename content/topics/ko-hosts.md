+++
title = "호스트 및 지원 매트릭스"
description = "OpenCode, Codex, DeepSeek Harness, Pi의 통합 표면, 설치되는 기능, 복구 동작을 비교합니다."
+++

## 지원 매트릭스

| 호스트 또는 역할                        | 패키지                     | 설치                                                  | Skills                               | 백그라운드 실행 및 복구                                                                                                                 | 관리 화면                                                                        |
| :-------------------------------------- | :------------------------- | :---------------------------------------------------- | :----------------------------------- | :-------------------------------------------------------------------------------------------------------------------------------------- | :------------------------------------------------------------------------------- |
| **OpenCode 1.x 및 OpenCode 2.x**        | `@omagents/omagents`       | `npx @omagents/omagents`                              | **31**: OmAgents 16 + Superpowers 15 | V1은 `task(background: true)`, V2는 항상 백그라운드에서 실행되는 네이티브 `subagent(...)` 사용. 프로세스 내 Core Job Board, 완료 전달 및 복구. | `/ps`, `parallel_status`, `cancel_task`, 부모 컨텍스트 결과 및 OpenCode TUI 상태 |
| **Codex**                               | `@omagents/omagents-codex` | `npx @omagents/omagents-codex`                        | **31**: OmAgents 16 + Superpowers 15 | Codex 네이티브 subagents. OpenCode 병렬 엔진과 DSH Web Job Board는 설치되지 않습니다.                                                   | Codex 네이티브 인터페이스와 skills                                               |
| **DeepSeek Harness (DSH)**              | `@omagents/omagents-dsh`   | `dsh plugin --profile web add @omagents/omagents-dsh` | **31**: OmAgents 16 + Superpowers 15 | 네이티브 비동기 `subagent` 생명주기, 프로세스 내 Board, 취소, 복구, `/ps`, `parallel_status`, `cancel_task`                         | 권한이 부여된 Remote `watchJobs` 스트림과 네이티브 React Web Job Board           |
| **Pi**                                  | `@omagents/omagents-pi`    | `npx @omagents/omagents-pi`                           | **31**: OmAgents 16 + Superpowers 15 | Session-local Core Job Board를 통한 실제 백그라운드 `pi` 자식 세션, `sessions/<parentSessionId>/board.jsonl`에 영구 저장, 취소 및 재시작 복구 지원                       | `/ps`, `parallel_status`, `cancel_task`, 부모 컨텍스트 결과                      |
| **공유 라이브러리(호스트 plugin 아님)** | `@omagents/core`           | 자동 의존성이며 사용자가 별도 설치하지 않음           | 공유 skill 정의와 Superpowers 자산   | 호스트 독립 실행 상태, 영속성, MCP 해석, research 자산 및 Python 환경                                                                   | 독립 UI 없음                                                                     |

모든 호스트 패키지는 동일 버전의 Core에만 의존하며 다른 호스트 패키지에는 의존하지 않습니다.

**OpenCode 1.x는 동결되었습니다.** 업스트림은 배포를 중단했고(마지막 릴리스 `v1.19.6`, 2026-11-17) 해당 설치 프로그램은 V1 플러그인을 로드할 수 없는 OpenCode 2로의 업그레이드를 안내합니다. OmAgents는 1.x 사용자가 계속 동작하도록 이중 엔트리포인트만 유지하며 V1 전용 기능은 추가하지 않고, **2027-05-01** 이후 첫 릴리스에서 이 지원을 제거합니다.
