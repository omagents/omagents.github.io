+++
title = "OmAgents"
description = "OmAgents는 네 가지 agent 호스트에 31개 skills, MCP, 백그라운드 작업, Deep Research를 확장하며, Steward는 자체 호스팅 멀티 리포지토리 유지보수 agent로 구현된 MVP · 미공개입니다."
template = "index.html"
[extra]
body_class = "homepage"
sectionid = "homepage"

[extra.hero]
eyebrow = "OMAGENTS 프로젝트 · 개방형 agent 인프라"
title = "프롬프트를 넘어서는 agent."
subtitle = "agent에는 역량을, 리포지토리에는 추진력을."
description = "OmAgents는 사용 중인 agent 호스트에 영구 skills, MCP, 백그라운드 작업, 리서치, 코드 인텔리전스를 추가합니다. Steward는 명시적으로 허용된 리포지토리를 유지보수하는 구현된 미공개 MVP agent입니다."
primary_text = "OmAgents 설치"
primary_url = "/topics/ko-install/"
secondary_text = "Steward 살펴보기"
secondary_url = "/topics/ko-steward/"
tablist_label = "제품 선택"

[extra.projects]
title = "두 프로젝트, 하나의 방향."
description = "현재 사용하는 agent를 확장하거나 리포지토리에 구현된 유지보수 런타임을 평가해 보세요."

[extra.omagents]
name = "OmAgents"
status = "사용 가능"
kicker = "01 / 역량 플레인"
title = "하나의 툴킷으로 네 가지 네이티브 agent 호스트에 일관된 역량을 제공합니다."
description = "OmAgents는 OpenCode, Codex, DeepSeek Harness, Pi의 네이티브 도구, subagents, 인터페이스를 대체하지 않고 확장하는 MIT 라이선스 툴킷입니다. 정렬된 하나의 Core가 31개 skills, MCP 해석, Deep Research, Python 도구, 공유 LSP를 네 호스트에서 일관되게 유지하며, Job Board 상태와 복구 의미는 호스트에 따라 다릅니다. 사용 중인 호스트의 패키지만 설치하면 @omagents/core도 의존성으로 자동 설치됩니다."
hosts = ["OpenCode", "Codex", "DeepSeek Harness", "Pi"]
capabilities = ["31개 skills", "MCP", "호스트 네이티브 작업", "Deep Research", "공유 LSP"]
quickstart_eyebrow = "빠른 시작"
quickstart_kind = "설치"
quickstart_title = "호스트에 맞게 OmAgents 설치"
quickstart_note = "사용하는 호스트의 패키지를 선택하세요. 모든 설치 프로그램은 호스트 위치 인자를 받지 않으며 @omagents/core는 의존성으로 자동 설치됩니다."
quickstart_command = '''# OpenCode
npx @omagents/omagents

# Codex
npx @omagents/omagents-codex

# DeepSeek Harness
dsh plugin --profile web add @omagents/omagents-dsh

# Pi
npx @omagents/omagents-pi'''
quickstart_endpoint_note = "Node.js ^24.22.3 || >=26.13.1(DSH) · Python 기반 skills에는 PATH에 Python 3.11+ 필요"
quickstart_link_text = "설치 가이드"
quickstart_link_url = "/topics/ko-install/"
docs_link_text = "문서"
docs_link_url = "/topics/ko/"
install_link_text = "OmAgents 설치"
install_link_url = "/topics/ko-install/"
hosts_link_text = "호스트 및 지원 매트릭스"
hosts_link_url = "/topics/ko-hosts/"
releases_link_text = "릴리스"
releases_link_url = "https://github.com/omagents/omagents/releases"
repository_link_text = "OmAgents GitHub"
repository_link_url = "https://github.com/omagents/omagents"
version = "0.31.0"

