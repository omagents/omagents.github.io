+++
title = "バックグラウンドジョブと Job Board"
description = "OpenCode、DSH、Pi がネイティブのバックグラウンドsubagents、スコープ付き結果、キャンセル、transcript、復旧をどのように扱うか。"
+++

## Boardの所有権とスコープ付き結果

Boardの所有権はprofile全体ではなく、プロセスまたはparent Sessionごとに分離されます。OpenCode V2とDSHはプロセス内のインメモリCore `JobBoard`を使い、古いストレージが壊れていてもネイティブ`subagent`/`subagent_fork`を妨げません。DSH RemoteとReactのwire動作は維持されます。Piはparent Sessionごとのイベントを`<config-dir>/omagents/sessions/<parentSessionId>/board.jsonl`に保存し、子sessionとtranscriptsも同じSessionディレクトリに置きます。同じSessionを開いた2番目のライブPiプロセスは読み取り専用です。死んだロックや読み取れないロックは自動的に引き継ぎ、書き込めないconfigディレクトリでは永続continuationのないインメモリBoardを使います。起動時の照合はSession内でFail-Openです。ライブPIDのないjobは`interrupted`になり、終端jobがrunningに戻ることはなく、queued promptは再生されません。Board Service、profile tenure、`recovery_required`修復フロー、旧ファイルのオンライン移行はありません。Researchのrun-scoped sealed planと認可境界は維持されます。

結果は不透明なIDでartifactを参照でき、OpenCode、DSH、Piでは`read_artifact`を通じて読み取ります。オフセットはバイト単位で、1回の呼び出しは最大64 KiBを返し、すべての呼び出しでjobスコープを再検証し、存在しないIDと範囲外のIDは同じnot-foundを返します。型付き結果は内容ハッシュで識別されるため、サマリーが同じでも新しいペイロードは再配信され、旧式サマリーが型付き結果を上書きすることはありません。終端状態はプロセスツリー全体が回収された証拠ではありません。Piは直接のleaderの証拠だけを記録し、子孫の状態は`unknown`のままにします。

## OpenCode V2 Job Boardの配信

OpenCode V2では、ヒューリスティックなアイドル確認まで、`pending`および以前に`injected`だった結果をプライマリコンテキストで配信対象にし続けるため、未確認の結果は複数のプライマリコンテキストで繰り返されることがあります。真に遅れて到着したresult/errorの補完は、確認後でも通知を再開します。配信はベストエフォートであり、クラッシュなど配信結果が不確かな場合には重複が発生する可能性があります。確認はモデルが内容を理解したことや、exactly-once（厳密に1回）の配信を証明しません。`parallel_status`は保持されている全レコードの権威ある完全な読み取り手段であり、プロンプトのプレビューはその代替ではありません。

## DSH Job Boardの動作

DSHパッケージは、skillsだけのpluginではなく、完全なHostとWeb Clientをインストールします。Web Job Boardはrevision付きのRemote whole-set framesを消費し、再接続後は新しいbaselineから開始します。実行中jobのpollingは行いません。all/running/attention/finishedフィルター、結果・エラー詳細、通知状態、キャンセル確認、stale/permission/degraded表示、DSHテーマ統合を提供します。

キャンセル要求の受理は、終了の確認ではありません。ローカル中断は子agentの**現在のturn**だけを停止し、その**descendantsは個別にキャンセルしない限り実行を継続**します。**External one-shot**の実行は完全に停止し、**再開できません**。UIで詳細を表示しても、モデル通知がacknowledgeされることはありません。

