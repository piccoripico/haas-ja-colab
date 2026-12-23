# Haas Japanese Colab

Third Intelligence इत्यस्य **Haas-ja-v1.5** द्वारा जापानीश्रव्य-दृश्यलेखनाय Google Colab पुस्तिका।

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/piccoripico/haas-ja-colab/blob/main/notebooks/Haas_Japanese_Colab_sa.ipynb)

## वैशिष्ट्यानि

- **निःशुल्कम्:** Google Colab निःशुल्क-GPU वातावरणें प्रचलति।
- **जापानी ASR:** उन्नतध्वनिप्रतिरोध-विरामचिह्नयुक्तं [`third-intelligence/Haas-ja-v1.5`](https://huggingface.co/third-intelligence/Haas-ja-v1.5) (~0.63B) प्रयुङ्क्ते।
- **निर्गमशैल्यः:** `intended` (पूर्वनिश्चितम्) तथा `verbatim` इत्यनयोः मध्ये परिवर्तयत।
- **एकाग्रताविधिः:** स्वरसम्मिश्रणे एकस्मिन् वक्तारि ध्यानं दातुं 0.5–60 सैकण्ड् सन्दर्भश्रव्यं ददत।
- **विशिष्टशब्दकोशः:** वैकल्पिकोच्चारणैः नामानि प्राविधिकपदानि च दृढीकुरुत।
- **वैकल्पिकं द्रुतयन्त्रम्:** `USE_FAST_ENGINE` पूर्वनिश्चितरूपेण `False` अस्ति; दीर्घ-समूहकार्ययोः कृते उद्घाटयत (~2 निमेषौ प्रथमसङ्कलनाय Colab T4 मध्ये)।
- **कालमुद्राः उपशीर्षकाणि च:** `subtitle` अनुमानितखण्डसीमाभिः SRT निर्माति; `none` कालं निवारयति।
- **दीर्घसञ्चिकाः:** दीर्घाः श्रव्य-दृश्यसञ्चिकाः अपि संसाधयति।
- **Google Drive समर्थनम्:** साक्षात् आरोपयत अथवा Google Drive तः पठत; निर्गम-ZIP Drive मध्ये रक्षितुं शक्यते।
- **बहुविधनिर्गमाः:** TXT, Markdown, JSON, CSV, XLSX, SRT, manifest तथा ZIP।

## उपयोगविधिः

1. **1. Settings** मध्ये `INPUT_MODE` चिनुत अन्यनियमांश्च समायोजयत।
2. **Runtime → Run all** चिनुत।
3. `INPUT_MODE = "upload"` सह **2. File selection / Google Drive mount** मध्ये सञ्चिकाः चिनुत।
4. समाप्तौ ZIP स्वयमेव अवरोहति।

## निर्गमशैली, एकाग्रताविधिः, विशिष्टशब्दकोशश्च

- `OUTPUT_STYLE`: `intended` (पूर्वनिश्चितम्) शुद्धपाठं ददाति; `verbatim` अक्षरशः लिखति।
- `USE_FAST_ENGINE`: `True` सति `haas_asr.fast.accelerate(model)` उद्घाटयति (`False` पूर्वनिश्चितम्)।
- `ENABLE_FOCUS_MODE` / `FOCUS_SPEAKER_PATH`: विभाग 2 मध्ये 0.5–60 सैकण्ड् आरोपणाय रिक्तं त्यजत अथवा MyDrive मार्गं (पूर्णमार्गं वा) निर्दिशत।
- `CUSTOM_VOCABULARY`: `Term=reading1,reading2; Term2=reading` लिखत (उच्चारणानि प्रायः कानाक्षरेषु; `=reading` वैकल्पिकम्)।

## कालमुद्राविधयः

- `none`: कालसूचना नास्ति।
- `subtitle`: खण्डानां अनुमानितारम्भ/समाप्तिकालैः SRT (न शब्दस्तरे)।

## विकूटकम् (Decoder)

Haas-ja-v1.5 केवलं TDT प्रयुङ्क्ते; CTC न उपलब्धम्।

## दीर्घसञ्चिकाः

`CHUNK_SECONDS` दीर्घसञ्चिकानां अन्तःखण्डावधिं नियन्त्रयति। प्रायः पूर्वनिश्चितमानं अनुशंसितम्।

## बहुभाषिकं UI

ASR प्रतिमानं स्वयं **केवलं जापानीभाषायै** अस्ति। README तथा Colab UI अनुवादः सर्वाः **183 सक्रियाः ISO 639 Set 1 भाषाः** (`sh` वर्जयित्वा) आवृणोति।

आङ्ग्लभाषा (`en`) प्रामाणिकानुवादस्रोतम् अस्ति। जापानी (`ja`) समीक्षितानुवादः अस्ति तथा मुख्य `README.md` रूपेण स्थाप्यते। अन्याः 181 भाषाः आङ्ग्लभाषातः अनूदिताः।

## टिप्पण्यः

- यदि GPU न उपलब्धं तर्हि पुस्तिका स्थगिता भवति।
- प्रथमप्रचलने NeMo तथा ~1.29 GB प्रतिमानं अवरोहति।
- दीर्घश्रव्यं अन्तःखण्डेषु संसाध्यते।

## प्रामाणिकस्रोतः निर्माणं च

अनुवादयोग्याः canonical स्रोतांसि:

```text
source/README.en.md
notebooks/Haas_Japanese_Colab_en.ipynb
```

`locales/en.json` समकालिकः प्रामाणिकप्रतिलिपिः। जापानी `locales/ja.json` मध्ये रक्ष्यते।

```bash
python scripts/sync_from_english.py
python scripts/build_languages.py
python scripts/build_notebooks.py
python scripts/build_readmes.py
python scripts/check_repository.py
```

अनुवादनिवर्हणं सामान्य-CI तः पृथक् अस्ति।

## अनुज्ञापत्रम्

अयं सङ्ग्रहः MIT अनुज्ञापत्रस्य अधीनम् अस्ति। Third Intelligence प्रतिमानं अत्र न पुनर्वितर्यते तथा **Apache-2.0** अधीनम् अस्ति। अन्यबाह्याश्रयाः स्वानुज्ञापत्राणि धारयन्ति।
