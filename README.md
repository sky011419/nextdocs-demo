# nextdocs-demo: TaskTimer

小さな Python プロジェクト。**関数・クラス・モジュール**が複数あり、コード自動ドキュメント生成ツール（例: Nextdocs）の評価に使えます。

## 何が入っているか
- `tasktimer.timer.TaskTimer` — タスクの開始/停止/経過時間を管理
- `tasktimer.schedule` — 簡易 CRON 文字列のパースと次回実行時刻の計算
- `examples/demo.py` — 実行例（CLI）
- `tests/test_timer.py` — 最小限のテスト

## 使い方（ローカル）
```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python examples/demo.py
pytest -q
```

## Nextdocs で試す手順
1. GitHub で新規リポジトリを作成（Public 推奨）
2. このフォルダ内のファイル一式をアップロード（`Upload files`）
3. Nextdocs の新規 Project 作成で GitHub リポジトリの URL を入力
4. 生成されたドキュメント（モジュール一覧、関数シグネチャ、フローチャート等）を確認