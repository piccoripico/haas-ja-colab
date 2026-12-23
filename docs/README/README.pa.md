# Haas Japanese Colab

Third Intelligence ਦੇ **Haas-ja-v1.5** ਨਾਲ ਜਾਪਾਨੀ ਆਡੀਓ ਅਤੇ ਵੀਡੀਓ ਟ੍ਰਾਂਸਕ੍ਰਾਈਬ ਕਰਨ ਲਈ Google Colab ਨੋਟਬੁੱਕ।

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/piccoripico/haas-ja-colab/blob/main/notebooks/Haas_Japanese_Colab_pa.ipynb)

## ਵਿਸ਼ੇਸ਼ਤਾਵਾਂ

- **ਮੁਫ਼ਤ:** Google Colab ਦੇ ਮੁਫ਼ਤ GPU ਰਨਟਾਈਮ 'ਤੇ ਚੱਲਦੀ ਹੈ।
- **ਜਾਪਾਨੀ ASR:** ਬਿਹਤਰ ਸ਼ੋਰ ਪ੍ਰਤੀਰੋਧ ਅਤੇ ਵਿਰਾਮ ਚਿੰਨ੍ਹਾਂ ਨਾਲ [`third-intelligence/Haas-ja-v1.5`](https://huggingface.co/third-intelligence/Haas-ja-v1.5) (~0.63B ਪੈਰਾਮੀਟਰ) ਵਰਤਦੀ ਹੈ।
- **ਆਉਟਪੁੱਟ ਸ਼ੈਲੀਆਂ:** `intended` (ਡਿਫ਼ੌਲਟ) ਅਤੇ `verbatim` ਵਿਚਕਾਰ ਬਦਲੋ।
- **ਫੋਕਸ ਮੋਡ:** ਆਵਾਜ਼ਾਂ ਰਲਣ 'ਤੇ ਇੱਕ ਬੁਲਾਰੇ 'ਤੇ ਧਿਆਨ ਕੇਂਦਰਿਤ ਕਰਨ ਲਈ 0.5–60 ਸਕਿੰਟ ਦੀ ਹਵਾਲਾ ਕਲਿੱਪ ਦਿਓ।
- **ਕਸਟਮ ਸ਼ਬਦਾਵਲੀ:** ਵਿਕਲਪਿਕ ਉਚਾਰਣ ਨਾਲ ਨਾਵਾਂ ਅਤੇ ਤਕਨੀਕੀ ਸ਼ਬਦਾਂ ਦੀ ਪਛਾਣ ਵਧਾਓ।
- **ਵਿਕਲਪਿਕ ਤੇਜ਼ ਇੰਜਣ:** `USE_FAST_ENGINE` ਡਿਫ਼ੌਲਟ ਤੌਰ 'ਤੇ `False` ਹੈ; ਲੰਬੀਆਂ ਜਾਂ ਬੈਚ ਫ਼ਾਈਲਾਂ ਲਈ ਚਾਲੂ ਕਰੋ (Colab T4 'ਤੇ ਪਹਿਲੀ ਕੰਪਾਈਲੇਸ਼ਨ ~2 ਮਿੰਟ)।
- **ਟਾਈਮਸਟੈਂਪ ਅਤੇ ਸਬਟਾਈਟਲ:** `subtitle` ਅੰਦਾਜ਼ਨ ਹਿੱਸੇ ਦੀਆਂ ਸੀਮਾਵਾਂ ਨਾਲ SRT ਬਣਾਉਂਦਾ ਹੈ; `none` ਸਮਾਂ ਬੰਦ ਕਰਦਾ ਹੈ।
- **ਲੰਬੀਆਂ ਫ਼ਾਈਲਾਂ ਦੀ ਪ੍ਰੋਸੈਸਿੰਗ:** ਲੰਬੀਆਂ ਆਡੀਓ ਅਤੇ ਵੀਡੀਓ ਫ਼ਾਈਲਾਂ ਵੀ ਪ੍ਰੋਸੈਸ ਕੀਤੀਆਂ ਜਾ ਸਕਦੀਆਂ ਹਨ।
- **Google Drive ਸਹਾਇਤਾ:** ਸਿੱਧੀਆਂ ਅਪਲੋਡ ਕਰੋ ਜਾਂ Google Drive ਤੋਂ ਪੜ੍ਹੋ; ਆਉਟਪੁੱਟ ZIP Drive ਵਿੱਚ ਸੁਰੱਖਿਅਤ ਕੀਤਾ ਜਾ ਸਕਦਾ ਹੈ।
- **ਕਈ ਆਉਟਪੁੱਟ:** TXT, Markdown, JSON, CSV, XLSX, SRT, manifest ਅਤੇ ZIP।