[extra.steward]
name = "Steward"
status = "구현된 MVP · 미공개"
badges = ["구현된 MVP · 미공개", "자체 호스팅", "Podman 샌드박스", "GitHub / Gitea / GitLab", "Draft PR/MR", "사람 검토"]
kicker = "02 / 유지보수 플레인"
title = "샌드박스 검증과 사람의 승인 아래 저장소 유지보수를 지속적으로 진행합니다."
description = "Steward는 GitHub, Gitea, GitLab을 위한 구현된 미공개 MVP 런타임을 갖춘 자체 호스팅 단일 머신 유지보수 agent입니다. 샌드박스 Pi worker와 신뢰된 daemon Publisher가 권한이 부여된 Issue 작업, Draft PR/MR, 신뢰된 리뷰, 제한된 네이티브 CI 대응, opt-in 의존성 업데이트 호환성 리뷰를 지원합니다. API-only observe 모드로 시작하세요. 프로덕션 draft-pr에는 real-Podman, 적대적 수용 검사, openstor go/no-go 체크리스트가 필요하며 Steward는 저장소 CI 실행, approve, merge, 기본 브랜치 직접 push를 하지 않습니다."
status_note = "MVP 런타임, CLI, 오프라인 테스트가 구현되었지만 아직 미공개이며 pilot은 완료되지 않았습니다. 프로덕션 draft-pr 쓰기에는 real-Podman, 적대적 수용 검사, openstor go/no-go 체크리스트가 필요합니다."
quickstart_eyebrow = "배포 이미지 · DOCKER COMPOSE"
quickstart_status = "pilot 미완료"
quickstart_title = "docker compose로 Steward 실행"
quickstart_note = "하나의 이미지가 daemon과 샌드박스 worker를 모두 실행합니다. steward.yaml(config/steward.example.yaml에서 시작)과 설정에서 env:NAME으로 참조되는 시크릿을 담은 .env를 준비한 뒤 doctor로 검증하세요."
quickstart_command = '''# 1. Get the delivery image and the compose file
docker pull ghcr.io/omagents/steward:canary
curl -fsSL -o docker-compose.yaml \
  https://raw.githubusercontent.com/omagents/steward/main/deploy/compose/docker-compose.yaml
curl -fsSL -o steward.yaml \
  https://raw.githubusercontent.com/omagents/steward/main/config/steward.example.yaml

# 2. In steward.yaml set agent.image to the image you pulled and fill in
#    providers/repos; secrets referenced as env:NAME go into .env
printf 'STEWARD_GITHUB_TOKEN=<your-token>
STEWARD_MODEL_API_KEY=<your-model-key>
' > .env

# 3. Migrate once, then start (compose has no init step; the Helm chart does)
docker compose -f docker-compose.yaml run --rm steward steward db migrate --config /etc/steward/steward.yaml
docker compose -f docker-compose.yaml up -d

# 4. Verify
docker compose -f docker-compose.yaml exec steward steward doctor --config /etc/steward/steward.yaml'''
quickstart_endpoint_note = "구현된 MVP · 미출시 · 파일럿 전. daemon 컨테이너는 중첩 rootless Podman을 위해 특권으로 실행되며, worker는 네트워크 격리를 유지합니다. Helm chart는 튜토리얼을 참조."
quickstart_link_text = "Steward 설치 튜토리얼"
quickstart_link_url = "/topics/ko-steward/"
providers = ["GitHub", "Gitea", "GitLab"]
workflow_summary = ["샌드박스 Pi worker", "신뢰된 Publisher", "Draft PR/MR", "사람 검토"]
overview_link_text = "Steward 개요 읽기"
overview_link_url = "/topics/ko-steward/"
design_link_text = "설계 사양"
design_link_url = "https://github.com/omagents/steward/blob/main/docs/specs/2026-12-27-steward-design.md"
plan_link_text = "구현 계획"
plan_link_url = "https://github.com/omagents/steward/blob/main/docs/plans/2026-12-27-steward-implementation.md"
runbooks_link_text = "Runbooks"
runbooks_link_url = "https://github.com/omagents/steward/tree/main/docs/runbooks"
repository_link_text = "Steward GitHub"
repository_link_url = "https://github.com/omagents/steward"

