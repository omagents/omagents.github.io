+++
title = "OmAgents"
description = "OmAgents는 OpenCode, Codex, DeepSeek Harness, Pi를 31개 skills, MCP 통합, 영구 백그라운드 작업, Loop Engineering, 적응형 Deep Research, 공유 LSP로 확장합니다."
template = "index.html"
[extra]
body_class = "homepage"
sectionid = "homepage"

[extra.hero]
eyebrow = "오픈 소스 멀티 호스트 agent 툴킷"
subtitle = "OpenCode, Codex, DeepSeek Harness, Pi를 위한 31개 skills, MCP, 영구 백그라운드 작업, Deep Research"
description = "OmAgents는 MIT 라이선스 툴킷으로, 네 개의 agent 호스트를 네이티브 도구, subagents, 인터페이스를 대체하지 않고 확장합니다. 공유 Core 패키지가 skills, MCP 해석, Job Board 상태, 리서치, Python 도구를 일관되게 유지합니다."
primary_button_text = "설치"
primary_button_url = "/topics/ko-install/"
secondary_button_text = "호스트 및 지원 매트릭스"
secondary_button_url = "/topics/ko-hosts/"
tertiary_button_text = "문서 보기"
tertiary_button_url = "/topics/ko/"
badges = [
  "MIT",
  "31개 skills",
  "4개 네이티브 호스트",
  "영구 Job Board",
  "MCP + Search Proxy",
  "Deep Research",
  "공유 LSP",
]

[extra.quickstart]
eyebrow = "빠른 시작"
title = "호스트에 맞게 OmAgents 설치"
note = "사용하는 호스트의 패키지를 선택하세요. 모든 설치 프로그램은 호스트 위치 인자를 받지 않으며 @omagents/core는 의존성으로 자동 설치됩니다."
command = '''# OpenCode
npx @omagents/omagents

# Codex
npx @omagents/omagents-codex

# DeepSeek Harness
dsh plugin --profile web add @omagents/omagents-dsh

# Pi
npx @omagents/omagents-pi'''
endpoint_note = "Node.js ^24.22.3 || >=26.13.1(DSH) · Python 기반 skills에는 PATH에 Python 3.11+ 필요"
link_text = "설치 가이드"
link_url = "/topics/ko-install/"

[extra.release]
title = "최신 릴리스"
heading = "OmAgents의 새로운 기능"
description = "다섯 패키지는 하나의 버전으로 정렬되어 함께 릴리스됩니다. 호스트 격리, 타입이 지정된 Job Board 결과, 공유 LSP, 적응형 Deep Research가 현재 가이드에 문서화되어 있습니다."
link_text = "릴리스 보기"
link_url = "https://github.com/omagents/omagents/releases"

[[extra.release_cards]]
eyebrow = "Skills 및 MCP"
title = "31개 skills와 공유 MCP 카탈로그"
description = "16개의 OmAgents skills와 15개의 고정 Superpowers skills, 네이티브 카탈로그의 온디맨드 로딩, 내장 Search Proxy와 로컬·원격 MCP 서버."
link_text = "Skills 및 라우팅"
link_url = "/topics/ko-skills/"

[[extra.release_cards]]
eyebrow = "백그라운드 작업"
title = "네이티브 수명 주기 기반 영구 Job Board"
description = "OpenCode, DSH, Pi는 호스트 네이티브 subagents를 유지하면서 범위 지정 artifact, 정직한 취소, 타입이 지정된 결과, 재시작 조정을 추가합니다."
link_text = "백그라운드 작업과 Job Board"
link_url = "/topics/ko-parallel-jobs/"

[[extra.release_cards]]
eyebrow = "리서치 및 인텔리전스"
title = "적응형 Deep Research와 공유 LSP"
description = "경계가 설정된 리서치 모드, lease 안전 dispatch, 결정론적 증거 감사, 미리보기 우선 편집을 제공하는 공유 LSP 엔진(안전한 변경은 Linux 전용)."
link_text = "Deep Research"
link_url = "/topics/ko-deep-research/"

[extra.capabilities_intro]
eyebrow = "기능"
title = "실제 agent 작업을 위한 인프라"
description = "OmAgents는 방법론 계층에 개입하지 않고 모든 호스트에 동일한 결정론적 기반을 제공합니다."