再起動後、DSHは空のプロセス内Boardから開始し、新しいruntimeだけを追跡します。runtime内ではアクティブなjobをホストの権威ある状態と照合します。**権威的に観測可能なアクティブな実行がない場合にのみ**、結果が見つからない、または読み取れないjobは`interrupted`になり、成功が偽装されることはありません。観測済みの**active external**実行は、**cold session-not-found**（コールド開始時のSession欠落）でもアクティブなまま維持され、中断と誤分類されません。Remoteアクセスは、アクティブなDSH profileと認可されたparent-session scopeによって制限されます。UI、キャンセル、復旧、認可、セキュリティ、トラブルシューティングについては、[DSHパッケージガイド](https://github.com/omagents/omagents/blob/main/packages/dsh/README.md)と[Job Boardガイド](https://github.com/omagents/omagents/blob/main/packages/dsh/docs/job-board.md)を参照してください。

## Pi Job Boardの動作

Piパッケージは`subagent`、`subagent_fork`、`send_message`、`subagent_log`、`wait_for_jobs`、`parallel_status`、`cancel_task`、`/ps`、`/agents`、`/send`を登録します。各`subagent`は`OMAGENTS_PI_ROLE=subagent`で独立した`pi`子プロセスを開始して即座に返るため、1つのassistantメッセージから複数のlaneを開始できます。永続laneは独立したattemptで構成され、`send_message`はアイドルlaneを再開するか次のattemptをキューし、`subagent_fork`は親の完了したターンだけを継承します。ターン途中のsteeringはありません。レコードは`<config-dir>/omagents/sessions/<parentSessionId>/board.jsonl`に保存されます。configディレクトリは`PI_CODING_AGENT_DIR`または`~/.pi/agent`です。`subagent_log`は有界で認可されたtranscriptスライスを読み取り、失敗したjobのBoardノートと`wait_for_jobs`に短い失敗トレースを添え、TUIエディタ上部に非モーダルのライブ活動を表示します。`/ps <job-id>`はlane詳細を、`/ps history <job-id>`はtranscriptオーバーレイを開きます（pinモードはありません）。エディタ上のライブストリップは「今 何が動いているか」だけを示します。300 ms を超えて実行される親ツール呼び出しとバックグラウンドlaneが最大 4 行を共有し、実行中の行を先に、整列した glyph/名前/経過時間 列、スピナー、安定した省略記号切り詰めで表示します。実行中の`wait_for_jobs`は`N lanes · N running · N done`の 1 行に折りたたまれ、対象のlane行は非表示になります。ツール行は呼び出しが終わった瞬間に消えます。完了したlaneは空きがある間だけ最後のtoolと最終assistantメッセージを静的に表示し、Boardノート配信後またはメインセッションの新しいturnで消えますが、`/agents`と`/ps`には履歴が残ります。`wait_for_jobs`と`parallel_status`のツール行は、生の折り返しテキストではなく、整列したコンパクトな表、`└`ヒント、ハンギングインデントの展開で表示されます。transcriptは有界な派生artifactであり（生のstdout/stderr artifactが引き続き正規）、ライブ活動はプロセス内ローカルで、完了した信頼済みresearchジョブのtranscriptはメモリ内のみに保持されます。子sessionは`omagents/sessions/<parentSessionId>/subagents/`に平文の機密データとして保存され、自動GCはありません。再開時は元のsession cwdを継承し、researchやdegraded Boardは`pi --mode json -p --no-session`でcontinuation不可のままで、クリーンアップにはPiのセッションピッカーの**All**ビューを使います。

`wait_for_jobs`は現在のセッションのjobをデフォルト120000ミリ秒のタイムアウトで待機し、`settled`、`timeout`、`aborted`、`no-active`を返します。タイムアウトは子タスクの失敗ではありません。Boardの変化と15秒ごとのハートビートがpartial resultsでツール行を更新しますが、会話には入りません。結果本文は引き続きBoardノート経由で届きます。待機を中断しても子プロセスはキャンセルされません。明示的なjoinに使うか、TUIターンを終えてwake-on-idleに再開させることができます。ネイティブの`agent_start`/`agent_settled`追跡は、未処理の結果があるアイドルTUI親にのみ重複排除された軽量な`omagents-board-wakeup`を1回送信します（エイリアスと状態のみを含み、結果本文は決して含みません）。ビジーまたは待機中の親は通常のBoardノートを使用し、非TUIセッションと起動時照合は自動起動しません。`sleep`ポーリングは常に禁止です。

実際の子プロセス結果が完了を決定し、無出力だけでタスクが完了扱いになることはありません。明示的な`OMAGENTS_PI_TASK_TIMEOUT_MS`期限（デフォルト1時間、出力ごとに再計時、0以下で無効）の間出力がない子プロセスは`CHILD_TIMEOUT`で`failed`と記録され、`SIGTERM`を送信し5秒後に`SIGKILL`を送ります。キャンセルも`SIGTERM`を送信して5秒後に`SIGKILL`へエスカレートし、子プロセスが終了するまで`cancelling`のままです。受付だけでは`cancelled`になりません。各parent Sessionはlive-PID `session.lock`を所有し、同じSessionを開く2番目のライブPiプロセスは読み取り専用でlaneの変更や継続はできません。死んだロックや読み取れないロックは自動的に引き継がれ、configディレクトリが利用できない場合は永続continuationのない一時インメモリBoardを使用します。親の再起動は未完了のjobを`interrupted`に照合し、OmAgentsが古いプロセスに再接続したり成功を推測したりすることはありません。Piにはacknowledgement境界がないため、終端結果は1回だけ注入されて`injected`のまま留まります。`parallel_status`が権威ある完全な読み取り手段です。

## Pi のセッションとファイル履歴

Pi は `OMAGENTS_PI_FILE_HISTORY=1` で会話とファイルの統合遷移をオプトインできます。管理対象の `/tree`、`/fork`、`/clone`、`/resume` は会話位置と Git ワークツリー状態を同時に復元し、`/new` は新しいベースラインを記録します。ファイルのみの復元、`/rewind`、モデルツールはありません。スナップショットはワークツリーごとのプライベートな bare Git リポジトリ `<config-dir>/omagents/file-history/<workspace-id>/snapshot.git` に保存され、バインディングは隠し Pi custom entry と fork 系譜に保持されます。ユーザーリポジトリの HEAD、index、refs、stash、object database は変更されません。ストアには平文の機密性あるローカルデータが含まれ、バックアップではありません。遷移は TUI 確認が必要で、ヘッドレス復元、空でないファイル復元を伴う要約、クロスワークツリー resume、サブモジュール、未バインドの旧位置では fail closed になります。人間専用の `omagents-pi-history` CLI は dry-run 既定の到達可能性 GC（`--apply --yes` は全 Pi プロセス停止の確認が必要）、明示的な `forget`、recovery の inspect/accept/rollback を提供します。保持されたセッションや fork から参照されるスナップショットは、古いだけでは削除されません。
