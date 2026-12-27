+++
title = "Skills とルーティング"
description = "共有31 skillsカタログ、言語中立の説明、ホスト別レンダリング、コンパクトなガイド付きルーティング。"
+++

## 言語に中立なスキルルーティング

31個すべてのskillが各ホストで同じ言語に中立な能力境界を共有し、locale suffix付きのskill文書や言語別カタログ variantは存在しません。Coreはdiscoveryとrenderingの前に1つのeffective-description overlayを適用し、上流のSuperpowers本文とresourceを保持します。contributorは`node_modules/superpowers`を決して編集しません。各effective descriptionは宣言済みの`Use`/`Trigger`文法に一致し、最大320 JavaScript UTF-16 code unitsでなければなりません。

[ルーティングと証拠のガイド](https://github.com/omagents/omagents/blob/main/docs/skill-routing.md)では、構造的なOffice編集（`officecli`）と明示的なPythonワークフローまたは未対応の評価（`agents-python-tools`）、読み取り専用auditとrefactoring/deletion/cleanup、要件探索とplanning/execution、review依頼と受領済みfeedback、release gateとcompletion check、コードdebuggingとSuperpowers session diagnosisを区別します。

静的corpus検証は宣言を確認するもので、モデル動作の証拠ではありません。live observationにはfresh session、実際のskill-load event、active path/hashの証拠が必要です。元の事象は再現されなかったため、因果的なルーティング改善は主張しません。Piのshadow warningはCoreコピーがinactiveであることを示すだけで、優先されたuserコピーがmissingまたはstaleという意味ではなく、user skillの変更を許可するものでもありません。

## SkillsとMCP Servers

16個のOmAgents skillsは次のとおりです。

`deep-research`、`privilege-escalation`、`agents-python-tools`、`markitdown-converter`、`officecli`、`playwright-web-scraping`、`init-deep`、`remove-ai-slops`、`remove-deadcode`、`github-triage`、`tech-debt-audit`、`ast-grep`、`work-with-pr`、`pre-publish-review`、`hyperplan`、`refactor`。

診断には決定論的なスタンドアロンdoctor/health CLIを使用します。OpenCodeでは`omagents-doctor`、Codexでは`omagents-codex-doctor`、DSHでは`omagents-dsh-doctor`、Piでは`omagents-pi-doctor`です。デフォルトは読み取り専用かつオフラインで、`--json`は構造化されたhealth情報を出力し、DSHでは`--runtime-health <path>`でエクスポート済みネイティブhealthも読み込めます。各レポートの`health`マップは`ready`/`degraded`/`unknown`を使用し、診断は有界な`code`/`reason`/`remediation`だけを持ちます。未証明のcapabilityは`unknown`のままで、health/doctorテキストから物理パス・URI・認証情報の値は除去されます。Piは`parallel_status`で同じマップを公開し、DSHでも`parallel_status`と`/ps`で確認できます。モデル呼び出し可能な診断skillは不要です。ネイティブのbackground実行、`/ps`、`parallel_status`、`cancel_task`、共有の`lsp`ツール、MCP経由のcodegraphは、専用のルーティングskillがなくても直接利用できます。

Superpowersはさらに15個のプロセスskillsを提供します。Coreは`opencode-v1`、`opencode-v2`、`codex`、`dsh`、`pi`向けに共有skillsをレンダリングし、制御フローが異なる場合は完全なホスト別overrideを使用します。Superpowers skillsでは、`docs/superpowers`をルートとするドキュメントパスをすべて`docs`をルートとするパスにレンダリングし、後続のディレクトリ（例：`docs/specs/`や`docs/plans/`）を保持します。レンダリングされたすべてのSuperpowers skillにはドキュメントパスに関する注意書きも付きます。フラット化以前の移行対象外ディレクトリツリーは読み取り専用の履歴として扱われ、新しいドキュメントは必ずフラット化後の`docs/`パスに保存されます。既存のドキュメントが自動的に移行・移動・削除されることはありません。OpenCode V2、DSH、Piは、いずれも`background`引数を付けないネイティブ`subagent`セマンティクスを使用します。

<!-- prettier-ignore -->
| MCP                   | 種類                                          | 動作                                                                                                           |
| :-------------------- | :-------------------------------------------- | :------------------------------------------------------------------------------------------------------------- |
| `agentmemory`         | ローカル                                      | Session memoryとaudit                                                                                          |
| `codegraph`           | ローカル                                      | コードベースsymbol graphと探索                                                                                 |
| `context7`            | ローカル                                      | `@upstash/context7-mcp`によるドキュメント検索                                                                  |
| `websearch`           | `auto`ではローカル、明示的な`exa`ではリモート | 自動`Exa → Keenable → You.com` Proxy、または匿名/`EXA_API_KEY`認証の直接ホスト型Exa MCP                        |
| `keenable` | リモート                                      | `keenable` provider選択時はキー付きプライベートMCPまたはキー不要の公開エンドポイントを利用                     |
| `youdotcom`           | リモート                                      | `youcom` provider選択時はキー付き`https://api.you.com/mcp`またはキー不要の`https://api.you.com/mcp/free`を利用 |
| `github` / `grep_app` | リモート                                      | tokenがある場合はGitHub Copilot MCP、ない場合は`mcp.grep.app`で公開コード検索                                  |

ユーザー定義のMCP設定は組み込み登録より優先されます。
