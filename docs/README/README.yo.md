# Haas Japanese Colab

Ìwé àkọsílẹ̀ Google Colab láti kọ ohùn àti fídíò èdè Jàpáànù sílẹ̀ pẹ̀lú **Haas-ja-v1.5** ti Third Intelligence.

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/piccoripico/haas-ja-colab/blob/main/notebooks/Haas_Japanese_Colab_yo.ipynb)

## Àwọn Ẹ̀yà Rẹ̀

- **Ọ̀fẹ́:** Ó ń ṣiṣẹ́ lórí GPU runtime ọ̀fẹ́ ti Google Colab.
- **ASR Èdè Jàpáànù:** Ó ń lo [`third-intelligence/Haas-ja-v1.5`](https://huggingface.co/third-intelligence/Haas-ja-v1.5) (~0.63B parameters) pẹ̀lú agbára tó dára jù lọ láti koju ariwo àti àmì ìdánudúró.
- **Àwọn àṣà ìjáde:** Yí padà láàárín `intended` (àkọ́kọ́) àti `verbatim`.
- **Ipò ìfojúsùn:** Fi àwòkọ ohùn 0.5–60 s ti olùsọ̀rọ̀ kan sí i láti dojú kọ ọ́ nígbà tí ohùn bá papọ̀.
- **Àkójọ ọ̀rọ̀ àdáni:** Mú àwọn orúkọ àti ọ̀rọ̀ ìmọ̀-ẹ̀rọ lágbára pẹ̀lú àwọn ọ̀nà kíkà àṣàyàn.
- **Ẹ̀rọ kíákíá àṣàyàn:** `USE_FAST_ENGINE` jẹ́ `False` ní ìbẹ̀rẹ̀; tan án fún iṣẹ́ gígùn tàbí púpọ̀ (~ìṣẹ́jú 2 àkójọ àkọ́kọ́ lórí Colab T4).
- **Àmì àkókò àti àkọlé ìsàlẹ̀:** `subtitle` ń ṣẹ̀dá SRT pẹ̀lú ààlà àkókò ìṣirò ti àwọn apá; `none` ń pa àkókò.
- **Àwọn fáìlì gígùn:** Ó tún ń ṣiṣẹ́ lórí àwọn fáìlì ohùn àti fídíò gígùn.
- **Àtìlẹ́yìn Google Drive:** Gbé sókè tààrà tàbí kà láti Google Drive; a lè fi ZIP pamọ́ sórí Drive.
- **Ọ̀pọ̀lọpọ̀ ìjáde:** TXT, Markdown, JSON, CSV, XLSX, SRT, manifest àti ZIP.

## Bó ṣe ń ṣiṣẹ́

1. Yan `INPUT_MODE` ní **1. Settings** kí o sì ṣàtúnṣe àwọn ètò mìíràn bí ó bá pọndandan.
2. Yan **Runtime → Run all**.
3. Pẹ̀lú `INPUT_MODE = "upload"`, yan àwọn fáìlì ní **2. File selection / Google Drive mount**.
4. ZIP ìjáde yóò wọlé fúnra rẹ̀ lẹ́yìn ìṣiṣẹ́.

## Àṣà ìjáde, ipò ìfojúsùn àti àkójọ ọ̀rọ̀ àdáni

- `OUTPUT_STYLE`: `intended` (àkọ́kọ́) ń fúnni ní ọ̀rọ̀ mímọ́; `verbatim` ń kọ ọ̀rọ̀ kọ̀ọ̀kan bí a ṣe sọ ọ́.
- `USE_FAST_ENGINE`: nígbà tí ó bá jẹ́ `True`, ó ń tan `haas_asr.fast.accelerate(model)` (`False` ní ìbẹ̀rẹ̀).
- `ENABLE_FOCUS_MODE` / `FOCUS_SPEAKER_PATH`: fi sílẹ̀ ní òfo láti gbé 0.5–60 s sókè ní apá 2 tàbí kọ ọ̀nà MyDrive (tàbí kíkún).
- `CUSTOM_VOCABULARY`: tẹ `Term=reading1,reading2; Term2=reading` (kíkà máa ń wà ní kana; `=reading` jẹ́ àṣàyàn).

## Àwọn ipò àmì àkókò

- `none`: kò sí ìsọfúnni àkókò.
- `subtitle`: SRT pẹ̀lú àkókò ìbẹ̀rẹ̀/ìparí ìṣirò ti àwọn apá (kì í ṣe lórí ọ̀rọ̀ kọ̀ọ̀kan).

## Decoder

Haas-ja-v1.5 ń lo TDT nìkan; CTC kò sí.

## Àwọn fáìlì gígùn

`CHUNK_SECONDS` ń ṣàkóso gígùn àwọn apá inú fún àwọn fáìlì gígùn. A dámọ̀ràn iye àkọ́kọ́ ní ọ̀pọ̀ ìgbà.

## UI oní-èdè púpọ̀

Módẹ́ẹ̀lì ASR fúnra rẹ̀ jẹ́ **fún èdè Jàpáànù nìkan**. Ìtumọ̀ README àti Colab UI bo **gbogbo èdè 183 tó ń ṣiṣẹ́ ti ISO 639 Set 1** (yàtọ̀ sí `sh`).

Gẹ̀ẹ́sì (`en`) ni orísun ìtumọ̀ pàtàkì. Jàpáànù (`ja`) jẹ́ ìtumọ̀ tí a ṣàyẹ̀wò tí a sì ṣe àdàkọ rẹ̀ sí `README.md`. Àwọn èdè 181 mìíràn ni a túmọ̀ láti Gẹ̀ẹ́sì.

## Àkíyèsí

- Ìwé àkọsílẹ̀ náà yóò dúró bí kò bá sí GPU.
- Ìṣiṣẹ́ àkọ́kọ́ ń gba NeMo àti módẹ́ẹ̀lì (~1.29 GB) sílẹ̀.
- Ohùn gígùn ni a ń ṣiṣẹ́ lé ní apá-apá ní inú, èyí tó lè nípa lórí ìdámọ̀ ní ààlà.

## Orísun pàtàkì àti ìṣẹ̀dá

Àwọn orísun àkọ́kọ́ tí a lè túmọ̀:

```text
source/README.en.md
notebooks/Haas_Japanese_Colab_en.ipynb
```

`locales/en.json` ni àdàkọ pàtàkì. A ń tọ́jú èdè Jàpáànù sínú `locales/ja.json`.

```bash
python scripts/sync_from_english.py
python scripts/build_languages.py
python scripts/build_notebooks.py
python scripts/build_readmes.py
python scripts/check_repository.py
```

Ìtọ́jú ìtumọ̀ yàtọ̀ sí CI déédéé.

## Ìwé-àṣẹ

Ìbùdó ìpamọ́ yìí wà lábẹ́ Ìwé-àṣẹ MIT. A kò tún pín módẹ́ẹ̀lì Third Intelligence níbí ó sì wà lábẹ́ **Apache-2.0**. Àwọn ohun ìgbẹ́kẹ̀lé mìíràn pa ìwé-àṣẹ tiwọn mọ́.
