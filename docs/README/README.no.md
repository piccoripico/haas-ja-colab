# Haas Japanese Colab

Google Colab-notatbok for transkribering av japansk lyd og video med **Haas-ja-v1.5** fra Third Intelligence.

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/piccoripico/haas-ja-colab/blob/main/notebooks/Haas_Japanese_Colab_no.ipynb)

## Funksjoner

- **Gratis:** Kjører på Google Colabs gratis GPU-kjøretidsmiljø.
- **Japansk ASR:** Bruker [`third-intelligence/Haas-ja-v1.5`](https://huggingface.co/third-intelligence/Haas-ja-v1.5) (~0.63B parametere) med forbedret støyresistens og tegnsetting.
- **Utdatastiler:** Bytt mellom `intended` (standard) og `verbatim`.
- **Fokusmodus:** Oppgi et referanseklipp (0.5–60 s) av én taler for å fokusere på vedkommende når stemmer overlapper.
- **Egendefinert ordliste:** Styrk navn og faguttrykk med valgfrie lesemåter.
- **Valgfri rask motor:** `USE_FAST_ENGINE` er `False` som standard; aktiver for lange eller batchkjøringer (~2 minutter første kompilering på Colab T4).
- **Tidsstempler og undertekster:** `subtitle` genererer SRT med omtrentlige segmentgrenser; `none` deaktiverer tidsmerking.
- **Behandling av lange filer:** Støtter også lange lyd- og videofiler.
- **Google Drive-støtte:** Last opp direkte eller les fra Google Drive; utdata-ZIP kan lagres i Drive.
- **Flere utdata:** TXT, Markdown, JSON, CSV, XLSX, SRT, manifest og ZIP.

## Bruk

1. Velg `INPUT_MODE` i **1. Settings** og juster andre innstillinger ved behov.
2. Velg **Runtime → Run all**.
3. Med `INPUT_MODE = "upload"`, velg filer i **2. File selection / Google Drive mount**.
4. Utdata-ZIP lastes ned automatisk etter fullført behandling.

## Utdatastil, fokusmodus og egendefinert ordliste

- `OUTPUT_STYLE`: `intended` (standard) gir ren tekst uten fyllord; `verbatim` transkriberer ordrett.
- `USE_FAST_ENGINE`: aktiverer `haas_asr.fast.accelerate(model)` når `True` (`False` som standard).
- `ENABLE_FOCUS_MODE` / `FOCUS_SPEAKER_PATH`: la stå tomt for å laste opp 0.5–60 s i del 2, eller angi sti under MyDrive (eller absolutt sti).
- `CUSTOM_VOCABULARY`: skriv inn `Term=reading1,reading2; Term2=reading` (lesemåter vanligvis i kana; `=reading` er valgfritt).

## Tidsstempelmoduser

- `none`: ingen tidsinformasjon.
- `subtitle`: SRT med omtrentlige start-/sluttider for lydsegmenter (ikke justering på ordnivå).

## Dekoder

Haas-ja-v1.5 bruker kun TDT; CTC er ikke tilgjengelig.

## Lange filer

`CHUNK_SECONDS` styrer varigheten på interne segmenter for lange filer. Standardverdien anbefales i de fleste tilfeller.

## Lokalisert brukergrensesnitt

Selve ASR-modellen er **kun for japansk**. Lokaliseringen av README og Colab-grensesnittet dekker alle **183 aktive språk i ISO 639 Set 1** (uten utgåtte `sh`).

Engelsk (`en`) er den kanoniske oversettelseskilden. Japansk (`ja`) er en gjennomgått oversettelse og kopieres som hovedfilen `README.md`. De øvrige 181 språkene er oversatt fra engelsk.

## Merknader

- Notatboken stopper hvis ingen GPU er tilgjengelig.
- Første kjøring laster ned NeMo og modellen (~1.29 GB).
- Lang lyd behandles i interne segmenter, noe som kan påvirke gjenkjenningen ved grensene.

## Kanonisk kilde og generering

Kanoniske oversettbare kilder:

```text
source/README.en.md
notebooks/Haas_Japanese_Colab_en.ipynb
```

`locales/en.json` er det synkroniserte kanoniske øyeblikksbildet. Japansk vedlikeholdes i `locales/ja.json`.

```bash
python scripts/sync_from_english.py
python scripts/build_languages.py
python scripts/build_notebooks.py
python scripts/build_readmes.py
python scripts/check_repository.py
```

Vedlikehold av oversettelser er atskilt fra vanlig CI.

## Lisens

Dette depotet er lisensiert under MIT-lisensen. Modellen fra Third Intelligence redistribueres ikke her og omfattes av **Apache-2.0**. Tredjepartsavhengigheter beholder sine egne lisenser.
