# Haas Japanese Colab

Third Intelligence के **Haas-ja-v1.5** के साथ जापानी ऑडियो और वीडियो को ट्रांसक्राइब करने के लिए Google Colab नोटबुक।

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/piccoripico/haas-ja-colab/blob/main/notebooks/Haas_Japanese_Colab_hi.ipynb)

## विशेषताएँ

- **निःशुल्क:** Google Colab के मुफ़्त GPU रनटाइम पर चलता है।
- **जापानी ASR:** बेहतर शोर प्रतिरोध और विराम चिह्नों के साथ [`third-intelligence/Haas-ja-v1.5`](https://huggingface.co/third-intelligence/Haas-ja-v1.5) (~0.63B पैरामीटर) का उपयोग करता है।
- **आउटपुट शैलियाँ:** `intended` (डिफ़ॉल्ट) और `verbatim` के बीच स्विच करें।
- **फ़ोकस मोड:** आवाज़ों के ओवरलैप होने पर एक वक्ता पर ध्यान केंद्रित करने के लिए 0.5–60 सेकंड की संदर्भ क्लिप दें।
- **कस्टम शब्दावली:** वैकल्पिक उच्चारण के साथ नामों और तकनीकी शब्दों की पहचान बढ़ाएँ।
- **वैकल्पिक तेज़ इंजन:** `USE_FAST_ENGINE` डिफ़ॉल्ट रूप से `False` है; लंबी या बैच प्रक्रियाओं के लिए चालू करें (Colab T4 पर पहला कंपाइलेशन ~2 मिनट)।
- **टाइमस्टैम्प और सबटाइटल:** `subtitle` अनुमानित खंड सीमाओं के साथ SRT बनाता है; `none` समय बंद करता है।
- **लंबी फ़ाइल प्रोसेसिंग:** लंबी ऑडियो और वीडियो फ़ाइलों को भी प्रोसेस किया जा सकता है।
- **Google Drive समर्थन:** सीधे अपलोड करें या Google Drive से पढ़ें; आउटपुट ZIP को Drive में सहेजा जा सकता है।
- **एकाधिक आउटपुट:** TXT, Markdown, JSON, CSV, XLSX, SRT, manifest और ZIP।

## उपयोग

1. **1. Settings** में `INPUT_MODE` चुनें और आवश्यकता अनुसार अन्य सेटिंग्स समायोजित करें।
2. **Runtime → Run all** चुनें।
3. `INPUT_MODE = "upload"` के साथ **2. File selection / Google Drive mount** में फ़ाइलें चुनें।
4. प्रक्रिया पूरी होने के बाद आउटपुट ZIP अपने आप डाउनलोड होता है।

## आउटपुट शैली, फ़ोकस मोड और कस्टम शब्दावली

- `OUTPUT_STYLE`: `intended` (डिफ़ॉल्ट) फ़िलर शब्दों के बिना साफ़ पाठ देता है; `verbatim` शब्दशः ट्रांसक्राइब करता है।
- `USE_FAST_ENGINE`: `True` होने पर `haas_asr.fast.accelerate(model)` सक्षम करता है (`False` डिफ़ॉल्ट)।
- `ENABLE_FOCUS_MODE` / `FOCUS_SPEAKER_PATH`: अनुभाग 2 में 0.5–60 सेकंड की क्लिप अपलोड करने के लिए खाली छोड़ें, या MyDrive में पथ (या पूर्ण पथ) दें।
- `CUSTOM_VOCABULARY`: `Term=reading1,reading2; Term2=reading` दर्ज करें (उच्चारण आमतौर पर काना में; `=reading` वैकल्पिक है)।

## टाइमस्टैम्प मोड

- `none`: कोई समय जानकारी नहीं।
- `subtitle`: अनुमानित खंड प्रारंभ/समाप्ति समय के साथ SRT (शब्द-स्तरीय संरेखण नहीं)।

## डिकोडर

Haas-ja-v1.5 केवल TDT का उपयोग करता है; CTC उपलब्ध नहीं है।

## लंबी फ़ाइलें

`CHUNK_SECONDS` लंबी फ़ाइलों के लिए आंतरिक खंड की अवधि नियंत्रित करता है। अधिकांश मामलों में डिफ़ॉल्ट मान अनुशंसित है।

## स्थानीयकृत UI

ASR मॉडल स्वयं **केवल जापानी के लिए** है। README और Colab UI का स्थानीयकरण सभी **183 सक्रिय ISO 639 Set 1 भाषाओं** (`sh` को छोड़कर) को कवर करता है।

अंग्रेज़ी (`en`) मुख्य अनुवाद स्रोत है। जापानी (`ja`) समीक्षित अनुवाद है और इसे मुख्य `README.md` के रूप में कॉपी किया जाता है। अन्य 181 भाषाएँ अंग्रेज़ी से अनुवादित हैं।

## नोट्स

- यदि GPU उपलब्ध नहीं है तो नोटबुक रुक जाती है।
- पहली बार चलाने पर NeMo और मॉडल (~1.29 GB) डाउनलोड होते हैं।
- लंबा ऑडियो आंतरिक खंडों में प्रोसेस होता है, जिससे सीमाओं पर पहचान प्रभावित हो सकती है।

## मुख्य स्रोत और जनरेशन

Canonical अनुवाद योग्य स्रोत:

```text
source/README.en.md
notebooks/Haas_Japanese_Colab_en.ipynb
```

`locales/en.json` सिंक्रनाइज़ किया गया मुख्य स्नैपशॉट है। जापानी को `locales/ja.json` में रखा जाता है।

```bash
python scripts/sync_from_english.py
python scripts/build_languages.py
python scripts/build_notebooks.py
python scripts/build_readmes.py
python scripts/check_repository.py
```

अनुवाद रखरखाव सामान्य CI से अलग है।

## लाइसेंस

यह रिपॉजिटरी MIT लाइसेंस के अंतर्गत है। Third Intelligence मॉडल यहाँ पुनर्वितरित नहीं किया जाता है और **Apache-2.0** के अधीन है। तृतीय-पक्ष निर्भरताओं के अपने-अपने लाइसेंस लागू रहते हैं।
