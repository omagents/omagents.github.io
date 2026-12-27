+++
title = "Deep Research と Loop Engineering"
description = "runスコープのキュー、適応型researchモード、lease安全なdispatch、証拠監査、信頼済みresearchツール、Jinja2レポート。"
+++

## Loop EngineeringとDeep Research

小さく境界の明確なタスクは直接実行します。Deep Researchはrun別queueを使用し、コード保守の変更モードでは、検証済みplanが本当に大規模なcampaignに対して`plan.campaign.required`を設定した場合だけ永続batchを作成します。queue状態は`.omagents/loops/<skill>/tasks.json`に保存され、context clear後も再開できます。`init`は新しいqueueだけを作成し、既存queueの上書きを拒否します。`ensure --plan`は正確なplanバイトに再開を結び付け、既存の結果をリセットしません。`maxAttempts`を使い切ると、ユーザーによるレビューと上限引き上げまで新規選択を停止します。`maxTasks`は後から追加する行だけを制限し、どちらの制限でも完了済みの証拠は保持されます。`next`は行を読むだけでclaimしないため、信頼される変更batchはproject rootごとに直列実行します。

構造化された失敗は`transient`、`permanent`、`interrupted`、`cancelled`を区別します。新しい仮説または証拠のあるtransientだけが再queueされ、同じ失敗keyの繰り返しは進展のないretryを早期に止めます。レガシーな文字列失敗も合計3回の失敗でblockedになります。`complete --evidence`は正確なplan identity、一致するresult bytes、同じ操作で検証された証拠を要求します。`status --json`は`noPending`、`allRowsCompleted`、`allRowsVerified`を区別します。空のqueue、blocked行、または`next = null`は成功ではなく、成功した証拠campaignには`allRowsVerified: true`が必要です。共有コード保守ツールは型付きfindingsを検証し、正確なargvで宣言済みのチェックを実行してログとハッシュを保持し、失敗をfail-closedで扱います。lintだけの証拠は、挙動が保持されたことの証明にはなりません。

Deep Researchでは、`--workspace <dir>`を公開成果物だけに使用します。plan、raw findings、checkpoint、派生artifact、provenance、run別queueは`.omagents/deep-research/<run-id>/`に保存されます。これらの内部状態を含むworkspaceでは新規runが拒否されます。legacy workspaceは自動移行せず、そのまま読み取り・再開できます。Jinja2テンプレートは`packages/core/skills/deep-research/templates/`にあり、ルートレベルの`templates/`ディレクトリはありません。

### 適応型Researchモードと証拠

`--mode auto`は、明示的な`quick`/`brief`/`simple`/`fact[-\s]?check`リクエストに`quick`を、明示的な`deep dive`/`exhaustive`/`comprehensive`/`multi[-\s]round`/`full research`リクエストに`deep`を選択し、それ以外では`standard`を使用します。明示的に指定したモードが常に優先されます。すべてのモードに、検証される厳密な予算があります。

| 予算                             | `quick` | `standard` |  `deep` |
| :------------------------------- | ------: | ---------: | ------: |
| Items / 初期tasks                |   1 / 1 |      6 / 6 | 24 / 24 |
| taskごとのsources                |       2 |          4 |       8 |
| 同時children                     |       1 |          3 |       6 |
| taskごとのsearch / fetch呼び出し |   3 / 2 |      8 / 6 | 16 / 12 |
| 証拠assignmentごとの秒数         |     300 |      1,800 |   7,200 |
| デフォルトのgap rounds           |       0 |          1 |       3 |

Landscape discoveryと現在年の検索ガイダンスは、クエリがdiscoveryまたは最新性を必要とする場合だけ実行されます。quickが自動的にdiscoveryを開始することはありません。`--discover`はdiscoveryを強制し、`--skip-pre-research`は抑制します。安定した歴史的・設計上の質問に自動的な年フィルターは追加されません。

Dispatch leaseはtask、attempt、dispatch、ネイティブjobの同一性を保持するため、再開時には既存のleaseを返し、重複した作業を再dispatchしません。再queueを明示的に許可されるのは、権威ある`failed`、`interrupted`、`cancelled`の結果を実際に観測した場合だけで、新しいdispatch IDとインクリメントされたattemptを使用します。`completed`と`no_evidence`は失敗した作業として再queueできません。

Taskを完了できるのは、ソースに裏付けられた使用可能な証拠がある場合、またはattempted queries、理由、予算内で検証されたsearch/fetch/elapsed `usage`を含む明示的な`no_evidence`結果がある場合だけです。決定論的auditが合成前に証拠を検査し、最終検証が合成後にcitations、必須sections、chart blocks、checkpoint/runの同一性を確認します。意味上の競合、ソースの独立性、追加のgapは、文字列比較ではなく親モデルが判断します。

### 信頼済みResearchのdispatch

Piは信頼済みresearch経路をネイティブツールとしても公開します。`research_create_run`は現在のproject root内で正確なrun同一性を登録し、`research_seal_run`は正規planバイトをsealし、`research_dispatch`はキー付きbackground childで1つの不変actionを開始し、`research_status`は作業を開始せずに登録とattempt状態を読み取ります。completion exportは信頼済み取り込みの前にfindingsと証拠を再検証し、決定論的なartifact同一性でtyped resultを記録します。同じdispatchの再実行は元のattemptを再利用し、権威ある終端結果だけが新しいgenerationを開きます。OpenCodeとDSHは`research_dispatch`を明示的な`unsupported`能力としてのみ公開します。モデルが呼び出すsubagentサーフェスではdurableな起動前バリアを証明できないためで、上記の通常のdeep-researchフローは変わりません。

信頼済み登録読み取りは、証拠とseal済みplanバイトをdescriptor相対の祖先読み取りで固定する必要があるためLinux限定です。JavaScriptリーダーはLinuxの`/proc/self/fd`を必要とし、Pythonの登録読み取りは祖先固定ができない場合（Windowsを含む）にフェイルクローズします。したがってmacOSとWindowsでは信頼済み登録パスが`unsupported`を返します。登録/statusは既存状態を報告できますが、固定読み取りを必要とするcompletion取り込みは利用できません。従来の非登録deep-researchは単一FDフォールバックを維持し、変更されません。
