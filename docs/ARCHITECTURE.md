# アーキテクチャ

## 正本と生成構成

翻訳対象テキストの正本言語は **英語 (`en`)** です。人間が編集する正本は次の2ファイルに限定します。

- `source/README.en.md`
- `notebooks/Haas_Japanese_Colab_en.ipynb`

`scripts/sync_from_english.py` は英語正本から言語非依存のテンプレート（`notebook_template/Haas_Japanese_Colab.template.ipynb`）と `locales/en.json` を同期し、コンテンツの SHA-256（`canonical_source_sha256`）を算出します。

- `en`: 英語正本 (`canonical`)
- `ja`: レビュー済み日本語訳 (`reviewed`)。`locales/ja.json` の README をルート `README.md` へコピーして既定表示とする（ルート `README.md` は表示専用であり翻訳ソースではない）
- その他181言語: 英語正本からの機械翻訳 (`machine-translated`)

公開対象は `localization/set1_languages.json` で定義する active ISO 639 Set 1 全183言語です。詳細ルールと保守手順は [`docs/LOCALIZATION.md`](LOCALIZATION.md)、対応一覧は [`docs/LANGUAGES.md`](LANGUAGES.md) を参照してください。

## 決定的ビルドと改行コード

通常ビルドはコミット済み `locales/*.json` とテンプレートのみを入力とし、外部ネットワークや認証情報を一切必要としません。

- `scripts/build_notebooks.py`: テンプレートと各 locale の 72 プレースホルダから 183 本の Notebook を生成し、全コードセルの `ast.parse()`・`cellView=form`・空出力を保証する。
- `scripts/build_readmes.py`: ルート `README.md`（`ja`）および `docs/README/README.<code>.md`（182言語）を生成し、各言語固有の Colab リンクを検証する。
- `scripts/build_languages.py`: `docs/LANGUAGES.md` を生成する。
- `.gitattributes` および全生成スクリプトの `newline="\n"` 指定により改行を LF に統一し、Windows / Linux のどちらで再生成してもバイト一致する決定的ビルドを維持する。

## ランタイム仕様（Haas-ja-v1.5）

- **モデル / ライブラリ**: `third-intelligence/Haas-ja-v1.5`（約 0.63B パラメータ、ダウンロード約 1.29 GB）、公式推論ライブラリ `haas-asr 1.5.0`（固定コミット `third-intelligence/Haas-ASR@e8764a8b01a3db66b1260eb43b424c3a3536828a`）、`nemo-toolkit[asr]>=2.7.3,<2.8`、`transformers==4.57.6`。
- **デコーダー**: TDT 専用（CTC 非対応）。
- **主要機能**:
  - `OUTPUT_STYLE`: `intended`（既定・フィラーや言い直しを除去） / `verbatim`（逐語）。
  - `USE_FAST_ENGINE`: 既定 `False`。`True` で `haas_asr.fast.accelerate(model)` を有効化（Colab T4 では初回コンパイル約 2 分のため任意オプション）。
  - `ENABLE_FOCUS_MODE` / `FOCUS_SPEAKER_PATH`: 単一対象話者の参照音声（0.5〜60 秒）から `haas_asr.embed_speaker()` で声紋を抽出し、複数話者重複時に対象話者へ絞る。空欄時はセル 2 でアップロード、指定時は MyDrive 相対パスまたは絶対パスを使用。
  - `CUSTOM_VOCABULARY`: `表記=読み1,読み2; 表記2=読み` 形式（全角記号も正規化、`=読み` 省略可）を `haas_asr.Vocabulary` へ渡す。
  - ストリーミング認識は静的バッチノートブックのスコープ外。
- **Colab ランタイム対策**:
  - セル 1 先頭で `USE_TF="0"`, `USE_FLAX="0"`, `TRANSFORMERS_NO_TF="1"` を設定し、Colab プリインストール TensorFlow と NeMo の Protobuf 衝突を回避する。
  - セル 3 の `pip install` 後に `sys.modules` 内の `packaging*` を破棄し `importlib.invalidate_caches()` を実行することで、手動セッション再起動なしで「Runtime → Run all」を完走させる。
- **精度・音声分割・時刻情報**:
  - GPU の compute capability に応じて dtype を選択する（SM 8 以上は `bfloat16`、T4 等は `float16`）。チャンク間での `torch.cuda.empty_cache()` は呼ばない。
  - 入力は `ffmpeg` で 16 kHz mono PCM WAV へ変換し、`haas_asr.split_at_quiet_points`（`CHUNK_SECONDS` 既定 `28.0`）で分割処理する。
  - `TIMESTAMP_MODE` は `subtitle`（既定） / `none`。SRT・CSV の時刻は音声分割区間の概算（`timing_source="approximate_chunk_bounds"`）であり、ネイティブ単語タイムスタンプとは称さない。
- **出力・安全性**:
  - TXT / Markdown / JSON / CSV / XLSX / SRT / `manifest.json` を生成し、ZIP へまとめる（`SAVE_OUTPUTS_TO_GOOGLE_DRIVE = False` 既定、`AUTO_DOWNLOAD_ZIP = True` 既定）。
  - 処理開始時に `OUTPUT_DIR` をクリーン初期化し、`unique_stem()` により同名ステム（別フォルダや拡張子違い）の上書き衝突を防止する。
