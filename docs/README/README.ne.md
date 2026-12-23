# Haas Japanese Colab

Third Intelligence को **Haas-ja-v1.5** बाट जापानी अडियो र भिडियो ट्रान्सक्राइब गर्न Google Colab नोटबुक।

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/piccoripico/haas-ja-colab/blob/main/notebooks/Haas_Japanese_Colab_ne.ipynb)

## विशेषताहरू

- **निःशुल्क:** Google Colab को निःशुल्क GPU रनटाइममा चल्छ।
- **जापानी ASR:** सुधारिएको हल्ला प्रतिरोध र विरामचिह्न सहित [`third-intelligence/Haas-ja-v1.5`](https://huggingface.co/third-intelligence/Haas-ja-v1.5) (~0.63B प्यारामिटर) प्रयोग गर्दछ।
- **आउटपुट शैलीहरू:** `intended` (पूर्वनिर्धारित) र `verbatim` बीच स्विच गर्नुहोस्।
- **फोकस मोड:** आवाज खप्टिँदा एक वक्तामा ध्यान केन्द्रित गर्न 0.5–60 सेकेन्डको सन्दर्भ क्लिप दिनुहोस्।
- **कस्टम शब्दकोश:** वैकल्पिक उच्चारणसहित नाम र प्राविधिक शब्दहरूको पहिचान बढाउनुहोस्।
- **वैकल्पिक छिटो इन्जिन:** `USE_FAST_ENGINE` पूर्वनिर्धारित रूपमा `False` हुन्छ; लामो वा ब्याच कार्यका लागि सक्रिय गर्नुहोस् (Colab T4 मा पहिलो कम्पाइलेसन ~2 मिनेट)।
- **टाइमस्ट्याम्प र सबटाइटल:** `subtitle` ले अनुमानित खण्ड सीमासहित SRT बनाउँछ; `none` ले समय बन्द गर्छ।
- **लामा फाइल प्रशोधन:** लामा अडियो र भिडियो फाइलहरू पनि प्रशोधन गर्न सकिन्छ।
- **Google Drive समर्थन:** सिधै अपलोड गर्नुहोस् वा Google Drive बाट पढ्नुहोस्; आउटपुट ZIP Drive मा सुरक्षित गर्न सकिन्छ।
- **बहु आउटपुट:** TXT, Markdown, JSON, CSV, XLSX, SRT, manifest र ZIP।

## प्रयोग गर्ने तरिका

1. **1. Settings** मा `INPUT_MODE` छान्नुहोस् र आवश्यकता अनुसार अन्य सेटिङ मिलाउनुहोस्।
2. **Runtime → Run all** छान्नुहोस्।
3. `INPUT_MODE = "upload"` सँग **2. File selection / Google Drive mount** मा फाइलहरू छान्नुहोस्।
4. प्रशोधन समाप्त भएपछि आउटपुट ZIP स्वतः डाउनलोड हुन्छ।

## आउटपुट शैली, फोकस मोड र कस्टम शब्दकोश

- `OUTPUT_STYLE`: `intended` (पूर्वनिर्धारित) ले सफा पाठ दिन्छ; `verbatim` ले शब्दशः ट्रान्सक्राइब गर्छ।
- `USE_FAST_ENGINE`: `True` हुँदा `haas_asr.fast.accelerate(model)` सक्रिय गर्छ (पूर्वनिर्धारित `False`)।
- `ENABLE_FOCUS_MODE` / `FOCUS_SPEAKER_PATH`: खण्ड 2 मा 0.5–60 सेकेन्ड क्लिप अपलोड गर्न खाली छोड्नुहोस् वा MyDrive पथ (वा पूर्ण पथ) दिनुहोस्।
- `CUSTOM_VOCABULARY`: `Term=reading1,reading2; Term2=reading` प्रविष्ट गर्नुहोस् (उच्चारण सामान्यतया कानामा; `=reading` वैकल्पिक छ)।

## टाइमस्ट्याम्प मोडहरू

- `none`: समय जानकारी छैन।
- `subtitle`: खण्डका अनुमानित सुरु/अन्त्य समयसहित SRT (शब्द-स्तरको होइन)।

## डिकोडर

Haas-ja-v1.5 ले TDT मात्र प्रयोग गर्दछ; CTC उपलब्ध छैन।

## लामा फाइलहरू

`CHUNK_SECONDS` ले लामा फाइलका लागि आन्तरिक खण्डको अवधि नियन्त्रण गर्छ। प्रायः पूर्वनिर्धारित मान सिफारिस गरिन्छ।

## स्थानीयकृत UI

ASR मोडेल आफैँ **जापानी भाषाका लागि मात्र** हो। README र Colab UI स्थानीयकरणले सबै **183 सक्रिय ISO 639 Set 1 भाषाहरू** (`sh` बाहेक) समेट्छ।

अंग्रेजी (`en`) मुख्य अनुवाद स्रोत हो। जापानी (`ja`) समीक्षा गरिएको अनुवाद हो र मुख्य `README.md` का रूपमा प्रतिलिपि गरिन्छ। बाँकी 181 भाषाहरू अंग्रेजीबाट अनुवाद गरिएका छन्।

## टिप्पणीहरू

- GPU उपलब्ध नभएमा नोटबुक रोकिन्छ।
- पहिलो पटक चलाउँदा NeMo र मोडेल (~1.29 GB) डाउनलोड हुन्छ।
- लामो अडियो आन्तरिक खण्डमा प्रशोधन हुने भएकाले सीमामा पहिचानमा असर पर्न सक्छ।

## मुख्य स्रोत र उत्पादन

अनुवाद गर्न मिल्ने canonical sources:

```text
source/README.en.md
notebooks/Haas_Japanese_Colab_en.ipynb
```

`locales/en.json` सिङ्क्रोनाइज गरिएको मुख्य प्रति हो। जापानी `locales/ja.json` मा राखिन्छ।

```bash
python scripts/sync_from_english.py
python scripts/build_languages.py
python scripts/build_notebooks.py
python scripts/build_readmes.py
python scripts/check_repository.py
```

अनुवाद मर्मत सामान्य CI बाट अलग छ।

## इजाजतपत्र

यो रिपोजिटरी MIT इजाजतपत्र अन्तर्गत छ। Third Intelligence मोडेल यहाँ पुनर्वितरण गरिँदैन र **Apache-2.0** अन्तर्गत छ। तेस्रो-पक्ष निर्भरताहरूको आफ्नै इजाजतपत्र कायम रहन्छ।