[extra.release]
title = "프로젝트 최신 소식"
heading = "두 주력 프로젝트, 하나의 엔지니어링 방향."
description = "OmAgents는 사용할 수 있습니다. Steward는 구현된 미공개 MVP이며 pilot은 완료되지 않았습니다."
link_text = "릴리스 보기"
link_url = "https://github.com/omagents/omagents/releases"

[[extra.release_cards]]
id = "omagents"
eyebrow = "OMAGENTS · 사용 가능"
title = "OmAgents 0.31.0"
description = "0.31.0 RC는 Deep Research plan brief, 한 단계 evidence 완료 helper, Pi 라이브 도구 스트립을 추가하며 31개 skills, MCP, 호스트 네이티브 작업, 공유 LSP를 제공합니다."
link_text = "OmAgents 릴리스"
link_url = "https://github.com/omagents/omagents/releases"

[[extra.release_cards]]
id = "steward"
eyebrow = "STEWARD · 구현된 MVP"
title = "구현되었지만 미공개인 MVP 런타임"
description = "CLI, provider 어댑터, 샌드박스 Pi worker, 신뢰된 Publisher, 스토리지 및 유지보수 흐름이 구현되었지만 pilot은 완료되지 않았고 프로덕션 준비도 검증되지 않았습니다."
link_text = "구현 상태 읽기"
link_url = "https://github.com/omagents/steward#status"

[[extra.release_cards]]
eyebrow = "공유 방향"
title = "네이티브 도구, 검사 가능한 상태, 사람의 권한."
description = "두 개의 독립 코드베이스가 결정론적 guardrail과 실제 워크플로를 공유하며, 두 번째 agent loop가 아닙니다."
link_text = "두 프로젝트 보기"
link_url = "https://github.com/omagents"

[extra.capabilities_intro]
eyebrow = "OMAGENTS · 사용 가능"
title = "실제 agent 작업을 위한 인프라"
description = "OmAgents는 방법론 계층에 개입하지 않고 모든 호스트에 동일한 결정론적 기반 요소를 제공합니다."

[[extra.capabilities]]
eyebrow = "Skills"
title = "31개 언어 중립적 skills"
description = "31개 skills 카탈로그는 네 호스트에서 동일하며, OpenCode, DSH, Pi는 간결한 가이드 라우팅과 온디맨드 본문을 제공하고 Codex는 설치 시 구성을 생성합니다."
highlights = ["OmAgents 16 + Superpowers 15", "언어 중립 라우팅"]
icon = "skills"
link_text = "Skills 가이드 읽기"
link_url = "/topics/ko-skills/"

[[extra.capabilities]]
eyebrow = "호스트"
title = "OpenCode, Codex, DSH, Pi"
description = "각 패키지는 대상 호스트에 맞게 적응합니다: OpenCode 이중 V1/V2 진입점, Codex 설치 프로그램, 타입이 지정된 DSH Host와 Web Client, 실제 Pi 확장."
highlights = ["네이티브 인터페이스 유지", "정렬된 Core"]
icon = "hosts"
link_text = "호스트 비교"
link_url = "/topics/ko-hosts/"

[[extra.capabilities]]
eyebrow = "병렬 실행"
title = "검사할 수 있는 백그라운드 작업"
description = "OpenCode, DSH, Pi는 범위 지정 Board, 취소 승인, 타입 결과, 제한된 artifact 읽기, 프로세스 내 또는 Session 로그 복구를 제공하며 Codex는 네이티브 subagents를 유지합니다."
highlights = ["/ps, parallel_status, cancel_task", "타입 결과 + 64 KiB 읽기"]
icon = "jobs"
link_text = "Job Board 가이드"
link_url = "/topics/ko-parallel-jobs/"