[[extra.capabilities]]
eyebrow = "Skills"
title = "31개 언어 중립적 skills"
description = "OmAgents와 Superpowers skills는 네 호스트 전체(OpenCode 1.x/2.x 포함)에서 하나의 카탈로그를 공유하며, 간결한 가이드 라우팅과 온디맨드 본문을 제공합니다."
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
description = "호스트 네이티브 subagents가 범위 지정 Job Board에 연결되어 취소 승인, 타입이 지정된 다중 작업 결과, 제한된 artifact 읽기, 재시작 복구를 제공합니다."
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

[extra.why_intro]
eyebrow = "OmAgents를 선택하는 이유"
title = "두 번째 agent loop 없는 역량 확장"
description = "기본은 네이티브, 중요한 곳은 결정론적, 상주 프롬프트는 작게."

[[extra.why]]
title = "기본은 네이티브"
description = "호스트 도구, subagents, 인터페이스가 주도권을 유지합니다. OmAgents는 상태, skills, MCP, 가드레일을 추가하지만 두 번째 agent loop, 두 번째 router, 강제 방법론은 추가하지 않습니다."

[[extra.why]]
title = "중요한 곳은 결정론적으로"
description = "코드가 상태, 예산, 리스, 검증, 타입이 지정된 결과, fail-closed 검사를 담당하고 모델은 의미, 서술, 리뷰 품질을 판단합니다."

[[extra.why]]
title = "프롬프트 부피 없이 역량 확장"
description = "간결한 가이드 라우팅과 Board/상태 컨텍스트만 작게 유지합니다. 전체 skills와 대규모 MCP schemas는 온디맨드로 로드되며, 매 턴 내용은 캐시된 기록 접두사를 깨지 않습니다."

[extra.hosts_runtime]
eyebrow = "런타임"
title = "하나의 Core, 네 개의 명시적 호스트 통합"
description = "호스트 패키지는 정렬된 Core 패키지에만 의존하며 다른 호스트에 의존하지 않습니다. 이미 사용하는 호스트를 선택하고 네이티브 워크플로를 유지하세요."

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

[extra.hosts_runtime_cta]
title = "호스트용 설치 프로그램으로 시작하세요"
description = "정확한 명령, 버전 요구 사항, 업데이트 동작은 설치 가이드를 참조하세요."
primary_text = "설치 가이드"
primary_url = "/topics/ko-install/"
secondary_text = "호스트 지원 매트릭스"
secondary_url = "/topics/ko-hosts/"

[extra.documentation]
eyebrow = "문서"
title = "모든 호스트를 위한 운영 가이드"
description = "설치, 호스트 차이, 기능, 리서치, LSP, Python, 보안, 릴리스 검사를 다룹니다."

[[extra.documentation_cards]]
title = "문서"
description = "설치, 호스트, skills, MCP, 병렬 작업, Loop Engineering, Deep Research, LSP, Python, 보안, 개발의 모든 항목을 탐색하세요."
button_text = "주제별 문서"
button_url = "/topics/ko/"

[[extra.documentation_cards]]
title = "호스트와 설치"
description = "OpenCode, Codex, DeepSeek Harness, Pi에 맞는 패키지를 선택하고 각 통합이 설치하는 내용을 확인하세요."
button_text = "설치 가이드"
button_url = "/topics/ko-install/"

[[extra.documentation_cards]]
title = "Job Board와 MCP"
description = "백그라운드 작업을 검사하고 안전하게 취소하며 범위 지정 artifact를 읽고, 내장 MCP 카탈로그와 Search Proxy 폴백을 이해합니다."
button_text = "백그라운드 작업"
button_url = "/topics/ko-parallel-jobs/"

[[extra.documentation_cards]]
title = "보안과 개발"
description = "신뢰 경계, Linux 전용 안전 읽기와 변경, 릴리스에 사용하는 오프라인 검증 게이트를 검토하세요."
button_text = "보안 가이드"
button_url = "/topics/ko-security/"

[extra.cta]
title = "호스트를 확장할 준비가 되셨나요?"
description = "OpenCode, Codex, DeepSeek Harness, Pi 패키지를 설치한 뒤 가이드와 GitHub 소스를 살펴보세요."
primary_text = "설치 가이드"
primary_url = "/topics/ko-install/"
secondary_text = "GitHub에서 보기"
secondary_url = "https://github.com/omagents/omagents"
+++
