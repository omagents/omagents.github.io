+++
title = "Loop Engineering"
description = "共有Loop Engineeringインフラ：大規模キャンペーン向けの永続キュー、予算、リトライ、構造化された失敗、証拠に結び付いた完了、フェイルクローズ検証。"
+++

Loop Engineering は 31 個のカタログ skills のひとつではなく共有インフラストラクチャです。`packages/core/skills/_shared/scripts/loop_engine.py` の共有エンジンが [Deep Research](/topics/ja-deep-research/) とオプションの大規模キャンペーン計画に永続キュー、リトライ、予算、検証を提供します。小さく有界なタスクは直接実行します。

## キューとキャンペーン

小さく境界の明確なタスクは直接実行します。Deep Researchはrun別queueを使用し、コード保守の変更モードでは、検証済みplanが本当に大規模なcampaignに対して`plan.campaign.required`を設定した場合だけ永続batchを作成します。queue状態は`.omagents/loops/<skill>/tasks.json`に保存され、context clear後も再開できます。`init`は新しいqueueだけを作成し、既存queueの上書きを拒否します。`ensure --plan`は正確なplanバイトに再開を結び付け、既存の結果をリセットしません。`maxAttempts`を使い切ると、ユーザーによるレビューと上限引き上げまで新規選択を停止します。`maxTasks`は後から追加する行だけを制限し、どちらの制限でも完了済みの証拠は保持されます。`next`は行を読むだけでclaimしないため、信頼される変更batchはproject rootごとに直列実行します。

構造化された失敗は`transient`、`permanent`、`interrupted`、`cancelled`を区別します。新しい仮説または証拠のあるtransientだけが再queueされ、同じ失敗keyの繰り返しは進展のないretryを早期に止めます。レガシーな文字列失敗も合計3回の失敗でblockedになります。`complete --evidence`は正確なplan identity、一致するresult bytes、同じ操作で検証された証拠を要求します。`status --json`は`noPending`、`allRowsCompleted`、`allRowsVerified`を区別します。空のqueue、blocked行、または`next = null`は成功ではなく、成功した証拠campaignには`allRowsVerified: true`が必要です。共有コード保守ツールは型付きfindingsを検証し、正確なargvで宣言済みのチェックを実行してログとハッシュを保持し、失敗をfail-closedで扱います。lintだけの証拠は、挙動が保持されたことの証明にはなりません。

共有エンジンは Deep Research の run スコープキューと、`refactor`、`remove-ai-slops`、`remove-deadcode` のオプションの大規模キャンペーンキューを支えます。`tech-debt-audit` は読み取り専用のままで、`github-triage` は別途承認された変更マニフェストを永続化でき、`hyperplan`、`pre-publish-review`、`init-deep` はリトライキューを作成しません。