[[extra.capabilities]]
eyebrow = "리서치"
title = "Deep Research와 코드 인텔리전스"
description = "엄격한 예산과 Jinja2 보고서를 갖춘 적응형 리서치 모드, 진단·탐색·미리보기 우선 편집을 제공하는 공유 LSP 도구."
highlights = ["증거 기반 리서치", "미리보기 우선 LSP 편집"]
icon = "research"
link_text = "Deep Research 가이드"
link_url = "/topics/ko-deep-research/"

[extra.maintenance]
eyebrow = "STEWARD · 구현된 MVP"
title = "제동 장치를 내장한 유지보수 루프."
description = "구현된 런타임은 worker를 신뢰하지 않고 CI를 git 플랫폼에 유지하며 게시를 fail-closed로 처리합니다. 자동화는 변경을 준비하고 ready for review로 전환할 수 있지만 approve하거나 merge할 수는 없습니다. 프로덕션 rollout에는 적대적 수용 검사와 openstor pilot이 필요합니다."
workflow_label = "구현된 워크플로"

[[extra.steward_steps]]
title = "권한 부여"
description = "검증된 리포지토리 writer 또는 maintainer가 구성된 label을 적용합니다. 런타임은 작업 전에 권한과 콘텐츠 출처를 다시 확인합니다."

[[extra.steward_steps]]
title = "샌드박스에서 작업"
description = "Pi RPC worker가 SCM token, daemon 비밀, 실제 모델 자격 증명 없이 범위가 제한된 patch를 준비합니다."

[[extra.steward_steps]]
title = "검증 후 Draft 게시"
description = "daemon 측 Publisher가 새로 검증을 수행하고 Draft 변경 요청을 생성하거나 업데이트합니다."

[[extra.steward_steps]]
title = "플랫폼 CI 관찰"
description = "네이티브 플랫폼 CI는 외부에서 실행됩니다. 런타임은 결과와 사용 가능한 로그를 읽고 동일 브랜치에서 범위가 제한된 수정만 허용합니다."

[[extra.steward_steps]]
title = "사람의 검토 및 병합"
description = "최신 검사를 통과하고 ready validator 검증을 통과하면 검토 준비 상태로 전환할 수 있습니다. 승인과 병합은 사람이 수행합니다."

[[extra.steward_safeguards]]
title = "신뢰되지 않은 worker, 신뢰된 Publisher"
description = "worker는 신뢰되지 않은 patch를 준비하며, daemon 측 Publisher만 새로운 검증 후 push하거나 쓰기 API를 호출할 수 있습니다."

[[extra.steward_safeguards]]
title = "플랫폼 CI는 외부에 유지"
description = "GitHub Actions, GitLab CI, Gitea Actions가 리포지토리 CI를 실행합니다. Steward는 CI를 통합하거나 실행하지 않습니다."

[[extra.steward_safeguards]]
title = "Fail-closed 게시"
description = "불확실성, 오래된 head, 잘못된 diff, 누락된 로그 또는 사용할 수 없는 스캐너가 있으면 추측하지 않고 자동화를 중지합니다."

[[extra.steward_safeguards]]
title = "Draft 전용, 사람이 병합"
description = "Steward는 승인하거나 병합하지 않습니다. 검사와 ready validator가 통과할 때까지 변경 요청은 Draft 상태로 유지됩니다."

[extra.shared_intro]
eyebrow = "공유 엔지니어링 원칙"
title = "경계는 달라도 원칙은 같습니다."
description = "두 개의 독립 코드베이스가 네이티브 워크플로, 검사 가능한 상태, 결정론적 guardrail을 공유합니다."

[[extra.shared_principles]]
title = "중요한 곳에서는 네이티브"
description = "OmAgents는 호스트 도구와 인터페이스를 보존하며, Steward는 Pi와 git 플랫폼의 네이티브 변경 요청 및 CI 표면을 사용합니다."

[[extra.shared_principles]]
title = "검사 가능한 상태"
description = "OmAgents는 범위가 지정된 작업 상태를 제공하며 지속성 의미는 호스트에 따라 다릅니다. Steward는 work-key ticket, 멱등성, 복구를 사용합니다."

