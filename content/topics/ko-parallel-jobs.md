+++
title = "백그라운드 작업과 Job Board"
description = "OpenCode, DSH, Pi가 네이티브 백그라운드 subagents, 범위 지정 결과, 취소, transcript, 복구를 관찰하는 방식."
+++

## Board 소유권과 범위 지정 결과

Board 소유권은 profile 전체가 아니라 프로세스 또는 parent Session 단위로 분리됩니다. OpenCode V2와 DSH는 프로세스 내 메모리 Core `JobBoard`를 사용하며, 오래된 저장소가 손상되어도 네이티브 `subagent`/`subagent_fork`는 계속 사용할 수 있습니다. DSH Remote와 React wire 동작은 그대로입니다. Pi는 각 parent Session의 이벤트를 `<config-dir>/omagents/sessions/<parentSessionId>/board.jsonl`에 기록하고 자식 세션과 transcripts도 같은 Session 디렉터리에 둡니다. 같은 Session을 여는 두 번째 활성 Pi 프로세스는 읽기 전용이며, 죽은 잠금이나 읽을 수 없는 잠금은 자동으로 인계합니다. 쓸 수 없는 config 디렉터리에서는 영속 continuation이 없는 메모리 Board를 사용합니다. 시작 재조정은 Session 내부에서 Fail-Open입니다. 활성 PID가 없는 작업은 `interrupted`가 되고, 종료 작업이 running으로 되돌아가지 않으며, queued prompt는 재생되지 않습니다. Board Service, profile tenure, `recovery_required` 복구 절차, 레거시 파일 온라인 마이그레이션은 없습니다. Research의 run 범위 sealed plan과 권한 경계는 유지됩니다.

결과는 불투명한 ID로 artifact를 참조할 수 있으며 OpenCode, DSH, Pi에서 `read_artifact`로 읽습니다. 오프셋은 바이트 단위이고 한 번의 호출은 최대 64 KiB를 반환하며, 모든 호출은 job 범위를 다시 확인하고 없는 ID와 범위 밖 ID에 같은 not-found를 반환합니다. 타입이 지정된 결과는 내용 해시로 식별되므로 요약이 같더라도 새 페이로드는 다시 전달되며, 레거시 요약이 이를 덮어쓰지 않습니다. 종료 상태는 전체 프로세스 트리가 회수되었음을 증명하지 않습니다. Pi는 직접 leader의 증거만 기록하고 자손 상태는 `unknown`으로 유지합니다.

## OpenCode V2 Job Board 전달

OpenCode V2는 휴리스틱 유휴 확인 전까지 `pending` 및 이전에 `injected`였던 결과를 기본 컨텍스트에서 계속 전달 대상으로 유지하므로 확인되지 않은 결과는 여러 기본 컨텍스트에서 반복될 수 있습니다. 실제로 누락된 결과/오류가 나중에 보완되면 이미 확인된 후에도 알림이 다시 열립니다. 전달은 최선형(best-effort)이며 비정상 종료 등 전달 결과가 불확실한 경우 중복이 발생할 수 있습니다. 확인은 모델이 내용을 이해했음이나 exactly-once(정확히 한 번) 전달을 증명하지 않습니다. `parallel_status`는 보존된 모든 레코드에 대한 권위 있는 완전한 읽기이며 프롬프트 미리보기는 이를 대체하지 않습니다.

## DSH Job Board 동작

DSH 패키지는 skills만 제공하는 plugin이 아니라 완전한 Host와 Web Client를 설치합니다. Web Job Board는 revision이 있는 Remote whole-set frames를 사용하고 재연결 후 새 baseline에서 시작하며 실행 중인 job을 polling하지 않습니다. all/running/attention/finished 필터, 결과 및 오류 세부 정보, 알림 상태, 취소 확인, stale/permission/degraded 보기와 DSH 테마 통합을 제공합니다.

취소 요청이 수락되었다는 것은 종료가 확인되었다는 뜻이 아닙니다. 로컬 중단은 자식 에이전트의 **현재 turn**만 중지하며 **descendants는 별도로 취소하지 않는 한 계속 실행**됩니다. **External one-shot** 실행은 영구적으로 중지되며 **재개할 수 없습니다**. UI에서 세부 정보를 보아도 모델 알림이 acknowledge되지 않습니다.

