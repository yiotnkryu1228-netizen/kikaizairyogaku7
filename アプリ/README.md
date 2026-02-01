# 機械材料学（鉄鋼材料の製造）クイズアプリ

このフォルダには、PDFの内容（鉄鋼材料の製造：製鉄・製鋼、リムド鋼/キルド鋼など）から作成した
簡易クイズアプリ（Streamlit）が入っています。

## 使い方

1. Python を用意（3.9+ 推奨）
2. 依存関係をインストール

```bash
pip install streamlit
```

3. 実行

```bash
streamlit run quiz_app.py
```

## ファイル
- `questions.json` : 問題データ
- `quiz_app.py` : アプリ本体

## カスタマイズ
- `questions.json` に問題を追加すれば、そのままアプリに反映されます。
