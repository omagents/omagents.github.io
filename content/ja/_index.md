+++
title = "OmAgents"
description = "OmAgents は4つの agent ホストに 31 skills、MCP、バックグラウンド jobs、Deep Research を拡張し、Steward はセルフホスト型マルチリポジトリ保守 agent として実装済み MVP · 未公開です。"
template = "index.html"
[extra]
body_class = "homepage"
sectionid = "homepage"

[extra.hero]
eyebrow = "OMAGENTS プロジェクト · オープン agent インフラ"
title = "プロンプトの先へ、agent を。"
subtitle = "agent に能力を。リポジトリに推進力を。"
description = "OmAgents は使用中の agent ホストに永続的な skills、MCP、バックグラウンドワーク、リサーチ、コードインテリジェンスを追加します。Steward は、明示的に許可されたリポジトリを保守する実装済みの未公開 MVP agent です。"
primary_text = "OmAgents をインストール"
primary_url = "/topics/ja-install/"
secondary_text = "Steward を見る"
secondary_url = "/topics/ja-steward/"
tablist_label = "製品を選択"

[extra.projects]
title = "2つのプロジェクト、1つの方向性。"
description = "使用中の agent を拡張するか、リポジトリ向けに実装された保守ランタイムを評価できます。"

[extra.omagents]
name = "OmAgents"
status = "利用可能"
kicker = "01 / 能力プレーン"
title = "4つのネイティブ agent ホストに、1つの整列された能力基盤を。"
description = "OmAgents は、OpenCode、Codex、DeepSeek Harness、Pi のネイティブなツール、subagents、インターフェースを置き換えずに拡張する MIT ライセンスのツールキットです。整列された1つの Core が、31 skills、MCP 解決、Deep Research、Python ツール、共有 LSP を4つのホスト間で一貫させ、Job Board の状態と復旧の意味はホストごとに異なります。使用するホストのパッケージをインストールするだけで、@omagents/core も依存関係として自動的に導入されます。"
hosts = ["OpenCode", "Codex", "DeepSeek Harness", "Pi"]
capabilities = ["31 skills", "MCP", "ホストネイティブ jobs", "Deep Research", "共有 LSP"]
quickstart_eyebrow = "クイックスタート"
quickstart_kind = "インストール"
quickstart_title = "ホストに合わせて OmAgents をインストール"
quickstart_note = "使用するホストのパッケージを選択してください。すべてのインストーラーはホスト位置引数を受け取らず、@omagents/core は依存関係として自動的にインストールされます。"
quickstart_command = '''# OpenCode
npx @omagents/omagents

# Codex
npx @omagents/omagents-codex

# DeepSeek Harness
dsh plugin --profile web add @omagents/omagents-dsh

# Pi
npx @omagents/omagents-pi'''
quickstart_endpoint_note = "Node.js ^24.22.3 || >=26.13.1（DSH）· Python ベースの skills には PATH 上の Python 3.11+ が必要"
quickstart_link_text = "インストールガイド"
quickstart_link_url = "/topics/ja-install/"
docs_link_text = "ドキュメント"
docs_link_url = "/topics/ja/"
install_link_text = "OmAgents をインストール"
install_link_url = "/topics/ja-install/"
hosts_link_text = "ホストとサポートマトリクス"
hosts_link_url = "/topics/ja-hosts/"
releases_link_text = "リリース"
releases_link_url = "https://github.com/omagents/omagents/releases"
repository_link_text = "OmAgents の GitHub"
repository_link_url = "https://github.com/omagents/omagents"
version = "0.31.0"

