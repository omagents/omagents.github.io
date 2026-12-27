+++
title = "MCP サーバーと検索"
description = "組み込みMCPサーバー、自動Search Proxyフォールバック、provider APIキー、プライバシー境界、ホスト別ツール名。"
+++

## 組み込み MCP サーバー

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

## 検索ProviderとオプションのAPI Keys

```bash
export OMAGENTS_SEARCH_PROVIDER="auto"  # デフォルト。単一providerへの直接接続には "exa"、"keenable"、または "youcom"
export EXA_API_KEY="your-exa-key"
export KEENABLE_API_KEY="your-keenable-key"  # オプション
export YDC_API_KEY="your-youcom-key"  # オプション
export CONTEXT7_API_KEY="your-context7-key"
export GITHUB_TOKEN="your-github-token"
```

- **`OMAGENTS_SEARCH_PROVIDER`**：`auto`、`exa`、`keenable`、`youcom`をサポートし、`auto`は未設定または空の場合のデフォルトです。認証情報がproviderを切り替えることはなく、未対応の値は明示的なエラーになります。
- **`EXA_API_KEY`**：ホスト型Exaを`x-api-key`で認証します。未設定でも同じエンドポイントを匿名で利用できます。これは自動Proxyと明示的な直接Exa登録の両方に適用されます。
- **`KEENABLE_API_KEY`**：自動フォールバックと明示的な`keenable`の両方でオプションです。キーがある場合は`X-API-Key`で`https://api.keenable.ai/mcp`を使用し、ない場合はキー不要の`https://api.keenable.ai/mcp-public`を使用します。公開層はIPごとに1時間あたり1,000リクエスト、1秒あたり10リクエストに制限され、検索クエリまたは取得URLとprompt、IP、User-Agent、`X-Keenable-Title`が記録されます。Codexでは、設定したキーはExaと同様に`.mcp.json`に書き込まれます。
- **`YDC_API_KEY`**：自動フォールバックと明示的な`youcom`の両方でオプションで、直接登録名は`youdotcom`です。キーがある場合は`Authorization: Bearer <YDC_API_KEY>`で`https://api.you.com/mcp`を使用し、ない場合はAuthorizationヘッダーやOAuthフローなしでキー不要の`https://api.you.com/mcp/free`を使用します。公式の[You.com MCPドキュメント](https://you.com/docs/agents/mcp-server#choose-your-setup)では、キー不要エンドポイントの上限は1日100クエリとされています。キー不要とはアカウント認証情報が不要という意味であり、ネットワークトラフィックの匿名性やproviderによるログ記録の不存在を意味しません。
- **`CONTEXT7_API_KEY`**：ローカル`@upstash/context7-mcp` serverのレート制限を緩和するオプションの認証情報です。
- **`GITHUB_TOKEN`**：GitHub Copilot MCPを有効にします。未設定の場合、OmAgentsは`mcp.grep.app`で公開コードを検索します。

`auto`では、1つのローカル`websearch` Search MCP Proxyが初期には**Exa → Keenable → You.com**の順で動作します。最初にExaを呼び出し、フォールバック対象のExa失敗後にのみKeenableを最大1回試行し、その後フォールバック対象のKeenable失敗時にのみYou.comを最大1回試行します。フォールバック対象のExa失敗が発生すると、同じProxyプロセスでは、その後のすべての呼び出し（そのプロセスを共有する他のsessionからの呼び出しを含む）で**Keenable → You.com → Exa**の順を使用します。Proxyを再作成すると（通常はホストserviceの再起動）、初期順序に戻ります。この状態はメモリ内だけに保持され、クールダウンはありません。成功した空の結果、認証または権限の失敗、無効なパラメータ、明示的な再試行不可の失敗、呼び出し元のキャンセルでは、フォールバックも順序変更も行いません。各providerの試行は呼び出しごとに最大1回で、バックエンド試行ごとに30秒の上限には遅延初期化とツール呼び出しが含まれます。3回すべてを試行する呼び出しでは約90秒のバックエンド上限となり、わずかなローカル処理時間は含みません。

Proxyは汎用の`search`と`fetch`を公開し、`fetch`は厳密に1つの`http`または`https` URLを受け付けます。OpenCode 1.xでは`websearch_search`と`websearch_fetch`、OpenCode 2.xではMCPツールがCode Mode経由で`tools.<server>.<tool>`の形で公開されるため`tools.websearch.search`と`tools.websearch.fetch`となり、Codex、DSH、Piでは`mcp__websearch__search`と`mcp__websearch__fetch`という名前になります。明示的な`exa`、`keenable`、`youcom`は、直接登録とproviderネイティブのツール名を保持します。You.comの直接登録では`youdotcom`と`you-search`/`you-extract`を使用します（OpenCode 2.xのCode Modeでは`tools.youdotcom.you-search`と`tools.youdotcom.you-extract`になります）。

You.comの試行では、汎用searchが`you-search`にマッピングされ、`query`を変更せずに転送し、`maxResults`を`count`にマッピングします（デフォルト10、範囲1～50）。汎用fetchは、キー付きとキー不要に共通するサブセットを使い、`you-extract`には`url`のみを渡します。You.comには`objective`と`maxCharacters`に直接相当するものがないため、Proxyはその試行でのみこれらを省略し、ローカルでクエリを書き換えたり応答を切り詰めたりしません。ExaとKeenableの成功メタデータは変更されません。2回のフォールバック対象の失敗後にYou.comが成功した場合、`provider: "youcom"`を報告し、最初の失敗を示す`fallback`を保持したまま、順序付き`fallbacks`メタデータと、以前のフォールバック対象の失敗ごとの可読な`Fallback`行を追加します。

**OpenCode内蔵websearch：**OpenCode 2.xには、Proxyのルーティング済みツール（OpenCode 1.xでは`websearch_search`や`websearch_fetch`、OpenCode 2.xでは`tools.websearch.search`や`tools.websearch.fetch`）と名前が近い独自の`websearch`ツールも同梱されており、エージェントが誤って選択する可能性があり、内蔵ツールにはOmAgentsのフォールバック保証がありません。そこでインストーラーは、解決された`opencode.json`に`websearch`キーが存在しない場合、`"websearch": false`を書き込んで内蔵ツールを取り除き、Proxyのルーティング済みツールを唯一のwebsearchにします。明示的に設定された`websearch`値は決して上書きされません。`--keep-websearch`を渡すとこのデフォルトをスキップでき、キーを削除（または自分で戻す）して再起動すると内蔵ツールが復元されます。OpenCode 1.xには内蔵websearchツールがないため、この設定は1.xでは何もしません。OpenCodeの`webfetch`には影響しません。

**プライバシーとオプトアウト：**自動フォールバックでは、同じ検索クエリまたはオプションの`objective`がExa、Keenable、You.comに開示される可能性があります。特にフォールバック対象のExa失敗では、同じ検索クエリをKeenableに送信する場合があり、Keenableキーが未設定の場合は公開層のログ記録も適用されます。その後のフォールバック対象のKeenable失敗では、クエリがYou.comに送信される場合があります。You.comは`objective`をネイティブ引数として受け取りませんが、前のproviderが受け取っている場合があります。直接のExa動作を維持して自動フォールバックを防ぐには、明示的に`exa`を選択してください。明示的な`keenable`と`youcom`も単一providerへのオプトアウトです。このフォールバック保証は内蔵Proxy経由の呼び出しだけに適用されます。ホストネイティブのWebツールは対象外です（プラグインが実行時に無効化することはできず、OpenCodeについてはインストーラーが上記のとおり内蔵`websearch`ツールをツールセットから取り除きます）。ユーザー定義の`websearch`または`youdotcom` MCPはユーザー所有のまま優先され、ラップされません。

**Codexの設定タイミング：** Codexはインストーラーの実行時にproviderと認証情報の設定を取り込みます。インストール前に環境変数を設定してください。providerまたはキー（`YDC_API_KEY`を含む）を変更した後は、`OMAGENTS_SEARCH_PROVIDER="keenable" npx @omagents/omagents-codex`のようにインストーラーを再実行し、同じ環境でCodexを再起動してください。再インストールではコピーされたProxyが更新され、古いproviderエントリと認証情報が置き換えられます。

Codexでは、Bearer環境変数の間接参照はMCP serverの所有者ごとに決まり、`github`は`bearer_token_env_var = "GITHUB_TOKEN"`、直接の`youdotcom`は`bearer_token_env_var = "YDC_API_KEY"`を使用するため、Bearerシークレットはシリアライズされません。自動ローカルProxyでは、設定された`YDC_API_KEY`は`.mcp.json`内のstdio `env`値のままです。Codex pluginの`.mcp.json`契約には、Exaの`x-api-key`、Keenableの`X-API-Key`、Context7のstdio `env`に相当する間接参照がないため、設定されたExa、Keenable、Context7の値はこのファイルに書き込まれます。POSIXモードを尊重するプラットフォームでは、インストーラーは非公開ディレクトリを`0700`で作成し、`.mcp.json`を`0600`で書き込み・再書き込みします。
