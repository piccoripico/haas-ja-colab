# Haas Japanese Colab

Kayero Google Colab por transskribar Japoniana audio e video per **Haas-ja-v1.5** da Third Intelligence.

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/piccoripico/haas-ja-colab/blob/main/notebooks/Haas_Japanese_Colab_io.ipynb)

## Qualesi

- **Gratuita:** Funcionas sur la gratuita GPU-medio di Google Colab.
- **Japoniana ASR:** Uzas [`third-intelligence/Haas-ja-v1.5`](https://huggingface.co/third-intelligence/Haas-ja-v1.5) (~0.63B parametri) kun plibonigita rezisto a bruiso e interpunkto.
- **Stili di rezulto:** Alternez inter `intended` (defolto) e `verbatim`.
- **Fokus-modo:** Provizez refero-klipo (0.5–60 s) di un parolanto por fokalizar sur ilu kande voci intermixesas.
- **Propra vortaro:** Fortigez nomi e teknikala termini per opcionala lekturi.
- **Opcionala rapida motoro:** `USE_FAST_ENGINE` esas `False` per defolto; aktivez por longa o granda exekuti (~2 minuti por unesma kompilado sur Colab T4).
- **Tempo-marki e subtituli:** `subtitle` generas SRT kun aproximita segment-limiti; `none` desaktivas tempo.
- **Longa dosieri:** Traktas anke longa audio- e video-dosieri.
- **Suporto di Google Drive:** Adkargez direte o lektez de Google Drive; la rezulto-ZIP povas konservesar en Drive.
- **Plura rezulti:** TXT, Markdown, JSON, CSV, XLSX, SRT, manifest e ZIP.

## Uzado

1. Selektez `INPUT_MODE` en **1. Settings** ed ajustez altra parametrii se necesa.
2. Selektez **Runtime → Run all**.
3. Kun `INPUT_MODE = "upload"`, selektez dosieri en **2. File selection / Google Drive mount**.
4. La rezulto-ZIP deskargesas automatike pos la traktado.

## Stilo di rezulto, fokus-modo e propra vortaro

- `OUTPUT_STYLE`: `intended` (defolto) produktas pura texto sen plenigo-vorti; `verbatim` transskribas lauvorte.
- `USE_FAST_ENGINE`: aktivas `haas_asr.fast.accelerate(model)` kande `True` (`False` per defolto).
- `ENABLE_FOCUS_MODE` / `FOCUS_SPEAKER_PATH`: lasez vakua por adkargar 0.5–60 s en seciono 2 o indikez voyo sub MyDrive (o absoluta voyo).
- `CUSTOM_VOCABULARY`: enirez `Term=reading1,reading2; Term2=reading` (lekturi ordinare en kana; `=reading` esas opcionala).

## Modi di tempo-marki

- `none`: nula tempo-informo.
- `subtitle`: SRT kun aproximita komenco-/fino-tempi di segmenti (ne vorto-nivela aliniuro).

## Dekodilo

Haas-ja-v1.5 uzas nur TDT; CTC ne esas disponebla.

## Longa dosieri

`CHUNK_SECONDS` kontrolas la duro di interna segmenti por longa dosieri. La defolto-valoro rekomendesas en la maxim multa kazi.

## Lokalizita interfaco

La ASR-modelo ipsa esas **nur por Japoniana**. Lokalizado di README e Colab UI kovras omna **183 aktiva lingui di ISO 639 Set 1** (exkluzante `sh`).

Angliana (`en`) esas la kanonika traduko-fonto. Japoniana (`ja`) esas revizita traduko e kopiesas kom `README.md`. La altra 181 lingui tradukesas del Angliana.

## Noti

- La kayero haltas se nula GPU esas disponebla.
- La unesma exekuto deskargas NeMo e la modelo (~1.29 GB).
- Longa audio traktesas en interna segmenti, quo povas influar rikono ye limiti.

## Kanonika fonto e generado

Kanonika tradukebla fonti:

```text
source/README.en.md
notebooks/Haas_Japanese_Colab_en.ipynb
```

`locales/en.json` esas la sinkronizita kanonika kopio. Japoniana mantenesas en `locales/ja.json`.

```bash
python scripts/sync_from_english.py
python scripts/build_languages.py
python scripts/build_notebooks.py
python scripts/build_readmes.py
python scripts/check_repository.py
```

Manteno di traduki esas separata del ordinara CI.

## Licenco

Ica depozeyo esas sub la licenco MIT. La modelo di Third Intelligence ne esas ridistributa hike ed esas sub **Apache-2.0**. Dependantaji di tria parti konservas sua propra licencii.