[extra.steward]
name = "Steward"
status = "実装済み MVP · 未公開"
badges = ["実装済み MVP · 未公開", "セルフホスト", "Podman サンドボックス", "GitHub / Gitea / GitLab", "Draft PR/MR", "人間によるレビュー"]
kicker = "02 / 保守プレーン"
title = "サンドボックス化された変更と人間の承認で、リポジトリの保守を前へ進める。"
description = "Steward は、GitHub、Gitea、GitLab 向けの実装済み・未公開 MVP を持つ、セルフホスト型の保守 agent です。Pi worker と信頼された Publisher が、Issue 作業、Draft PR/MR、レビュー、CI 応答、依存関係レビューを処理します。observe モードから開始し、本番 draft-pr には real-Podman、敵対的受入れ検査、openstor pilot が必要です。リポジトリ CI、approve、merge、default branch への直接 push は行いません。"
status_note = "MVP ランタイム、CLI、オフライン tests は実装済みですが、未公開かつ pilot 未完了です。本番 draft-pr 書き込みには real-Podman、敵対的受入れ検査、openstor go/no-go チェックリストが必要です。"
quickstart_eyebrow = "配布イメージ · DOCKER COMPOSE"
quickstart_status = "pilot 未完了"
quickstart_title = "docker compose で Steward を実行"
quickstart_note = "1 つのイメージが daemon とそのサンドボックス worker の両方を実行します。steward.yaml（config/steward.example.yaml から始めます）と、設定内で env:NAME として参照されるシークレットを格納した .env を用意し、doctor で検証します。"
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
quickstart_endpoint_note = "実装済み MVP · 未リリース · パイロット前。daemon コンテナはネストされた rootless Podman のために特権で動作します。worker はネットワーク分離を保ちます。Helm chart はチュートリアルを参照。"
quickstart_link_text = "Steward インストールガイド"
quickstart_link_url = "/topics/ja-steward/"
providers = ["GitHub", "Gitea", "GitLab"]
workflow_summary = ["サンドボックス化 Pi worker", "信頼された Publisher", "Draft PR/MR", "人間によるレビュー"]
overview_link_text = "Steward の概要を読む"
overview_link_url = "/topics/ja-steward/"
design_link_text = "設計仕様"
design_link_url = "https://github.com/omagents/steward/blob/main/docs/specs/2026-12-27-steward-design.md"
plan_link_text = "実装計画"
plan_link_url = "https://github.com/omagents/steward/blob/main/docs/plans/2026-12-27-steward-implementation.md"
runbooks_link_text = "Runbooks"
runbooks_link_url = "https://github.com/omagents/steward/tree/main/docs/runbooks"
repository_link_text = "Steward の GitHub"
repository_link_url = "https://github.com/omagents/steward"

[extra.release]
title = "プロジェクトの最新情報"
heading = "2つの主力プロジェクト、1つのエンジニアリングの方向性。"
description = "OmAgents は利用可能です。Steward は実装済みの未公開 MVP であり、pilot は未完了です。"
link_text = "リリースを見る"
link_url = "https://github.com/omagents/omagents/releases"

[[extra.release_cards]]
id = "omagents"
eyebrow = "OMAGENTS · 利用可能"
title = "OmAgents 0.31.0"
description = "0.31.0 RC は Deep Research の plan brief、1ステップの evidence 完了 helper、Pi のライブツールストリップを追加し、31 skills、MCP、ホストネイティブ jobs、共有 LSP を提供します。"
link_text = "OmAgents リリース"
link_url = "https://github.com/omagents/omagents/releases"

[[extra.release_cards]]
id = "steward"
eyebrow = "STEWARD · 実装済み MVP"
title = "実装済み・未公開の MVP ランタイム"
description = "CLI、provider アダプター、サンドボックス化された Pi worker、信頼された Publisher、ストレージ、保守フローは実装済みですが、pilot 未完了で本番運用は未承認です。"
link_text = "実装状況を読む"
link_url = "https://github.com/omagents/steward#status"

[[extra.release_cards]]
eyebrow = "共通の方向性"
title = "ネイティブツール、検査可能な状態、人間の権限。"
description = "決定論的な guardrail と実際のワークフローを基盤とする独立した2つのコードベース。第二の agent loop ではありません。"
link_text = "2つのプロジェクトを見る"
link_url = "https://github.com/omagents"

[extra.capabilities_intro]
eyebrow = "OMAGENTS · 利用可能"
title = "実際の agent 作業のためのインフラ"
description = "OmAgents は方法論レイヤーに踏み込まず、すべてのホストに同じ決定論的な基盤を提供します。"

[[extra.capabilities]]
eyebrow = "Skills"
title = "31個の言語中立 skills"
description = "31 skills のカタログは4つのホストで共通です。OpenCode、DSH、Pi はコンパクトなガイド付きルーティングとオンデマンド本文を提供し、Codex はインストール時に設定を生成します。"
highlights = ["OmAgents 16 + Superpowers 15", "言語中立ルーティング"]
icon = "skills"
link_text = "Skills ガイドを読む"
link_url = "/topics/ja-skills/"

