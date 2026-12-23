# Haas Japanese Colab

Third Intelligence-ৰ **Haas-ja-v1.5** ব্যৱহাৰ কৰি জাপানী অডিঅ' আৰু ভিডিঅ' লিপিবদ্ধ কৰাৰ বাবে Google Colab নোটবুক।

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/piccoripico/haas-ja-colab/blob/main/notebooks/Haas_Japanese_Colab_as.ipynb)

## বৈশিষ্ট্যসমূহ

- **বিনামূলীয়া:** Google Colab-ৰ বিনামূলীয়া GPU ৰানটাইমত চলে।
- **জাপানী ASR:** [`third-intelligence/Haas-ja-v1.5`](https://huggingface.co/third-intelligence/Haas-ja-v1.5) ব্যৱহাৰ কৰে, প্ৰায় 0.63B পেৰামিটাৰৰ উন্নত মডেল।
- **আউটপুট শৈলী:** `intended` (ডিফল্ট) আৰু `verbatim`-ৰ মাজত সলনি কৰক।
- **ফ'কাছ মোড:** একাধিক মাত থাকিলে এজন বক্তাৰ ওপৰত মনোযোগ দিবলৈ 0.5–60 ছেকেণ্ডৰ ৰেফাৰেন্স ক্লিপ দিয়ক।
- **কাষ্টম শব্দভাণ্ডাৰ:** নাম আৰু কাৰিকৰী শব্দৰ স্বীকৃতি বৃদ্ধি কৰক।
- **বৈকল্পিক দ্ৰুত ইঞ্জিন:** `USE_FAST_ENGINE` ডিফল্টভাৱে `False`; দীঘল বা বহু ফাইলৰ বাবে সক্ৰিয় কৰক (Colab T4-ত প্ৰথম কম্পাইলেচন প্ৰায় 2 মিনিট)।
- **টাইমষ্টেম্প আৰু ছাবটাইটেল:** `subtitle`-এ খণ্ডৰ আনুমানিক সময়সহ SRT তৈয়াৰ কৰে; `none`-এ সময় বন্ধ কৰে।
- **দীঘল ফাইল প্ৰচেছিং:** দীঘল অডিঅ' আৰু ভিডিঅ' ফাইলো প্ৰচেছ কৰিব পাৰি।
- **Google Drive সমৰ্থন:** ফাইল আপলোড কৰক বা Google Drive-ৰ পৰা পঢ়ক; আউটপুট ZIP Drive-ত সংৰক্ষণ কৰিব পাৰি।
- **বহু আউটপুট:** TXT, Markdown, JSON, CSV, XLSX, SRT, manifest, আৰু ZIP।

## ব্যৱহাৰ বিধি

1. **1. Settings**-ত `INPUT_MODE` নিৰ্বাচন কৰক আৰু প্ৰয়োজনীয় ছেটিংছ সলনি কৰক।
2. **Runtime → Run all** নিৰ্বাচন কৰক।
3. `INPUT_MODE = "upload"`-ত **2. File selection / Google Drive mount**-ত ফাইল নিৰ্বাচন কৰক।
4. প্ৰক্ৰিয়া সম্পূৰ্ণ হ'লে ZIP স্বয়ংক্ৰিয়ভাৱে ডাউনলোড হ'ব।

## আউটপুট শৈলী, ফ'কাছ মোড আৰু কাষ্টম শব্দভাণ্ডাৰ

- `OUTPUT_STYLE`: `intended` (ডিফল্ট) পৰিষ্কাৰ পাঠ্য দিয়ে; `verbatim`-এ যিদৰে কোৱা হৈছে তেনেদৰেই লিখে।
- `USE_FAST_ENGINE`: `True` হ'লে `haas_asr.fast.accelerate(model)` সক্ৰিয় কৰে (ডিফল্ট `False`)।
- `ENABLE_FOCUS_MODE` / `FOCUS_SPEAKER_PATH`: সক্ৰিয় থাকিলে শাখা 2-ত 0.5–60 ছেকেণ্ডৰ ক্লিপ আপলোড কৰিবলৈ খালী ৰাখক, বা MyDrive-ৰ অধীনত পথ দিয়ক।
- `CUSTOM_VOCABULARY`: `Term=reading1,reading2; Term2=reading` লিখক (`=reading` বৈকল্পিক)।

## টাইমষ্টেম্প মোড

- `none`: কোনো সময় তথ্য নাই।
- `subtitle`: খণ্ডৰ আনুমানিক আৰম্ভণি/শেষ সময়সহ SRT।

## ডিকোডাৰ

Haas-ja-v1.5-এ কেৱল TDT ব্যৱহাৰ কৰে; CTC উপলব্ধ নহয়।

## দীঘল ফাইল

`CHUNK_SECONDS`-এ দীঘল ফাইলৰ খণ্ডৰ দৈৰ্ঘ্য নিয়ন্ত্ৰণ কৰে। বেছিভাগ ক্ষেত্ৰত ডিফল্ট মান উপযোগী।

## স্থানীয়কৃত UI

ASR মডেলটো কেৱল **জাপানী ভাষাৰ বাবে**। README আৰু Colab UI-এ **183টা সক্ৰিয় ISO 639 Set 1 ভাষা** (`sh` বাদ দি) সামৰি লয়।

ইংৰাজী (`en`) মূল অনুবাদ উৎস। জাপানী (`ja`) পৰ্যালোচিত অনুবাদ আৰু মূল `README.md` হিচাপে কপি কৰা হয়। বাকী 181টা ভাষা ইংৰাজীৰ পৰা অনুবাদ কৰা হয়।

## টোকা

- GPU নাথাকিলে নোটবুকটো ৰৈ যাব।
- প্ৰথমবাৰ চলাওঁতে NeMo আৰু প্ৰায় 1.29 GB মডেল ডাউনলোড হয়।
- দীঘল অডিঅ' খণ্ডত ভাগ কৰি প্ৰচেছ কৰা হয়।

## মূল উৎস আৰু নিৰ্মাণ

অনুবাদযোগ্য মূল উৎসসমূহ:

```text
source/README.en.md
notebooks/Haas_Japanese_Colab_en.ipynb
```

`locales/en.json` সমন্বিত মূল স্নেপশ্বট। জাপানী `locales/ja.json`-ত ৰখা হয়।

```bash
python scripts/sync_from_english.py
python scripts/build_languages.py
python scripts/build_notebooks.py
python scripts/build_readmes.py
python scripts/check_repository.py
```

অনুবাদ ৰক্ষণাবেক্ষণ সাধাৰণ CI-ৰ পৰা পৃথক।

## অনুজ্ঞাপত্ৰ

এই ৰিপ'জিটৰীটো MIT অনুজ্ঞাপত্ৰৰ অধীনত। Third Intelligence মডেল ইয়াত পুনৰ বিতৰণ কৰা নহয় আৰু ই **Apache-2.0** ৰ অধীনত। তৃতীয়-পক্ষৰ নিৰ্ভৰতাসমূহৰ নিজা অনুজ্ঞাপত্ৰ থাকে।
