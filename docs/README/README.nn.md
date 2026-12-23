# Haas Japanese Colab

Google Colab-notatbok for transkribering av japansk lyd og video med **Haas-ja-v1.5** frå Third Intelligence.

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/piccoripico/haas-ja-colab/blob/main/notebooks/Haas_Japanese_Colab_nn.ipynb)

## Funksjonar

- **Gratis:** Køyrer på Google Colab sitt gratis GPU-køyremiljø.
- **Japansk ASR:** Bruker [`third-intelligence/Haas-ja-v1.5`](https://huggingface.co/third-intelligence/Haas-ja-v1.5) (~0.63B parametrar) med betre støytoleranse og teiknsetjing.
- **Utdatastilar:** Byt mellom `intended` (standard) og `verbatim`.
- **Fokusmodus:** Oppgje eit referanseklipp (0.5–60 s) av éin talar for å fokusere på vedkomande når stemmer overlappar.
- **Eigendefinert ordliste:** Styrk namn og faguttrykk med valfrie lesemåtar.
- **Valfri rask motor:** `USE_FAST_ENGINE` er `False` som standard; aktiver for lange eller bunkekøyringar (~2 minutt første kompilering på Colab T4).
- **Tidsstempel og undertekstar:** `subtitle` genererer SRT med omtrentlege segmentgrenser; `none` slår av tidsmerking.
- **Handsaming av lange filer:** Støttar òg lange lyd- og videofiler.
- **Google Drive-støtte:** Last opp direkte eller les frå Google Drive; utdata-ZIP kan lagrast i Drive.
- **Fleire utdata:** TXT, Markdown, JSON, CSV, XLSX, SRT, manifest og ZIP.

## Bruk

1. Vel `INPUT_MODE` i **1. Settings** og juster andre innstillingar ved behov.
2. Vel **Runtime → Run all**.
3. Med `INPUT_MODE = "upload"`, vel filer i **2. File selection / Google Drive mount**.
4. Utdata-ZIP blir lasta ned automatisk etter fullført handsaming.

## Utdatastil, fokusmodus og eigendefinert ordliste

- `OUTPUT_STYLE`: `intended` (standard) gjev rein tekst utan fyllord; `verbatim` transkriberer ordrett.
- `USE_FAST_ENGINE`: aktiverer `haas_asr.fast.accelerate(model)` når `True` (`False` som standard).
- `ENABLE_FOCUS_MODE` / `FOCUS_SPEAKER_PATH`: lat stå tomt for å laste opp 0.5–60 s i del 2, eller oppgje stig under MyDrive (eller absolutt stig).
- `CUSTOM_VOCABULARY`: skriv inn `Term=reading1,reading2; Term2=reading` (lesemåtar vanlegvis i kana; `=reading` er valfritt).

## Tidsstempelmodusar

- `none`: inga tidsinformasjon.
- `subtitle`: SRT med omtrentlege start-/sluttider for lydsegment (ikkje ordnivåjustering).

## Dekodar

Haas-ja-v1.5 bruker berre TDT; CTC er ikkje tilgjengeleg.

## Lange filer

`CHUNK_SECONDS` styrer lengda på interne segment for lange filer. Standardverdien er tilrådd i dei fleste tilfelle.

## Lokalisert brukargrensesnitt

Sjølve ASR-modellen er **berre for japansk**. Lokaliseringa av README og Colab-grensesnittet dekkjer alle **183 aktive språk i ISO 639 Set 1** (utan utgåtte `sh`).

Engelsk (`en`) er den kanoniske omsetjingskjelda. Japansk (`ja`) er ei gjennomgått omsetjing og blir kopiert som hovudfila `README.md`. Dei andre 181 språka er omsette frå engelsk.

## Merknader

- Notatboka stoppar dersom ingen GPU er tilgjengeleg.
- Første køyring lastar ned NeMo og modellen (~1.29 GB).
- Lang lyd blir handsama i interne segment, noko som kan påverke gjenkjenninga ved grensene.

## Kanonisk kjelde og generering

Kanoniske omsetjelege kjelder:

```text
source/README.en.md
notebooks/Haas_Japanese_Colab_en.ipynb
```

`locales/en.json` er det synkroniserte kanoniske augeblikksbiletet. Japansk blir halde ved like i `locales/ja.json`.

```bash
python scripts/sync_from_english.py
python scripts/build_languages.py
python scripts/build_notebooks.py
python scripts/build_readmes.py
python scripts/check_repository.py
```

Vedlikehald av omsetjingar er skilt frå vanleg CI.

## Lisens

Dette arkivet er lisensiert under MIT-lisensen. Modellen frå Third Intelligence blir ikkje redistribuert her og er underlagd **Apache-2.0**. Tredjepartsavhengigheiter held på eigne lisensar.