## ਵਰਤੋਂ ਦਾ ਤਰੀਕਾ

1. **1. Settings** ਵਿੱਚ `INPUT_MODE` ਚੁਣੋ ਅਤੇ ਲੋੜ ਅਨੁਸਾਰ ਹੋਰ ਸੈਟਿੰਗਾਂ ਬਦਲੋ।
2. **Runtime → Run all** ਚੁਣੋ।
3. `INPUT_MODE = "upload"` ਨਾਲ **2. File selection / Google Drive mount** ਵਿੱਚ ਫ਼ਾਈਲਾਂ ਚੁਣੋ।
4. ਪ੍ਰੋਸੈਸਿੰਗ ਪੂਰੀ ਹੋਣ ਤੋਂ ਬਾਅਦ ZIP ਆਪਣੇ ਆਪ ਡਾਊਨਲੋਡ ਹੁੰਦਾ ਹੈ।

## ਆਉਟਪੁੱਟ ਸ਼ੈਲੀ, ਫੋਕਸ ਮੋਡ ਅਤੇ ਕਸਟਮ ਸ਼ਬਦਾਵਲੀ

- `OUTPUT_STYLE`: `intended` (ਡਿਫ਼ੌਲਟ) ਸਾਫ਼ ਟੈਕਸਟ ਦਿੰਦਾ ਹੈ; `verbatim` ਸ਼ਬਦ-ਬ-ਸ਼ਬਦ ਲਿਖਦਾ ਹੈ।
- `USE_FAST_ENGINE`: `True` ਹੋਣ 'ਤੇ `haas_asr.fast.accelerate(model)` ਚਾਲੂ ਕਰਦਾ ਹੈ (ਡਿਫ਼ੌਲਟ `False`)।
- `ENABLE_FOCUS_MODE` / `FOCUS_SPEAKER_PATH`: ਭਾਗ 2 ਵਿੱਚ 0.5–60 ਸਕਿੰਟ ਕਲਿੱਪ ਅਪਲੋਡ ਕਰਨ ਲਈ ਖਾਲੀ ਛੱਡੋ ਜਾਂ MyDrive ਪਾਥ (ਜਾਂ ਪੂਰਾ ਪਾਥ) ਦਿਓ।
- `CUSTOM_VOCABULARY`: `Term=reading1,reading2; Term2=reading` ਦਰਜ ਕਰੋ (ਉਚਾਰਣ ਆਮ ਤੌਰ 'ਤੇ ਕਾਨਾ ਵਿੱਚ; `=reading` ਵਿਕਲਪਿਕ ਹੈ)।

## ਟਾਈਮਸਟੈਂਪ ਮੋਡ

- `none`: ਕੋਈ ਸਮਾਂ ਜਾਣਕਾਰੀ ਨਹੀਂ।
- `subtitle`: ਹਿੱਸਿਆਂ ਦੇ ਅੰਦਾਜ਼ਨ ਸ਼ੁਰੂ/ਅੰਤ ਸਮੇਂ ਦੇ ਨਾਲ SRT (ਸ਼ਬਦ-ਪੱਧਰ ਦੀ ਨਹੀਂ)।

## ਡੀਕੋਡਰ

Haas-ja-v1.5 ਸਿਰਫ਼ TDT ਵਰਤਦਾ ਹੈ; CTC ਉਪਲਬਧ ਨਹੀਂ ਹੈ।

## ਲੰਬੀਆਂ ਫ਼ਾਈਲਾਂ

`CHUNK_SECONDS` ਲੰਬੀਆਂ ਫ਼ਾਈਲਾਂ ਲਈ ਅੰਦਰੂਨੀ ਹਿੱਸੇ ਦੀ ਮਿਆਦ ਨੂੰ ਕੰਟਰੋਲ ਕਰਦਾ ਹੈ। ਜ਼ਿਆਦਾਤਰ ਮਾਮਲਿਆਂ ਵਿੱਚ ਡਿਫ਼ੌਲਟ ਮੁੱਲ ਦੀ ਸਿਫ਼ਾਰਸ਼ ਕੀਤੀ ਜਾਂਦੀ ਹੈ।

## ਸਥਾਨਕ UI

ASR ਮਾਡਲ ਖੁਦ **ਸਿਰਫ਼ ਜਾਪਾਨੀ ਭਾਸ਼ਾ ਲਈ** ਹੈ। README ਅਤੇ Colab UI ਦਾ ਸਥਾਨਕਕਰਨ ਸਾਰੀਆਂ **183 ਸਰਗਰਮ ISO 639 Set 1 ਭਾਸ਼ਾਵਾਂ** (`sh` ਨੂੰ ਛੱਡ ਕੇ) ਨੂੰ ਕਵਰ ਕਰਦਾ ਹੈ।

ਅੰਗਰੇਜ਼ੀ (`en`) ਮੁੱਖ ਅਨੁਵਾਦ ਸਰੋਤ ਹੈ। ਜਾਪਾਨੀ (`ja`) ਸਮੀਖਿਆ ਕੀਤਾ ਅਨੁਵਾਦ ਹੈ ਅਤੇ ਮੁੱਖ `README.md` ਵਜੋਂ ਕਾਪੀ ਹੁੰਦਾ ਹੈ। ਬਾਕੀ 181 ਭਾਸ਼ਾਵਾਂ ਅੰਗਰੇਜ਼ੀ ਤੋਂ ਅਨੁਵਾਦ ਕੀਤੀਆਂ ਗਈਆਂ ਹਨ।

## ਨੋਟ

- ਜੇ GPU ਉਪਲਬਧ ਨਾ ਹੋਵੇ ਤਾਂ ਨੋਟਬੁੱਕ ਰੁਕ ਜਾਂਦੀ ਹੈ।
- ਪਹਿਲੀ ਵਾਰ ਚਲਾਉਣ 'ਤੇ NeMo ਅਤੇ ਮਾਡਲ (~1.29 GB) ਡਾਊਨਲੋਡ ਹੁੰਦਾ ਹੈ।
- ਲੰਬਾ ਆਡੀਓ ਅੰਦਰੂਨੀ ਹਿੱਸਿਆਂ ਵਿੱਚ ਪ੍ਰੋਸੈਸ ਹੁੰਦਾ ਹੈ, ਜੋ ਸੀਮਾਵਾਂ 'ਤੇ ਪਛਾਣ ਨੂੰ ਪ੍ਰਭਾਵਿਤ ਕਰ ਸਕਦਾ ਹੈ।

## ਮੁੱਖ ਸਰੋਤ ਅਤੇ ਨਿਰਮਾਣ

ਅਨੁਵਾਦਯੋਗ canonical sources:

```text
source/README.en.md
notebooks/Haas_Japanese_Colab_en.ipynb
```

`locales/en.json` ਸਿੰਕ੍ਰੋਨਾਈਜ਼ ਕੀਤੀ ਮੁੱਖ ਕਾਪੀ ਹੈ। ਜਾਪਾਨੀ `locales/ja.json` ਵਿੱਚ ਸੰਭਾਲੀ ਜਾਂਦੀ ਹੈ।

```bash
python scripts/sync_from_english.py
python scripts/build_languages.py
python scripts/build_notebooks.py
python scripts/build_readmes.py
python scripts/check_repository.py
```

ਅਨੁਵਾਦ ਸੰਭਾਲ ਆਮ CI ਤੋਂ ਵੱਖਰੀ ਹੈ।

## ਲਾਇਸੰਸ

ਇਹ ਰਿਪੋਜ਼ਿਟਰੀ MIT ਲਾਇਸੰਸ ਅਧੀਨ ਹੈ। Third Intelligence ਮਾਡਲ ਇੱਥੇ ਮੁੜ-ਵੰਡਿਆ ਨਹੀਂ ਜਾਂਦਾ ਅਤੇ **Apache-2.0** ਅਧੀਨ ਹੈ। ਤੀਜੀ-ਧਿਰ ਦੀਆਂ ਨਿਰਭਰਤਾਵਾਂ ਦੇ ਆਪਣੇ ਲਾਇਸੰਸ ਬਰਕਰਾਰ ਰਹਿੰਦੇ ਹਨ।
