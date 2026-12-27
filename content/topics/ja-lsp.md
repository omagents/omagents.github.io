+++
title = "コードインテリジェンスと LSP"
description = "診断、ナビゲーション、hover、シンボル、プレビュー優先編集、Linux限定の安全な変更を備えた共有LSPエンジン。"
+++

## コードインテリジェンスと LSP

共有 Core LSP エンジンがすべてのホストを支えます。OpenCode、DSH、Pi ではネイティブの `lsp` ツール、Codex では `mcp__lsp__lsp` として提供されます。`diagnostics`、`definition`、`type_definition`、`implementation`、`references`、`hover`、`symbols`、`status`、`capabilities`、`reload` に加え、プレビュー優先の編集アクション `format`、`rename`、`rename_file`、`code_actions`、および永続的な `recovery` 検査を提供します。リクエストは principal、root、grant を決して運びません。権限はホストセッションから得られます。

サーバーは `~/.omagents/lsp.json`（ユーザー）または `<project>/.omagents/lsp.json`（信頼済みプロジェクトのみ、承認済みコマンドが必要）から読み込みます。検証済みの TypeScript 6.0.x と 7.1.x のレイアウトは自動検出されます。言語サーバーは常にユーザーがインストールし、自動ダウンロードは決して行いません。サーバーが解決されないワークスペースではツールもプロセスも作成されません。読み取りはワークスペース内で認可され、確定時に再ハッシュされるため、古い回答は捏造されずに stale として報告されます。

すべての書き込みアクションは apply token 付きのプレビューを返します。適用には、その正確なプレビューに結び付いたホスト発行の grant と、ホストが証明した secure mutation 能力が追加で必要です。両方がない場合、apply、rollback、recovery はワークスペースに触れずに `unsupported` を返し、パスベースのフォールバックはありません。

登録、`status`、`capabilities` はサーバーが解決できる場所であれば利用可能です。ワークスペース文書の読み取りまたは再ハッシュが必要なアクション——ナビゲーション、hover、シンボル、診断検証、reload 同期、すべての編集プレビューと適用——は descriptor 相対の安全な読み取りを必要とし、JavaScript エンジンは Linux（`/proc/self/fd`）でのみこれを提供します。macOS と Windows では、パス名チェックへフォールバックせずに `unsupported` を返します。編集の適用にはさらに Linux 限定の secure mutation プリミティブと帯域外 grant が必要です。Codex は plugin cache にコピーされた stdio MCP サーバーを通じて同じエンジンに到達し、1 つの stdio 接続がセッションロールと正規のワークスペースルートを持つ 1 セッションだけにサービスすることをホストが明示的に証明した場合にのみツールを公開します。デフォルトのインストーラーはその証拠を提供しないため、Codex はホストが提供するまでフェイルクローズを維持します。
