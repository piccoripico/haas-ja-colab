# Haas Japanese Colab

Google Colab-notaboek om Japannese oudio en video met Third Intelligence **Haas-ja-v1.5** te transkribeer.

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/piccoripico/haas-ja-colab/blob/main/notebooks/Haas_Japanese_Colab_af.ipynb)

## Kenmerke

- **Gratis:** Loop op Google Colab se gratis GPU-looptyd.
- **Japannese ASR:** Gebruik [`third-intelligence/Haas-ja-v1.5`](https://huggingface.co/third-intelligence/Haas-ja-v1.5), 'n model van ongeveer 0.63B parameters met verbeterde geraasweerstand en leestekens.
- **Afvoerstyle:** Wissel tussen `intended` (verstek, verwyder vulwoorde en herbeginnings) en `verbatim` (soos gepraat).
- **Fokusmodus:** Verskaf opsioneel 'n 0.5–60 s verwysingsgreep van een spreker om op daardie spreker te fokus wanneer stemme oorvleuel.
- **Pasgemaakte woordeskat:** Versterk name en tegniese terme met opsionele lesings.
- **Opsionele vinnige afleidingsenjin:** `USE_FAST_ENGINE` is standaard `False`; aktiveer vir lang of groepslopies (eerste kompilasie neem ongeveer 2 minute op Colab T4).
- **Tydstempels en onderskrifte:** `subtitle` skep SRT met benaderde segmentgrenstydstempels; `none` deaktiveer tydsberekening. Inheemse woord-/karaktertydstempels is nie beskikbaar nie.
- **Langlêerverwerking:** Lang oudio- en videolêers kan ook verwerk word.
- **Google Drive-ondersteuning:** Laai lêers direk op of lees dit vanaf Google Drive; die afvoer-ZIP kan opsioneel in Drive gestoor word.
- **Veelvuldige afvoer:** TXT, Markdown, JSON, CSV, XLSX, SRT, manifest en ZIP.

## Gebruik

1. Kies `INPUT_MODE` in **1. Settings** en pas ander instellings aan indien nodig.
2. Kies **Runtime → Run all**.
3. Met `INPUT_MODE = "upload"`, kies lêers in **2. File selection / Google Drive mount**.
4. Die afvoer-ZIP word outomaties afgelaai nadat verwerking voltooi is.

## Afvoerstyl, fokusmodus en pasgemaakte woordeskat

- `OUTPUT_STYLE`: `intended` (verstek) lewer skoon teks sonder vulwoorde of herbeginnings; `verbatim` transkribeer alles soos gepraat.
- `USE_FAST_ENGINE`: aktiveer `haas_asr.fast.accelerate(model)` wanneer `True` (verstek `False`).
- `ENABLE_FOCUS_MODE` / `FOCUS_SPEAKER_PATH`: laat `FOCUS_SPEAKER_PATH` leeg om 'n 0.5–60 s verwysingsgreep in afdeling 2 op te laai, of verskaf 'n pad onder MyDrive (of 'n absolute pad).
- `CUSTOM_VOCABULARY`: voer `Term=reading1,reading2; Term2=reading` in (lesings is gewoonlik in kana; `=reading` mag weggelaat word).

## Tydstempelmodusse

- `none`: geen tydsinligting nie.
- `subtitle`: SRT met benaderde oudiosegment begin-/eindtye (nie woordvlak-belyning nie).

## Dekodeerder

Haas-ja-v1.5 gebruik slegs TDT; CTC is nie beskikbaar nie.

## Lang lêers

`CHUNK_SECONDS` bepaal die interne segmentduur vir lang lêers. Groter waardes verminder grense en behou meer konteks, maar maak elke afleiding swaarder en kan GPU-geheuegebruik verhoog. Kleiner waardes maak elke afleiding ligter maar skep meer grense. Die verstekwaarde word in die meeste gevalle aanbeveel.

## Gelokaliseerde gebruikerskoppelvlak

Die ASR-model self is **slegs Japanees**. README- en Colab-koppelvlaklokalisering dek al **183 aktiewe ISO 639 Set 1-tale** (verouderde `sh` uitgesluit).

Engels (`en`) is die kanonieke vertaalbron. Japanees (`ja`) is 'n hersiene vertaling en word na die hoofmap gekopieer as die verstek `README.md`. Die hoof-Japannese README word **nie** as vertaalbron gebruik nie. Die ander 181 tale word vanaf Engels vertaal.

## Notas

- Die notaboek stop voor transkripsie indien geen GPU beskikbaar is nie.
- Verwerkingstyd hang af van invoerlengte, instellings en die GPU wat deur Colab toegeken word. Die eerste lopie laai ook NeMo en die model van ongeveer 1.29 GB af.
- Lang oudio word in interne segmente verwerk, dus kan herkenning rondom segmentgrense beïnvloed word.

## Kanonieke bron en generering

Kanonieke vertaalbare bronne:

```text
source/README.en.md
notebooks/Haas_Japanese_Colab_en.ipynb
```

`locales/en.json` is die gesinchroniseerde kanonieke momentopname. Japanees word as 'n hersiene vertaling in `locales/ja.json` onderhou, en sy README-momentopname word na `README.md` gekopieer.

```bash
python scripts/sync_from_english.py
python scripts/build_languages.py
python scripts/build_notebooks.py
python scripts/build_readmes.py
python scripts/check_repository.py
```

Vertaalonderhoud is geskei van gewone CI. Gewone gebruikers en CI benodig geen vertaalbewyse nie.

## Lisensie

Hierdie bewaarplek is onder die MIT-lisensie gelisensieer. Die Third Intelligence-model word nie hier herversprei nie en val onder **Apache-2.0**. Derdeparty-afhanklikhede behou hul eie lisensies.
