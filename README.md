# python_practice_ocr

OCR 練習用の Python プロジェクトです。

## セットアップ

```bash
python -m venv .venv
source .venv/bin/activate
pip install -e .
```

## 実行方法

```bash
python -m python_practice_ocr
```

## Linux での動作確認

AWS Lambda へデプロイする前に、Linux 環境で動作確認できます。

### GitHub Actions

このリポジトリには `ubuntu-latest` 上で Python 3.12 のテストを実行する CI ワークフローが含まれています。

### Docker での確認

```bash
docker build -t python_practice_ocr .
docker run --rm python_practice_ocr
```

Docker を使うと、macOS からでも Linux コンテナ上で `pytest` を実行できます。
