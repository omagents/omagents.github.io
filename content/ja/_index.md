+++
title = "OmAgents"
description = "OmAgents は OpenCode、Codex、DeepSeek Harness、Pi を 31 skills、MCP 統合、永続バックグラウンドジョブ、Loop Engineering、適応型 Deep Research、共有 LSP で拡張します。"
template = "index.html"
[extra]
body_class = "homepage"
sectionid = "homepage"

[extra.hero]
eyebrow = "オープンソースのマルチホスト agent ツールキット"
subtitle = "OpenCode、Codex、DeepSeek Harness、Pi のための31 skills、MCP、永続バックグラウンドジョブ、Deep Research"
description = "OmAgents は MIT ライセンスのツールキットで、4つの agent ホストのネイティブなツール、subagents、インターフェースを置き換えずに機能を拡張します。共有 Core パッケージが skills、MCP 解決、Job Board 状態、研究、Python ツールを統一します。"
primary_button_text = "インストール"
primary_button_url = "/topics/ja-install/"
secondary_button_text = "ホストとサポートマトリクス"
secondary_button_url = "/topics/ja-hosts/"
tertiary_button_text = "ドキュメントを見る"
tertiary_button_url = "/topics/ja/"
badges = [
  "MIT",
  "31 skills",
  "4 ネイティブホスト",
  "永続 Job Board",
  "MCP + Search Proxy",
  "Deep Research",
  "共有 LSP",
]

[extra.quickstart]
eyebrow = "クイックスタート"
title = "ホストに合わせて OmAgents をインストール"
note = "使用するホストのパッケージを選択してください。すべてのインストーラーはホスト位置引数を受け取らず、@omagents/core は依存関係として自動的にインストールされます。"
command = '''# OpenCode
npx @omagents/omagents

# Codex
npx @omagents/omagents-codex

# DeepSeek Harness
dsh plugin --profile web add @omagents/omagents-dsh

# Pi
npx @omagents/omagents-pi'''
endpoint_note = "Node.js ^24.22.3 || >=26.13.1（DSH）· Python ベースの skills には PATH 上の Python 3.11+ が必要"
link_text = "インストールガイド"
link_url = "/topics/ja-install/"

[extra.release]
title = "最新リリース"
heading = "OmAgents の新機能"
description = "5つのパッケージは同じバージョンで整列し、一緒にリリースされます。ホスト分離、型付き Job Board 結果、共有 LSP、適応型 Deep Research は現在のガイドに記載されています。"
link_text = "リリースを見る"
link_url = "https://github.com/omagents/omagents/releases"

[[extra.release_cards]]
eyebrow = "Skills と MCP"
title = "31 skills と共有 MCP カタログ"
description = "16個の OmAgents skills と15個の固定版 Superpowers skills、ネイティブカタログでのオンデマンド読み込み、組み込み Search Proxy とローカル・リモート MCP サーバー。"
link_text = "Skills とルーティング"
link_url = "/topics/ja-skills/"

[[extra.release_cards]]
eyebrow = "バックグラウンド作業"
title = "ネイティブライフサイクル上の永続 Job Board"
description = "OpenCode、DSH、Pi はホストネイティブの subagents を維持しつつ、スコープ付き artifact、誠実なキャンセル、型付き結果、再起動時の照合を追加します。"
link_text = "バックグラウンドジョブと Job Board"
link_url = "/topics/ja-parallel-jobs/"

[[extra.release_cards]]
eyebrow = "リサーチとインテリジェンス"
title = "適応型 Deep Research と共有 LSP"
description = "有界な研究モード、lease 安全な dispatch、決定論的証拠監査、そしてプレビュー優先編集を備えた共有 LSP エンジン（安全な変更は Linux 限定）。"
link_text = "Deep Research"
link_url = "/topics/ja-deep-research/"

[extra.capabilities_intro]
eyebrow = "機能"
title = "実際の agent 作業のためのインフラ"
description = "OmAgents は方法論レイヤーに踏み込まず、すべてのホストに同じ決定論的な基盤を提供します。"

[[extra.capabilities]]
eyebrow = "Skills"
title = "31個の言語中立 skills"
description = "OmAgents と Superpowers skills は4つのホストすべて（OpenCode 1.x/2.x を含む）で1つのカタログを共有し、コンパクトなガイド付きルーティングとオンデマンド本文を備えます。"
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
description = "ホストネイティブの subagents がスコープ付き Job Board に接続し、キャンセル受付、型付き複数タスク結果、有界 artifact 読み取り、再起動復旧を提供します。"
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

