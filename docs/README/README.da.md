# Haas Japanese Colab

Google Colab-notesbog til transskription af japansk lyd og video med **Haas-ja-v1.5** fra Third Intelligence.

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/piccoripico/haas-ja-colab/blob/main/notebooks/Haas_Japanese_Colab_da.ipynb)

## Funktioner

- **Gratis:** Kører på Google Colabs gratis GPU-runtime.
- **Japansk ASR:** Bruger [`third-intelligence/Haas-ja-v1.5`](https://huggingface.co/third-intelligence/Haas-ja-v1.5) (~0.63B parametre) med forbedret støjrobusthed og tegnsætning.
- **Outputstile:** Skift mellem `intended` (standard) og `verbatim`.
- **Fokustilstand:** Angiv et referenceklip på 0.5–60 s af én taler for at fokusere på denne ved overlappende stemmer.
- **Brugerdefineret ordforråd:** Styrk navne og fagudtryk med valgfrie læsemåder.
- **Valgfri hurtig motor:** `USE_FAST_ENGINE` er `False` som standard; aktivér til lange eller batch-kørsler (~2 minutter til første kompilering på Colab T4).
- **Tidsstempler og undertekster:** `subtitle` genererer SRT med omtrentlige segmentgrænser; `none` deaktiverer tid.
- **Lange filer:** Behandler også lange lyd- og videofiler.
- **Google Drive-understøttelse:** Upload direkte eller læs fra Google Drive; output-ZIP kan gemmes på Drive.
- **Flere formater:** TXT, Markdown, JSON, CSV, XLSX, SRT, manifest og ZIP.

## Brug

1. Vælg `INPUT_MODE` i **1. Settings** og tilpas øvrige indstillinger efter behov.
2. Vælg **Runtime → Run all**.
3. Med `INPUT_MODE = "upload"`, vælg filer i **2. File selection / Google Drive mount**.
4. Output-ZIP downloades automatisk efter behandlingen.

## Outputstil, fokustilstand og brugerdefineret ordforråd

- `OUTPUT_STYLE`: `intended` (standard) giver ren tekst uden fyldord; `verbatim` transskriberer ordret.
- `USE_FAST_ENGINE`: aktiverer `haas_asr.fast.accelerate(model)` ved `True` (`False` som standard).
- `ENABLE_FOCUS_MODE` / `FOCUS_SPEAKER_PATH`: lad `FOCUS_SPEAKER_PATH` være tom for upload af 0.5–60 s klip i sektion 2, eller angiv en sti under MyDrive (eller en absolut sti).
- `CUSTOM_VOCABULARY`: angiv `Term=reading1,reading2; Term2=reading` (læsemåder typisk i kana; `=reading` kan udelades).

## Tidsstempeltilstande

- `none`: ingen tidsinformation.
- `subtitle`: SRT med omtrentlige start-/sluttider for segmenter (ikke ordniveau-justering).

## Dekoder

Haas-ja-v1.5 bruger kun TDT; CTC er ikke tilgængelig.

## Lange filer

`CHUNK_SECONDS` styrer længden af interne segmenter for lange filer. Standardværdien anbefales i de fleste tilfælde.

## Lokaliseret brugergrænseflade

Selve ASR-modellen er **kun til japansk**. Lokalisering af README og Colab-UI dækker alle **183 aktive ISO 639 Set 1-sprog** (forældet `sh` undtaget).

Engelsk (`en`) er den kanoniske oversættelseskilde. Japansk (`ja`) er en gennemgået oversættelse og kopieres som standard `README.md`. De øvrige 181 sprog er oversat fra engelsk.

## Bemærkninger

- Notesbogen stopper, hvis der ikke er nogen GPU tilgængelig.
- Første kørsel downloader NeMo og modellen (~1.29 GB).
- Lang lyd behandles i interne segmenter, hvilket kan påvirke genkendelsen ved grænserne.

## Kanonisk kilde og generering

Kanoniske oversættelige kilder:

```text
source/README.en.md
notebooks/Haas_Japanese_Colab_en.ipynb
```

`locales/en.json` er det synkroniserede kanoniske øjebliksbillede. Japansk vedligeholdes i `locales/ja.json`.

```bash
python scripts/sync_from_english.py
python scripts/build_languages.py
python scripts/build_notebooks.py
python scripts/build_readmes.py
python scripts/check_repository.py
```

Oversættelsesvedligeholdelse er adskilt fra almindelig CI.

## Licens

Dette repository er licenseret under MIT-licensen. Modellen fra Third Intelligence videredistribueres ikke her og er underlagt **Apache-2.0**. Tredjepartsafhængigheder beholder deres egne licenser.
