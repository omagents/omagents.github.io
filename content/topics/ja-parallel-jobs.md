+++
title = "バックグラウンドジョブと Job Board"
description = "OpenCode、DSH、Pi がネイティブのバックグラウンドsubagents、スコープ付き結果、キャンセル、transcript、復旧をどのように扱うか。"
+++

## Boardの所有権とスコープ付き結果

Boardの所有権はprofile全体ではなく、プロセスまたはparent Sessionごとに分離されます。OpenCode V2とDSHはプロセス内のインメモリCore `JobBoard`を使い、古いストレージが壊れていてもネイティブ`subagent`/`subagent_fork`を妨げません。DSH RemoteとReactのwire動作は維持されます。Piはparent Sessionごとのイベントを`<config-dir>/omagents/sessions/<parentSessionId>/board.jsonl`に保存し、子sessionとtranscriptsも同じSessionディレクトリに置きます。同じSessionを開いた2番目のライブPiプロセスは読み取り専用です。死んだロックや読み取れないロックは自動的に引き継ぎ、書き込めないconfigディレクトリでは永続continuationのないインメモリBoardを使います。起動時の照合はSession内でFail-Openです。ライブPIDのないjobは`interrupted`になり、終端jobがrunningに戻ることはなく、queued promptは再生されません。Board Service、profile tenure、`recovery_required`修復フロー、旧ファイルのオンライン移行はありません。Researchのrun-scoped sealed planと認可境界は維持されます。

## OpenCode V2 Job Boardの配信

OpenCode V2では、ヒューリスティックなアイドル確認まで、`pending`および以前に`injected`だった結果をプライマリコンテキストで配信対象にし続けるため、未確認の結果は複数のプライマリコンテキストで繰り返されることがあります。真に遅れて到着したresult/errorの補完は、確認後でも通知を再開します。配信はベストエフォートであり、クラッシュなど配信結果が不確かな場合には重複が発生する可能性があります。確認はモデルが内容を理解したことや、exactly-once（厳密に1回）の配信を証明しません。`parallel_status`は保持されている全レコードの権威ある完全な読み取り手段であり、プロンプトのプレビューはその代替ではありません。

## DSH Job Boardの動作

DSHパッケージは、skillsだけのpluginではなく、完全なHostとWeb Clientをインストールします。Web Job Boardはrevision付きのRemote whole-set framesを消費し、再接続後は新しいbaselineから開始します。実行中jobのpollingは行いません。all/running/attention/finishedフィルター、結果・エラー詳細、通知状態、キャンセル確認、stale/permission/degraded表示、DSHテーマ統合を提供します。

キャンセル要求の受理は、終了の確認ではありません。ローカル中断は子agentの**現在のturn**だけを停止し、その**descendantsは個別にキャンセルしない限り実行を継続**します。**External one-shot**の実行は完全に停止し、**再開できません**。UIで詳細を表示しても、モデル通知がacknowledgeされることはありません。

再起動後、DSHは空のプロセス内Boardから開始し、新しいruntimeだけを追跡します。runtime内ではアクティブなjobをホストの権威ある状態と照合します。**権威的に観測可能なアクティブな実行がない場合にのみ**、結果が見つからない、または読み取れないjobは`interrupted`になり、成功が偽装されることはありません。観測済みの**active external**実行は、**cold session-not-found**（コールド開始時のSession欠落）でもアクティブなまま維持され、中断と誤分類されません。Remoteアクセスは、アクティブなDSH profileと認可されたparent-session scopeによって制限されます。UI、キャンセル、復旧、認可、セキュリティ、トラブルシューティングについては、[DSHパッケージガイド](https://github.com/omagents/omagents/blob/main/packages/dsh/README.md)と[Job Boardガイド](https://github.com/omagents/omagents/blob/main/packages/dsh/docs/job-board.md)を参照してください。

## Pi Job Boardの動作

Piパッケージは`subagent`、`subagent_fork`、`send_message`、`subagent_log`、`wait_for_jobs`、`parallel_status`、`cancel_task`、`/ps`、`/agents`、`/send`を登録します。各`subagent`は`OMAGENTS_PI_ROLE=subagent`で独立した`pi`子プロセスを開始して即座に返るため、1つのassistantメッセージから複数のlaneを開始できます。レコードは`<config-dir>/omagents/sessions/<parentSessionId>/board.jsonl`に保存されます。configディレクトリは`PI_CODING_AGENT_DIR`または`~/.pi/agent`です。永続laneは独立したattemptで構成され、`send_message`はアイドルlaneを再開するか次のattemptをキューし、`subagent_fork`は親の完了したターンだけを継承します。ターン途中のsteeringはありません。子sessionは`omagents/sessions/<parentSessionId>/subagents/`に平文の機密データとして保存され、自動GCはありません。研究・degraded Boardは`pi --mode json -p --no-session`でcontinuation不可です。

`subagent_log`は有界で認可された記録を読み、`/ps <job-id>`はlane詳細、`/ps history <job-id>`はtranscriptオーバーレイを開きます。pinモードはありません。アクティブlaneにはライブ活動を表示し、完了laneには最後のtoolと最終assistantメッセージを静的に表示してmarqueeを止めます。結果を親コンテキストへ注入した後、または主sessionの新しいturnで、終端行はエディタ上のwidgetから消えます。`/agents`と`/ps`には履歴が残ります。`wait_for_jobs`は既定120000ミリ秒で`settled`、`timeout`、`aborted`、`no-active`を返し、`sleep`ポーリングは禁止です。アイドルTUI親はwake-on-idleで完了を受け取れますが、Piにはacknowledgement境界がなく、結果は`injected`のままです。

実際の子プロセス結果が完了を決定します。`OMAGENTS_PI_TASK_TIMEOUT_MS`は既定1時間で出力ごとに再計時し、タイムアウトは`CHILD_TIMEOUT`を記録して`SIGTERM`、5秒後に`SIGKILL`を送ります。キャンセルも`SIGTERM`から始め、子プロセスが終了するまで`cancelling`です。各parent Sessionはlive-PID `session.lock`を使い、2番目のライブプロセスは読み取り専用、死んだロックは自動引き継ぎです。再起動時に未完了でライブPIDのないjobは`interrupted`になり、queued promptは再生されません。`parallel_status`が権威ある完全な読み取り手段です。

## Pi のセッションとファイル履歴

Pi は `OMAGENTS_PI_FILE_HISTORY=1` で会話とファイルの統合遷移をオプトインできます。管理対象の `/tree`、`/fork`、`/clone`、`/resume` は会話位置と Git ワークツリー状態を同時に復元し、`/new` は新しいベースラインを記録します。ファイルのみの復元、`/rewind`、モデルツールはありません。スナップショットはワークツリーごとのプライベートな bare Git リポジトリ `<config-dir>/omagents/file-history/<workspace-id>/snapshot.git` に保存され、バインディングは隠し Pi custom entry と fork 系譜に保持されます。ユーザーリポジトリの HEAD、index、refs、stash、object database は変更されません。ストアには平文の機密性あるローカルデータが含まれ、バックアップではありません。遷移は TUI 確認が必要で、ヘッドレス復元、空でないファイル復元を伴う要約、クロスワークツリー resume、サブモジュール、未バインドの旧位置では fail closed になります。人間専用の `omagents-pi-history` CLI は dry-run 既定の到達可能性 GC（`--apply --yes` は全 Pi プロセス停止の確認が必要）、明示的な `forget`、recovery の inspect/accept/rollback を提供します。保持されたセッションや fork から参照されるスナップショットは、古いだけでは削除されません。