[[extra.capabilities]]
eyebrow = "ホスト"
title = "OpenCode、Codex、DSH、Pi"
description = "各パッケージは対象ホストに合わせて適応します：OpenCode の dual V1/V2 エントリ、Codex インストーラー、型付き DSH Host と Web Client、実際の Pi 拡張。"
highlights = ["ネイティブ界面を維持", "整列した Core"]
icon = "hosts"
link_text = "ホストを比較"
link_url = "/topics/ja-hosts/"

[[extra.capabilities]]
eyebrow = "並列実行"
title = "検査できるバックグラウンドジョブ"
description = "OpenCode、DSH、Pi はスコープ付き Board、キャンセル受付、型付き結果、有界 artifact 読み取り、プロセス内または Session ログによる復旧を提供し、Codex はネイティブ subagents を維持します。"
highlights = ["/ps、parallel_status、cancel_task", "型付き結果 + 64 KiB 読み取り"]
icon = "jobs"
link_text = "Job Board ガイド"
link_url = "/topics/ja-parallel-jobs/"

[[extra.capabilities]]
eyebrow = "リサーチ"
title = "Deep Research とコードインテリジェンス"
description = "厳格な予算と Jinja2 レポートを備えた適応型研究モード、診断・ナビゲーション・プレビュー優先編集を提供する共有 LSP ツール。"
highlights = ["証拠に基づく研究", "プレビュー優先の LSP 編集"]
icon = "research"
link_text = "Deep Research ガイド"
link_url = "/topics/ja-deep-research/"

[extra.maintenance]
eyebrow = "STEWARD · 実装済み MVP"
title = "ブレーキを内蔵した保守ループ。"
description = "実装されたランタイムは worker を信頼せず、CI を git プラットフォームに残し、公開を fail-closed に保ちます。自動化は変更を準備し ready for review にできますが、approve や merge はできません。本番 rollout には敵対的受入れ検査と openstor pilot が必要です。"
workflow_label = "実装済みワークフロー"

[[extra.steward_steps]]
title = "認可"
description = "検証済みのリポジトリ writer または maintainer が設定された label を適用します。ランタイムは作業前に権限とコンテンツの来歴を再検査します。"

[[extra.steward_steps]]
title = "サンドボックスで作業"
description = "Pi RPC worker が SCM token、daemon の機密情報、実際のモデル認証情報を持たずに、範囲を限定した patch を準備します。"

[[extra.steward_steps]]
title = "検証して Draft を公開"
description = "daemon 側の Publisher が新たな検証を行い、Draft 変更リクエストを作成または更新します。"

[[extra.steward_steps]]
title = "プラットフォーム CI を観測"
description = "ネイティブなプラットフォーム CI は外部で実行されます。ランタイムは結果と利用可能なログを読み取り、同一ブランチでの範囲を限定した修正だけを許可します。"

[[extra.steward_steps]]
title = "人間によるレビューとマージ"
description = "最新のチェックが成功し、ready validator が受け付けると、レビュー準備完了へ移行できます。承認とマージは人間が行います。"

[[extra.steward_safeguards]]
title = "信頼しない worker、信頼された Publisher"
description = "worker は信頼されない patch を準備し、daemon 側の Publisher だけが新たな検証後に push または書き込み API を実行できます。"

[[extra.steward_safeguards]]
title = "プラットフォーム CI は外部のまま"
description = "GitHub Actions、GitLab CI、Gitea Actions がリポジトリ CI を実行します。Steward は CI を統合も実行もしません。"

[[extra.steward_safeguards]]
title = "Fail-closed の公開"
description = "不確実性、古い head、無効な diff、ログ不足、スキャナー不可用時には、推測せず自動化を停止します。"

[[extra.steward_safeguards]]
title = "Draft のみ、人間がマージ"
description = "Steward は承認もマージもしません。チェックと ready validator に合格するまで、変更リクエストは Draft のままです。"

[extra.shared_intro]
eyebrow = "共通のエンジニアリング原則"
title = "境界は異なる。規律は同じ。"
description = "独立した2つのコードベースが、ネイティブなワークフロー、検査可能な状態、決定論的な guardrail を共有します。"

