+++
title = "アップデートと設定"
description = "ホストのアップデート規則、プロンプトキャッシュ配置、オンデマンド読み込み、共有設定の動作を理解します。"
+++

## アップデート

OmAgentsのOpenCodeプラグインはOpenCodeのプラグイン更新ルールに従います。

- インストーラーはプラグインを裸のパッケージ名（`@omagents/omagents`）として記録します。裸の名前はOpenCodeがインストールしたバージョンのままとなり、自動更新されません。`npx @omagents/omagents`を再実行しても設定（`websearch`のデフォルトを含む）が更新されるだけで、インストール済みプラグイン本体は更新されません。
- いつでも手動で更新を確認・インストールできます：

  ```bash
  opencode plugin check                      # 利用可能な更新を報告
  opencode plugin update @omagents/omagents  # 最新の公開バージョンをインストール
  ```

- 自動更新（起動時と24時間ごとにチェック、その場でリロード、新しいバージョンのロードに失敗した場合は以前のバージョンを実行し続ける）を有効にするには、`opencode.json`でバージョンを追跡します：

  ```json
  { "plugins": ["@omagents/omagents@latest"] }
  ```

  `@omagents/omagents@^0.17`のようなバージョン範囲は範囲内のみ移動します。エントリを編集した後はOpenCodeを再起動してください。

- Codex、DSH、Piはそれぞれのインストーラーをもう一度実行して更新します：`npx @omagents/omagents-codex`はコピーされたSearch Proxyとprovider/資格情報スナップショットを更新し、`dsh plugin --profile web add @omagents/omagents-dsh`はDSHバンドル行を更新し、`npx @omagents/omagents-pi`は`~/.pi/agent/settings.json`のPiパッケージエントリを更新します。

## プロンプトキャッシュ互換性

キャッシュはホストのAIレイヤーとモデルルートが担当し、OmAgentsは自身のターンごとの内容の位置だけを制御します。この表はその配置を記録するもので、実測の削減量を示すものではありません。

| ホスト       | トークンキャッシュ最適化 | ターンごとのOmAgents内容                              | 配置                                                         |
| :----------- | :----------------------- | :---------------------------------------------------- | :----------------------------------------------------------- |
| **OpenCode** | ✅                       | Job Boardのtext part                                  | 最後のuserメッセージの先頭。以前の履歴はバイト単位で不変     |
| **DSH**      | ✅                       | runtime-contextスナップショット（固定ノート + Board） | 独立した末尾のuserメッセージ。内容が変わったときだけコミット |
| **Pi**       | ✅                       | Job Boardノート                                       | 最後のuserターン内、またはtool結果の後に追加                 |
| **Codex**    | —                        | なし                                                  | インストール時に生成される静的なskillsとMCP設定              |

✅ は、OmAgentsのターンごとの内容がキャッシュ済みの履歴プレフィックスを無効化しないことを示します。キャッシュヒット率、トークン削減、コスト削減を保証するものではありません。

## オンデマンド読み込み

OpenCode、DSH、Piは、コンパクトなガイド付きルーティングと現在のBoard/状態ガイダンスを保ちながら、大規模なカタログを常駐プロンプトに含めません。Codexにはインストール時に静的なskillsとMCP設定を生成するため、リクエストごとのOmAgentsルーティング契約やJob Boardはありません。

- **Skills：**すべてのホストが同じ31個のskillsを受け取ります。DSHはネイティブskill providerを、Piは`resources_discover`を通じてネイティブの遅延カタログを登録します。どちらもまず各skillの名前、説明、絶対パスを提示し、モデルが選択したときだけレンダリング済みの`SKILL.md`本文を読み込みます。`using-superpowers`のワークフロー全体は常駐しません。優先度の高いユーザーレベルのskillディレクトリ、または信頼済みプロジェクトのプロジェクトレベルディレクトリが同名のskillを既に提供している場合、PiはOmAgentsのコピーをmaterializeせず、そのskillを衝突警告なしで保持します。
- **MCPツール：**組み込みserverは各ホストのネイティブMCPサポートを通じて登録されます。DSHは大規模なカタログ（`agentmemory`、`github`）を`on-demand`として扱うため、`mcp__<server>__load_tools`が呼ばれるまでそのschemaはどのagentのツールリストにも含まれません。小規模でresearchに重要なserverはeagerのままです。Piは同じカタログを`mcp__<server>__<tool>`として公開し、server単位の`exposure`（大規模な2つのカタログは`deferred`、それ以外は`direct`）を宣言します。
- **Python：**自動で入るのは`jinja2`だけですが、provisionのタイミングはホストごとに異なります。OpenCode V2ではplugin setup時に永続baseのprovisionをノンブロッキングで開始し、V1では`session.created`でprovisionを実行し、DSHは選択されたskill本文がbase interpreterを参照するまで待ち、Piは`session_start`で最初のsessionをブロックせずに開始します。Codexは生成されたSessionStart provisioning hookを使用します。project overlayはprojectが必要としたときだけ作成されます。
- **ルーティング契約：**OpenCode、DSH、PiはproviderリクエストごとにコンパクトなSuperpowersとOmAgentsの契約を注入します。完全なskill本文を埋め込まず、必須のワークフローも課さずに、適切なツールとskillへのガイド付きルーティングを提供します。ネイティブツールの直接使用がデフォルトです。Piで上流のSuperpowersと共存する場合、OmAgentsは安定した上流マーカーを保持して上流を譲らせ、上流が先に実行された場合はレガシーな完全bootstrapを削除してからコンパクトな契約を挿入します。マーカーだけでOmAgentsをスキップするのではなく、重複するガイダンスを置き換えて統一します。
- **並行委譲：**Coreポリシーは、ファイルごとに機械的に分割するのではなく、有用で準備の整った独立した問題領域を見極め、冗長な偵察を避け、同形の小さな編集をまとめ、完全なowner briefとリスクに基づく検証を要求します。Piの子タスクは呼び出し側のモデルと思考レベルを継承し、follow-upは同じlaneの永続セッションで新しいattemptとして行い、アイドル時は再開、実行中はキューし、依存関係または統合のバリアでjoinします。
- **Pi Job Board：**`subagent`は実際の`pi`子プロセスを起動し、Job Board IDを即座に返します。終端結果は一度だけ`injected`として注入されます。Piにはacknowledgement境界がないため、OmAgentsが`acknowledged`を主張することはありません。