[extra.why_intro]
eyebrow = "なぜ OmAgents か"
title = "第二の agent loop を追加しない能力拡張"
description = "デフォルトはネイティブ、重要な部分は決定論的、そして常駐プロンプトはコンパクトに。"

[[extra.why]]
title = "デフォルトはネイティブ"
description = "ホストのツール、subagents、インターフェースが主導権を保ちます。OmAgents は状態、skills、MCP、ガードレールを追加しますが、第二の agent loop、第二の router、必須の方法論は追加しません。"

[[extra.why]]
title = "重要な部分は決定論的"
description = "コードが状態、予算、リース、検証、型付き結果、fail-closed チェックを担当し、モデルが意味、叙事、レビュー品質を判断します。"

[[extra.why]]
title = "プロンプトを膨らませずに能力を拡張"
description = "コンパクトなガイド付きルーティングと Board/状態コンテキストだけを小さく保ちます。完全な skills と大規模な MCP schemas はオンデマンドで読み込み、毎ターンの内容はキャッシュ済み履歴プレフィックスを壊しません。"

[extra.hosts_runtime]
eyebrow = "ランタイム"
title = "1つの Core、4つの明確なホスト統合"
description = "ホストパッケージは整列した Core パッケージだけに依存し、他のホストには依存しません。すでに使っているホストを選び、ネイティブなワークフローを維持できます。"

[[extra.hosts_runtime_cards]]
title = "OpenCode"
description = "dual V1/V2 plugin エントリ、ネイティブのバックグラウンド task と subagent インターセプト、/ps、Board ツール、セルフリポジトリ重複ガード。OpenCode 1.x のサポートは 2027-05-01 まで凍結されています。"

[[extra.hosts_runtime_cards]]
title = "Codex"
description = "独立インストーラーが skills、MCP 設定、hooks、オプションの LSP サーバーコピーを生成します。Codex ネイティブの subagents は変更されません。"

[[extra.hosts_runtime_cards]]
title = "DeepSeek Harness"
description = "型付き Host とネイティブ React Web Client：プロセス内 Board、認可された Remote watch ストリーム、オンデマンド MCP 読み込み、遅延ネイティブ skill provider、/ps。"

[[extra.hosts_runtime_cards]]
title = "Pi"
description = "実際の pi 子セッション、parent Session ごとに永続化される Board、subagent_log、wait_for_jobs join、wake-on-idle、静かな起動、オプトインのファイル履歴。"

[extra.hosts_runtime_cta]
title = "ホスト用インストーラーから始める"
description = "正確なコマンド、バージョン要件、アップデート動作はインストールガイドを参照してください。"
primary_text = "インストールガイド"
primary_url = "/topics/ja-install/"
secondary_text = "ホストサポートマトリクス"
secondary_url = "/topics/ja-hosts/"

[extra.documentation]
eyebrow = "ドキュメント"
title = "すべてのホスト向け運用ガイド"
description = "インストール、ホスト差異、機能、研究、LSP、Python、セキュリティ、リリースチェックを扱います。"

[[extra.documentation_cards]]
title = "ドキュメント"
description = "インストール、ホスト、skills、MCP、並列ジョブ、Loop Engineering、Deep Research、LSP、Python、セキュリティ、開発の全トピックを閲覧。"
button_text = "トピック別ドキュメント"
button_url = "/topics/ja/"

[[extra.documentation_cards]]
title = "ホストとインストール"
description = "OpenCode、Codex、DeepSeek Harness、Pi に適したパッケージを選び、各統合が何をインストールするか確認します。"
button_text = "インストールガイド"
button_url = "/topics/ja-install/"

[[extra.documentation_cards]]
title = "Job Board と MCP"
description = "バックグラウンド作業の検査、安全なキャンセル、スコープ付き artifact の読み取り、組み込み MCP カタログと Search Proxy フォールバックを理解します。"
button_text = "バックグラウンドジョブ"
button_url = "/topics/ja-parallel-jobs/"

[[extra.documentation_cards]]
title = "セキュリティと開発"
description = "信頼境界、Linux 限定の安全な読み取りと変更、リリースで使うオフライン検証ゲートを確認します。"
button_text = "セキュリティガイド"
button_url = "/topics/ja-security/"

[extra.cta]
title = "ホストを拡張する準備はできましたか？"
description = "OpenCode、Codex、DeepSeek Harness、Pi のパッケージをインストールし、ガイドと GitHub のソースを参照してください。"
primary_text = "インストールガイド"
primary_url = "/topics/ja-install/"
secondary_text = "GitHub で見る"
secondary_url = "https://github.com/omagents/omagents"
+++
