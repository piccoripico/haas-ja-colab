# Haas Japanese Colab

Google Colab-anteckningsbok för transkribering av japanskt ljud och video med **Haas-ja-v1.5** från Third Intelligence.

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/piccoripico/haas-ja-colab/blob/main/notebooks/Haas_Japanese_Colab_sv.ipynb)

## Funktioner

- **Gratis:** Körs på Google Colabs kostnadsfria GPU-körtidsmiljö.
- **Japansk ASR:** Använder [`third-intelligence/Haas-ja-v1.5`](https://huggingface.co/third-intelligence/Haas-ja-v1.5) (~0.63B parametrar) med förbättrad brusresistens och interpunktion.
- **Utdatastilar:** Växla mellan `intended` (standard) och `verbatim`.
- **Fokusläge:** Ange ett referensklipp (0.5–60 s) av en talare för att fokusera på personen när röster överlappar.
- **Anpassad ordlista:** Förstärk namn och facktermer med valfria läsningar.
- **Valfri snabb motor:** `USE_FAST_ENGINE` är `False` som standard; aktivera för långa eller batchkörningar (~2 minuters första kompilering på Colab T4).
- **Tidsstämplar och undertexter:** `subtitle` genererar SRT med ungefärliga segmentgränser; `none` inaktiverar tidsangivelser.
- **Långa filer:** Stöder även långa ljud- och videofiler.
- **Google Drive-stöd:** Ladda upp direkt eller läs från Google Drive; utdata-ZIP kan sparas på Drive.
- **Flera utdataformat:** TXT, Markdown, JSON, CSV, XLSX, SRT, manifest och ZIP.

## Användning

1. Välj `INPUT_MODE` i **1. Settings** och justera övriga inställningar vid behov.
2. Välj **Runtime → Run all**.
3. Med `INPUT_MODE = "upload"`, välj filer i **2. File selection / Google Drive mount**.
4. Utdata-ZIP laddas ned automatiskt när bearbetningen är klar.

## Utdatastil, fokusläge och anpassad ordlista

- `OUTPUT_STYLE`: `intended` (standard) ger ren text utan utfyllnadsord; `verbatim` transkriberar ordagrant.
- `USE_FAST_ENGINE`: aktiverar `haas_asr.fast.accelerate(model)` när `True` (`False` som standard).
- `ENABLE_FOCUS_MODE` / `FOCUS_SPEAKER_PATH`: lämna tomt för att ladda upp 0.5–60 s i avsnitt 2, eller ange en sökväg under MyDrive (eller absolut sökväg).
- `CUSTOM_VOCABULARY`: ange `Term=reading1,reading2; Term2=reading` (läsningar vanligen i kana; `=reading` är valfritt).

## Tidsstämpellägen

- `none`: ingen tidsinformation.
- `subtitle`: SRT med ungefärliga start-/sluttider för ljudsegment (inte justering på ordnivå).

## Avkodare

Haas-ja-v1.5 använder endast TDT; CTC är inte tillgängligt.

## Långa filer

`CHUNK_SECONDS` styr längden på interna segment för långa filer. Standardvärdet rekommenderas i de flesta fall.

## Lokaliserat gränssnitt

Själva ASR-modellen är **endast för japanska**. Lokaliseringen av README och Colab-gränssnittet omfattar alla **183 aktiva språk i ISO 639 Set 1** (exklusive föråldrade `sh`).

Engelska (`en`) är den kanoniska översättningskällan. Japanska (`ja`) är en granskad översättning och kopieras som huvudfilen `README.md`. De övriga 181 språken är översatta från engelska.

## Anteckningar

- Anteckningsboken stoppar om ingen GPU är tillgänglig.
- Första körningen laddar ned NeMo och modellen (~1.29 GB).
- Långt ljud bearbetas i interna segment, vilket kan påverka igenkänningen vid gränserna.

## Kanonisk källa och generering

Kanoniska översättningsbara källor:

```text
source/README.en.md
notebooks/Haas_Japanese_Colab_en.ipynb
```

`locales/en.json` är den synkroniserade kanoniska kopian. Japanska underhålls i `locales/ja.json`.

```bash
python scripts/sync_from_english.py
python scripts/build_languages.py
python scripts/build_notebooks.py
python scripts/build_readmes.py
python scripts/check_repository.py
```

Underhåll av översättningar är åtskilt från vanlig CI.

## Licens

Det här arkivet är licensierat under MIT-licensen. Modellen från Third Intelligence återdistribueras inte här och regleras av **Apache-2.0**. Tredjepartsberoenden behåller sina egna licenser.
