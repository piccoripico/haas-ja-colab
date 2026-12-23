# Haas Japanese Colab

Third Intelligence च्या **Haas-ja-v1.5** सह जपानी ऑडिओ आणि व्हिडिओ ट्रान्सक्राइब करण्यासाठी Google Colab नोटबुक.

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/piccoripico/haas-ja-colab/blob/main/notebooks/Haas_Japanese_Colab_mr.ipynb)

## वैशिष्ट्ये

- **मोफत:** Google Colab च्या मोफत GPU रनटाइमवर चालते.
- **जपानी ASR:** सुधारित गोंगाट प्रतिकारशक्ती आणि विरामचिन्हांसह [`third-intelligence/Haas-ja-v1.5`](https://huggingface.co/third-intelligence/Haas-ja-v1.5) (~0.63B पॅरामीटर्स) वापरते.
- **आउटपुट शैली:** `intended` (डीफॉल्ट) आणि `verbatim` यामध्ये स्विच करा.
- **फोकस मोड:** आवाज एकत्र आल्यास एका वक्त्यावर लक्ष केंद्रित करण्यासाठी 0.5–60 सेकंद संदर्भ क्लिप द्या.
- **कस्टम शब्दसंग्रह:** नावे आणि तांत्रिक संज्ञांची ओळख सुधारण्यासाठी पर्यायी उच्चार जोडा.
- **पर्यायी वेगवान इंजिन:** `USE_FAST_ENGINE` डीफॉल्टनुसार `False` आहे; लांब किंवा बॅच प्रक्रियांसाठी सुरू करा (Colab T4 वर पहिले कंपायलेशन ~2 मिनिटे).
- **टाइमस्टॅम्प आणि सबटायटल्स:** `subtitle` अंदाजित भागांच्या मर्यादेसह SRT तयार करते; `none` वेळ बंद करते.
- **लांब फायली प्रक्रिया:** लांब ऑडिओ आणि व्हिडिओ फायलीदेखील प्रोसेस करता येतात.
- **Google Drive समर्थन:** थेट अपलोड करा किंवा Google Drive मधून वाचा; आउटपुट ZIP Drive मध्ये जतन करता येते.
- **अनेक आउटपुट:** TXT, Markdown, JSON, CSV, XLSX, SRT, manifest आणि ZIP.

## वापरण्याची पद्धत

1. **1. Settings** मध्ये `INPUT_MODE` निवडा आणि आवश्यक असल्यास इतर सेटिंग्ज समायोजित करा.
2. **Runtime → Run all** निवडा.
3. `INPUT_MODE = "upload"` सह **2. File selection / Google Drive mount** मध्ये फायली निवडा.
4. प्रक्रिया पूर्ण झाल्यावर आउटपुट ZIP आपोआप डाउनलोड होते.

## आउटपुट शैली, फोकस मोड आणि कस्टम शब्दसंग्रह

- `OUTPUT_STYLE`: `intended` (डीफॉल्ट) स्वच्छ मजकूर देते; `verbatim` शब्दशः लिहिते.
- `USE_FAST_ENGINE`: `True` असताना `haas_asr.fast.accelerate(model)` सुरू करते (डीफॉल्ट `False`).
- `ENABLE_FOCUS_MODE` / `FOCUS_SPEAKER_PATH`: विभाग 2 मध्ये 0.5–60 सेकंद क्लिप अपलोड करण्यासाठी रिकामे सोडा किंवा MyDrive मधील मार्ग (किंवा पूर्ण मार्ग) द्या.
- `CUSTOM_VOCABULARY`: `Term=reading1,reading2; Term2=reading` प्रविष्ट करा (उच्चार सहसा काना मध्ये; `=reading` पर्यायी आहे).

## टाइमस्टॅम्प मोड्स

- `none`: वेळेची माहिती नाही.
- `subtitle`: भागांच्या अंदाजित सुरुवात/शेवट वेळेसह SRT (शब्द-स्तरीय नाही).

## डीकोडर

Haas-ja-v1.5 फक्त TDT वापरते; CTC उपलब्ध नाही.

## लांब फायली

`CHUNK_SECONDS` लांब फायलींसाठी अंतर्गत भागाचा कालावधी नियंत्रित करते. बहुतेक प्रकरणांमध्ये डीफॉल्ट मूल्य शिफारस केले जाते.

## स्थानिकीकृत UI

ASR मॉडेल स्वतः **केवळ जपानी भाषेसाठी** आहे. README आणि Colab UI स्थानिकीकरण सर्व **183 सक्रिय ISO 639 Set 1 भाषा** (`sh` वगळून) समाविष्ट करते.

इंग्रजी (`en`) हा मुख्य भाषांतर स्रोत आहे. जपानी (`ja`) हे पुनरावलोकन केलेले भाषांतर असून मुख्य `README.md` म्हणून कॉपी केले जाते. उर्वरित 181 भाषा इंग्रजीतून भाषांतरित केल्या आहेत.

## टीपा

- GPU उपलब्ध नसल्यास नोटबुक थांबते.
- पहिल्यांदा चालवताना NeMo आणि मॉडेल (~1.29 GB) डाउनलोड होते.
- लांब ऑडिओ अंतर्गत भागांमध्ये प्रोसेस केला जातो, ज्याचा सीमांवर ओळखीवर परिणाम होऊ शकतो.

## मुख्य स्रोत आणि निर्मिती

भाषांतरयोग्य canonical sources:

```text
source/README.en.md
notebooks/Haas_Japanese_Colab_en.ipynb
```

`locales/en.json` ही समक्रमित मुख्य प्रत आहे. जपानी `locales/ja.json` मध्ये जतन केले जाते.

```bash
python scripts/sync_from_english.py
python scripts/build_languages.py
python scripts/build_notebooks.py
python scripts/build_readmes.py
python scripts/check_repository.py
```

भाषांतर देखभाल सामान्य CI पासून वेगळी आहे.

## परवाना

ही रिपॉझिटरी MIT परवान्याअंतर्गत आहे. Third Intelligence मॉडेल येथे पुनर्वितरित केले जात नाही आणि ते **Apache-2.0** च्या अधीन आहे. तृतीय-पक्ष अवलंबित्वांचे स्वतःचे परवाने लागू राहतात.
