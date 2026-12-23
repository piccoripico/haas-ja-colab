# Haas Japanese Colab

Third Intelligence-এর **Haas-ja-v1.5** ব্যবহার করে জাপানি অডিও ও ভিডিও ট্রান্সক্রাইব করার জন্য Google Colab নোটবুক।

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/piccoripico/haas-ja-colab/blob/main/notebooks/Haas_Japanese_Colab_bn.ipynb)

## বৈশিষ্ট্যসমূহ

- **বিনামূল্যে:** Google Colab-এর ফ্রি GPU রানটাইমে চলে।
- **জাপানি ASR:** উন্নত নয়েজ প্রতিরোধ ও যতিচিহ্নসহ [`third-intelligence/Haas-ja-v1.5`](https://huggingface.co/third-intelligence/Haas-ja-v1.5) (~0.63B প্যারামিটার) ব্যবহার করে।
- **আউটপুট স্টাইল:** `intended` (ডিফল্ট) এবং `verbatim`-এর মধ্যে পরিবর্তন করুন।
- **ফোকাস মোড:** একাধিক কণ্ঠস্বর থাকলে একজন বক্তার ওপর মনোযোগ দিতে 0.5–60 সেকেন্ডের রেফারেন্স ক্লিপ দিন।
- **কাস্টম শব্দভাণ্ডার:** নাম ও কারিগরি পরিভাষার শনাক্তকরণ উন্নত করুন।
- **ঐচ্ছিক দ্রুত ইঞ্জিন:** `USE_FAST_ENGINE` ডিফল্টভাবে `False`; দীর্ঘ বা ব্যাচ কাজের জন্য চালু করুন (Colab T4-এ প্রথম কম্পাইলেশন ~2 মিনিট)।
- **টাইমস্ট্যাম্প ও সাবটাইটেল:** `subtitle` আনুমানিক অংশের সীমানাসহ SRT তৈরি করে; `none` সময় তথ্য বন্ধ রাখে।
- **দীর্ঘ ফাইল প্রক্রিয়াকরণ:** দীর্ঘ অডিও ও ভিডিও ফাইলও প্রক্রিয়া করা যায়।
- **Google Drive সমর্থন:** সরাসরি আপলোড করুন বা Google Drive থেকে পড়ুন; আউটপুট ZIP Drive-এ সংরক্ষণ করা যায়।
- **একাধিক আউটপুট:** TXT, Markdown, JSON, CSV, XLSX, SRT, manifest এবং ZIP।

## ব্যবহারবিধি

1. **1. Settings**-এ `INPUT_MODE` নির্বাচন করুন এবং প্রয়োজনে অন্যান্য সেটিংস পরিবর্তন করুন।
2. **Runtime → Run all** নির্বাচন করুন।
3. `INPUT_MODE = "upload"` হলে **2. File selection / Google Drive mount**-এ ফাইল নির্বাচন করুন।
4. প্রক্রিয়া শেষ হলে আউটপুট ZIP স্বয়ংক্রিয়ভাবে ডাউনলোড হয়।

## আউটপুট স্টাইল, ফোকাস মোড এবং কাস্টম শব্দভাণ্ডার

- `OUTPUT_STYLE`: `intended` (ডিফল্ট) ফিলার ও পুনরারম্ভ ছাড়া পরিষ্কার লেখা দেয়; `verbatim` বলা অনুযায়ী হুবহু লেখে।
- `USE_FAST_ENGINE`: `True` হলে `haas_asr.fast.accelerate(model)` চালু করে (ডিফল্ট `False`)।
- `ENABLE_FOCUS_MODE` / `FOCUS_SPEAKER_PATH`: চালু থাকলে বিভাগ 2-এ 0.5–60 সেকেন্ডের ক্লিপ আপলোড করতে ফাঁকা রাখুন, অথবা MyDrive-এর অধীনে পাথ (বা সম্পূর্ণ পাথ) দিন।
- `CUSTOM_VOCABULARY`: `Term=reading1,reading2; Term2=reading` লিখুন (উচ্চারণ সাধারণত কানায়; `=reading` বাদ দেওয়া যেতে পারে)।

## টাইমস্ট্যাম্প মোড

- `none`: কোনো সময় তথ্য নেই।
- `subtitle`: আনুমানিক অডিও অংশের শুরু/শেষ সময়সহ SRT (শব্দ-স্তরের অ্যালাইনমেন্ট নয়)।

## ডিকোডার

Haas-ja-v1.5 শুধুমাত্র TDT ব্যবহার করে; CTC উপলব্ধ নয়।

## দীর্ঘ ফাইল

`CHUNK_SECONDS` দীর্ঘ ফাইলের অভ্যন্তরীণ অংশের দৈর্ঘ্য নির্ধারণ করে। অধিকাংশ ক্ষেত্রে ডিফল্ট মান সুপারিশকৃত।

## স্থানীয়কৃত UI

ASR মডেলটি নিজে **শুধুমাত্র জাপানি ভাষার জন্য**। README এবং Colab UI-এর স্থানীয়করণ **183টি সক্রিয় ISO 639 Set 1 ভাষা** (`sh` বাদে) কভার করে।

ইংরেজি (`en`) হলো মূল অনুবাদ উৎস। জাপানি (`ja`) পর্যালোচিত অনুবাদ এবং মূল `README.md` হিসেবে কপি করা হয়। বাকি 181টি ভাষা ইংরেজি থেকে অনূদিত।

## নোট

- GPU না থাকলে নোটবুক থেমে যায়।
- প্রথমবার চালানোর সময় NeMo এবং প্রায় 1.29 GB মডেল ডাউনলোড হয়।
- দীর্ঘ অডিও অভ্যন্তরীণ অংশে প্রক্রিয়া করা হয় বলে সীমানায় শনাক্তকরণ প্রভাবিত হতে পারে।

## মূল উৎস ও জেনারেশন

অনুবাদযোগ্য মূল উৎসসমূহ:

```text
source/README.en.md
notebooks/Haas_Japanese_Colab_en.ipynb
```

`locales/en.json` হলো সমন্বিত মূল স্ন্যাপশট। জাপানি `locales/ja.json`-এ রক্ষণাবেক্ষণ করা হয়।

```bash
python scripts/sync_from_english.py
python scripts/build_languages.py
python scripts/build_notebooks.py
python scripts/build_readmes.py
python scripts/check_repository.py
```

অনুবাদ রক্ষণাবেক্ষণ সাধারণ CI থেকে আলাদা।

## লাইসেন্স

এই রিপোজিটরিটি MIT লাইসেন্সের অধীনে। Third Intelligence মডেলটি এখানে পুনর্বিতরণ করা হয় না এবং এটি **Apache-2.0** লাইসেন্সের অধীন। তৃতীয় পক্ষের নির্ভরতাগুলোর নিজস্ব লাইসেন্স প্রযোজ্য।