[[extra.shared_principles]]
title = "重要な場所ではネイティブに"
description = "OmAgents はホストのツールとインターフェースを維持し、Steward は Pi と git プラットフォームのネイティブな変更リクエスト・CI サーフェスを使用します。"

[[extra.shared_principles]]
title = "検査できる状態"
description = "OmAgents はスコープ付きのジョブ状態を公開し、永続化の意味はホストごとに異なります。Steward は work-key 付き ticket、冪等性、復旧を使用します。"

[[extra.shared_principles]]
title = "決定論的な guardrail"
description = "コードが予算、検証、状態遷移を管理します。不確実または認可されていない Steward の公開は、推測せず停止します。"

[extra.ecosystem]
eyebrow = "エコシステム"
title = "使っているホストと git プラットフォームを。"
description = "OmAgents は4つの agent ホストで利用できます。Steward の実装済み MVP は、リポジトリごとの明示的な許可リストと外部プラットフォーム CI を前提に、3つの provider API を対象とします。"
hosts_title = "利用可能なホスト統合"
providers_title = "実装済み provider アダプター · pilot 未完了"

[[extra.hosts_runtime_cards]]
title = "OpenCode"
description = "dual V1/V2 plugin エントリ、ネイティブのバックグラウンド task と subagent インターセプト、/ps、Board ツール、セルフリポジトリ重複ガード。OpenCode 1.x のサポートは 2027-05-01 まで凍結されています。"

[[extra.hosts_runtime_cards]]
title = "Codex"
description = "独立インストーラーが skills、MCP 設定、hooks、オプションの LSP サーバーコピーを生成します。Codex ネイティブの subagents は変更されません。"

[[extra.hosts_runtime_cards]]
title = "DeepSeek Harness"
description = "型付き Host とネイティブ React Web Client：プロセス内 Board、認可された Remote watch ストリーム、オンデマンド MCP ロード、遅延ネイティブ skill provider、/ps。"

[[extra.hosts_runtime_cards]]
title = "Pi"
description = "実際の pi 子セッション、parent Session ごとに永続化される Board、subagent_log、wait_for_jobs join、wake-on-idle、静かな起動、オプトインのファイル履歴。"

[[extra.provider_cards]]
title = "GitHub"
description = "Draft PR、ネイティブ Actions チェックとログ、信頼されたレビュー、fail-closed の公開は実装済みですが、ターゲット環境の検証が必要です。"

[[extra.provider_cards]]
title = "Gitea"
description = "WIP/Draft PR、ネイティブ status チェック、明示的な WIP prefix、provider に応じた検証は実装済みです。MVP では失敗ログを取得できないため、盲目的な修正は行いません。"

[[extra.provider_cards]]
title = "GitLab"
description = "Draft MR、ネイティブ pipeline、quick action の無効化、fail-closed の公開は実装済みですが、ターゲット環境の検証が必要です。"

[extra.documentation]
eyebrow = "ドキュメント"
title = "次のレイヤーを選択"
description = "利用可能なホスト統合から始め、agent の能力を探索するか、Steward の実装済み MVP とデプロイ境界を評価できます。"

[[extra.documentation_cards]]
title = "OmAgents ドキュメント"
description = "インストール、ホスト、skills、MCP、バックグラウンドジョブ、Deep Research、LSP、Python ツール、セキュリティ、開発。"
button_text = "OmAgents ドキュメントを見る"
button_url = "/topics/ja/"

[[extra.documentation_cards]]
title = "Steward ドキュメント"
description = "概要、実装状況、安全モデル、設計と実装計画、デプロイと provider E2E の runbooks、ソースリポジトリ。"
button_text = "Steward を見る"
button_url = "/topics/ja-steward/"

[extra.cta]
title = "今の作業場所から始める。"
description = "ターミナルの agent を拡張し、リポジトリ向けに実装された保守 MVP を評価するか、GitHub で2つのプロジェクトをフォローできます。"
primary_text = "OmAgents をインストール"
primary_url = "/topics/ja-install/"
secondary_text = "Steward を見る"
secondary_url = "/topics/ja-steward/"
tertiary_text = "GitHub で2つのプロジェクトを見る"
tertiary_url = "https://github.com/omagents"
+++