[[extra.shared_principles]]
title = "결정론적 guardrail"
description = "코드가 예산, 검증, 상태 전환을 담당합니다. 불확실하거나 권한이 부여되지 않은 Steward 게시는 추측하지 않고 중지됩니다."

[extra.ecosystem]
eyebrow = "생태계"
title = "사용 중인 호스트와 git 플랫폼을 그대로."
description = "OmAgents는 네 가지 agent 호스트에서 사용할 수 있습니다. Steward의 구현된 MVP는 리포지토리별 명시적 허용 목록과 외부 플랫폼 CI를 전제로 세 가지 provider API를 대상으로 합니다."
hosts_title = "사용 가능한 호스트 통합"
providers_title = "구현된 provider 어댑터 · pilot 미완료"

[[extra.hosts_runtime_cards]]
title = "OpenCode"
description = "이중 V1/V2 plugin 진입점, 네이티브 백그라운드 task와 subagent 가로채기, /ps, Board 도구, 자체 저장소 중복 방지 가드. OpenCode 1.x 지원은 2027-05-01까지 동결됩니다."

[[extra.hosts_runtime_cards]]
title = "Codex"
description = "독립 설치 프로그램이 skills, MCP 구성, hooks, 선택적 LSP 서버 복사본을 생성합니다. Codex 네이티브 subagents는 그대로 유지됩니다."

[[extra.hosts_runtime_cards]]
title = "DeepSeek Harness"
description = "타입이 지정된 Host와 네이티브 React Web Client: 프로세스 내 Board, 권한 있는 Remote watch 스트림, 온디맨드 MCP 로딩, 지연 네이티브 skill provider, /ps."

[[extra.hosts_runtime_cards]]
title = "Pi"
description = "실제 pi 자식 세션, parent Session별 영구 Board, subagent_log, wait_for_jobs 조인, wake-on-idle, 조용한 시작, 선택적 파일 기록."

[[extra.provider_cards]]
title = "GitHub"
description = "Draft PR, 네이티브 Actions 검사와 로그, 신뢰된 리뷰, fail-closed 게시가 구현되었지만 대상 환경 검증이 필요합니다."

[[extra.provider_cards]]
title = "Gitea"
description = "WIP/Draft PR 처리, 네이티브 상태 검사, 명시적 WIP 접두사, provider별 검증이 구현되었습니다. MVP에서는 실패 로그를 사용할 수 없으므로 맹목적인 수정을 시도하지 않습니다."

[[extra.provider_cards]]
title = "GitLab"
description = "Draft MR, 네이티브 파이프라인, quick action 무력화, fail-closed 게시가 구현되었지만 대상 환경 검증이 필요합니다."

[extra.documentation]
eyebrow = "문서"
title = "다음 레이어 선택"
description = "사용 가능한 호스트 통합으로 시작하거나 agent 역량을 살펴보거나 Steward의 구현된 MVP와 배포 경계를 평가하세요."

[[extra.documentation_cards]]
title = "OmAgents 문서"
description = "설치, 호스트, skills, MCP, 백그라운드 작업, Deep Research, LSP, Python 도구, 보안 및 개발."
button_text = "OmAgents 문서 보기"
button_url = "/topics/ko/"

[[extra.documentation_cards]]
title = "Steward 문서"
description = "개요, 구현 상태, 안전 모델, 설계와 구현 계획, 배포 및 provider E2E runbooks, 소스 리포지토리."
button_text = "Steward 살펴보기"
button_url = "/topics/ko-steward/"

[extra.cta]
title = "지금 작업 중인 곳에서 시작하세요."
description = "터미널의 agent를 확장하고, 리포지토리에 구현된 유지보수 MVP를 평가하거나, GitHub에서 두 프로젝트를 팔로우하세요."
primary_text = "OmAgents 설치"
primary_url = "/topics/ko-install/"
secondary_text = "Steward 살펴보기"
secondary_url = "/topics/ko-steward/"
tertiary_text = "GitHub에서 두 프로젝트 보기"
tertiary_url = "https://github.com/omagents"
+++
