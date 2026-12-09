# 第3回 個人課題2 — 気象庁の天気予報アプリ

Python と Flet で作成した天気予報アプリです。気象庁の JSON データから予報地域を取得し、選択した地域の天気、風、発表時刻（日本時間）を表示します。

## 起動方法

Python 3.13 と uv を使用します。`lesson3` ブランチをチェックアウトし、リポジトリのルートで実行してください。

```bash
uv sync --locked
uv run --locked flet run lesson3/main.py
```

ブラウザーで開く場合は `uv run --locked flet run --web lesson3/main.py` を実行します。データの取得にはインターネット接続が必要です。

## 使い方

1. 起動すると東京都の予報が表示されます。
2. 「予報地域」から地域を選ぶと、その地域の予報に切り替わります。
3. 地域名を開くと日付ごとの天気と風を確認できます。「再取得」で予報を更新できます。

## データ出典

- [気象庁の地域一覧（JSON）](https://www.jma.go.jp/bosai/common/const/area.json)
- [地域別の予報（JSON、東京都の例）](https://www.jma.go.jp/bosai/forecast/data/forecast/130000.json)

## 提出先に記載する URL

[課題用ブランチ `lesson3`](https://github.com/PoHKirito/dsprog2_2026/tree/lesson3)