재시작 후 DSH는 빈 프로세스 내 Board에서 시작해 새 runtime만 추적하며, runtime 내에서는 활성 job을 호스트의 권위 있는 상태와 대조합니다. **권위 있게 관찰 가능한 활성 실행이 없을 때만** 결과가 없거나 읽을 수 없는 job이 `interrupted`가 되며 성공이 꾸며지지 않습니다. 관찰된 **active external** 실행은 **cold session-not-found**(콜드 시작 시 Session 누락)에서도 활성 상태로 유지되며 중단으로 잘못 분류되지 않습니다. Remote 접근은 활성 DSH profile과 권한이 부여된 parent-session scope로 제한됩니다. UI, 취소, 복구, 권한 부여, 보안 및 문제 해결은 [DSH 패키지 가이드](https://github.com/omagents/omagents/blob/main/packages/dsh/README.md)와 [Job Board 가이드](https://github.com/omagents/omagents/blob/main/packages/dsh/docs/job-board.md)를 참조하세요.

## Pi Job Board 동작

Pi 패키지는 `subagent`, `subagent_fork`, `send_message`, `subagent_log`, `wait_for_jobs`, `parallel_status`, `cancel_task`, `/ps`, `/agents`, `/send`를 등록합니다. 각 `subagent`는 `OMAGENTS_PI_ROLE=subagent`로 독립적인 `pi` 자식 프로세스를 시작하고 즉시 반환하므로 하나의 assistant 메시지에서 여러 lane을 시작할 수 있습니다. 영속 lane은 독립 attempt로 구성되며, `send_message`는 유휴 lane을 재개하거나 다음 attempt를 큐에 넣고, `subagent_fork`는 부모의 완료된 턴만 상속합니다. 턴 중간 steering은 없습니다. 레코드는 `<config-dir>/omagents/sessions/<parentSessionId>/board.jsonl`에 저장되며, config 디렉터리는 `PI_CODING_AGENT_DIR` 또는 `~/.pi/agent`입니다. `subagent_log`는 제한된 승인 transcript 조각을 읽고, 실패한 작업의 Board 노트와 `wait_for_jobs`에 짧은 실패 추적을 추가하며, TUI 편집기 위에 비모달 실시간 활동을 표시합니다. `/ps <job-id>`는 lane 상세를, `/ps history <job-id>`는 transcript 오버레이를 엽니다(pin 모드는 없습니다). 편집기 위 라이브 스트립은 "지금 무엇이 실행 중인가"만 보여 줍니다. 300 ms보다 오래 실행되는 부모 도구 호출과 백그라운드 lane이 최대 4행을 공유하며, 실행 중인 행이 먼저 오고, 정렬된 glyph/이름/경과 시간 열과 스피너, 안정적인 말줄임표로 표시됩니다. 실행 중인 `wait_for_jobs`는 `N lanes · N running · N done` 한 행으로 접혀 해당 lane 행을 숨기며, 도구 행은 호출이 끝나는 즉시 사라집니다. 완료된 lane은 빈 자리가 있을 때만 마지막 tool과 최종 assistant 메시지를 정적으로 표시하고, Board 노트 전달 후 또는 메인 세션의 새 turn에서 사라지지만 `/agents`와 `/ps`에는 이력이 남습니다. `wait_for_jobs`와 `parallel_status`의 도구 행은 원시 줄바꿈 텍스트 대신 정렬된 컴팩트 표, `└` 힌트, 내어쓰기 들여쓰기 확장으로 표시됩니다. transcript는 제한된 파생 artifact이며(원시 stdout/stderr artifact가 계속 정규 소스), 실시간 활동은 프로세스 내 로컬이고, 완료된 신뢰된 research 작업의 transcript는 메모리에만 유지됩니다. 자식 세션은 `omagents/sessions/<parentSessionId>/subagents/`에 평문 민감 데이터로 저장되며 자동 GC는 없습니다. 재개 시 원래 session cwd를 상속하며, 연구/저하된 Board는 `pi --mode json -p --no-session`으로 continuation할 수 없고, 정리는 Pi 세션 선택기의 **All** 보기에서 수행합니다.

`wait_for_jobs`는 현재 세션의 작업을 기본 120000밀리초 타임아웃으로 대기하며 `settled`, `timeout`, `aborted`, `no-active`를 반환합니다. 타임아웃은 자식 실패가 아닙니다. Board 변경과 15초 하트비트는 대화에 들어가지 않는 partial results로 도구 행을 업데이트하며, 결과 본문은 여전히 Board 노트로 전달됩니다. 대기를 중단해도 자식은 취소되지 않습니다. 명시적 조인에 사용하거나 TUI 턴을 종료하고 wake-on-idle이 워크플로를 재개하도록 둘 수 있습니다. 네이티브 `agent_start`/`agent_settled` 추적은 대기 중인 결과가 있는 유휴 TUI 부모에만 중복 제거된 경량 `omagents-board-wakeup`을 한 번 보냅니다(별칭과 상태만 포함하며 결과 본문은 절대 포함하지 않습니다). 작업 중이거나 대기 중인 부모는 일반 Board 노트를 사용하며, 비-TUI 세션과 시작 재조정은 자동 깨우기를 하지 않습니다. `sleep` 폴링은 항상 금지됩니다.

실제 자식 프로세스 결과가 완료를 결정하며 비활성만으로는 작업이 완료 처리되지 않습니다. 명시적 `OMAGENTS_PI_TASK_TIMEOUT_MS` 기한(기본 1시간, 출력마다 재설정, 0 이하는 비활성화) 동안 출력이 없는 자식은 `CHILD_TIMEOUT`으로 `failed` 기록되며 `SIGTERM`을 보낸 뒤 5초 후 `SIGKILL`을 보냅니다. 취소 역시 `SIGTERM`을 보내고 5초 후 `SIGKILL`로 에스컬레이션하며 자식이 종료될 때까지 `cancelling` 상태로 남습니다. 수락만으로는 `cancelled`가 아닙니다. 각 parent Session은 live-PID `session.lock`을 소유하며 같은 Session을 여는 두 번째 활성 Pi 프로세스는 읽기 전용으로 lane을 변경하거나 계속할 수 없습니다. 죽은 잠금이나 읽을 수 없는 잠금은 자동으로 인계되며, config 디렉터리를 사용할 수 없으면 영속 continuation이 없는 임시 메모리 Board를 사용합니다. 부모 재시작은 미완료 작업을 `interrupted`로 재조정하며 OmAgents는 이전 프로세스에 다시 연결하거나 성공을 추론하지 않습니다. Pi에는 acknowledgement 경계가 없으므로 종료 결과는 한 번 주입되고 `injected`로 유지됩니다. `parallel_status`가 권위 있는 전체 읽기입니다.

## Pi 세션 및 파일 기록

Pi는 `OMAGENTS_PI_FILE_HISTORY=1`로 대화와 파일의 결합 전환을 선택할 수 있습니다. 관리되는 `/tree`, `/fork`, `/clone`, `/resume`는 대화 위치와 Git 작업 트리 상태를 함께 복원하며 `/new`는 새 기준선을 기록합니다. 파일 전용 복원, `/rewind`, 모델 도구는 제공하지 않습니다. 스냅샷은 워크트리별 전용 bare Git 저장소 `<config-dir>/omagents/file-history/<workspace-id>/snapshot.git`에 저장되고, 바인딩은 숨겨진 Pi custom entry와 fork 계보에 기록됩니다. 사용자 저장소의 HEAD, index, refs, stash, object database는 수정되지 않습니다. 저장소에는 평문의 민감한 로컬 데이터가 포함되며 백업이 아닙니다. 전환은 TUI 확인이 필요하며 헤드리스 복원, 비어 있지 않은 파일 복원과 분기 요약의 결합, 교차 워크트리 resume, 서브모듈, 바인딩 없는 기존 위치에서 fail closed 합니다. 사람 전용 `omagents-pi-history` CLI는 기본 dry-run인 도달 가능성 GC(`--apply --yes`는 모든 Pi 프로세스 중지 확인 필요), 명시적 `forget`, recovery inspect/accept/rollback을 제공합니다. 유지된 세션 또는 fork가 참조하는 스냅샷은 오래되었다는 이유만으로 삭제되지 않습니다.
