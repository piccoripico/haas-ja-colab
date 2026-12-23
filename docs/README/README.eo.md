# Haas Japanese Colab

Google Colab kajerlibro por transskribi japanajn aŭdajn kaj videajn dosierojn per **Haas-ja-v1.5** de Third Intelligence.

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/piccoripico/haas-ja-colab/blob/main/notebooks/Haas_Japanese_Colab_eo.ipynb)

## Trajtoj

- **Senpaga:** Ruliĝas en la senpaga GPU-medio de Google Colab.
- **Japana ASR:** Uzas [`third-intelligence/Haas-ja-v1.5`](https://huggingface.co/third-intelligence/Haas-ja-v1.5) (~0.63B parametroj) kun plibonigita rezisto al bruo kaj interpunkcio.
- **Eligaj stiloj:** Ŝanĝu inter `intended` (defaŭlta) kaj `verbatim`.
- **Fokusa reĝimo:** Provizu referencan aŭdion (0.5–60 s) de unu parolanto por enfokusigi la transskribon kiam voĉoj interkovriĝas.
- **Propra vortaro:** Plifortigu nomojn kaj fakterminojn per laŭvolaj legmanieroj.
- **Laŭvola rapida motoro:** `USE_FAST_ENGINE` estas `False` defaŭlte; ŝaltu por longaj aŭ amasaj ruloj (~2 minutoj por unua kompilado sur Colab T4).
- **Tempomarkoj kaj subtekstoj:** `subtitle` generas SRT kun proksimumaj segmentlimoj; `none` malŝaltas tempon.
- **Longaj dosieroj:** Subtenas ankaŭ longajn aŭdajn kaj videajn dosierojn.
- **Google Drive subteno:** Alŝutu rekte aŭ legu el Google Drive; la eliga ZIP povas esti konservita en Drive.
- **Pluraj eligoj:** TXT, Markdown, JSON, CSV, XLSX, SRT, manifest kaj ZIP.

## Uzado

1. Elektu `INPUT_MODE` en **1. Settings** kaj agordu aliajn opciojn se necese.
2. Elektu **Runtime → Run all**.
3. Kun `INPUT_MODE = "upload"`, elektu dosierojn en **2. File selection / Google Drive mount**.
4. La eliga ZIP elŝutiĝas aŭtomate post la prilaborado.

## Eliga stilo, fokusa reĝimo kaj propra vortaro

- `OUTPUT_STYLE`: `intended` (defaŭlta) produktas puran tekston sen plenigaĵoj; `verbatim` transskribas ĉion laŭvorte.
- `USE_FAST_ENGINE`: ŝaltas `haas_asr.fast.accelerate(model)` kiam `True` (`False` defaŭlte).
- `ENABLE_FOCUS_MODE` / `FOCUS_SPEAKER_PATH`: lasu malplena por alŝuti 0.5–60 s registraĵon en sekcio 2 aŭ indiku vojon en MyDrive (aŭ absolutan vojon).
- `CUSTOM_VOCABULARY`: enigu `Term=reading1,reading2; Term2=reading` (legmanieroj kutime en kanao; `=reading` estas laŭvola).

## Tempomarkaj reĝimoj

- `none`: neniu tempoinformo.
- `subtitle`: SRT kun proksimumaj komencaj/finaj tempoj de aŭdosegmentoj (ne vortnivela vicigo).

## Malkodilo

Haas-ja-v1.5 uzas nur TDT; CTC ne disponeblas.

## Longaj dosieroj

`CHUNK_SECONDS` regas la daŭron de internaj segmentoj por longaj dosieroj. La defaŭlta valoro estas rekomendata en plej multaj kazoj.

## Tradukita uzantinterfaco

La ASR-modelo mem estas **nur por la japana**. La tradukado de README kaj Colab-interfaco kovras ĉiujn **183 aktivajn lingvojn de ISO 639 Set 1** (ekskludante malnovan `sh`).

La angla (`en`) estas la kanonika tradukfonto. La japana (`ja`) estas reviziita traduko kaj kopiiĝas kiel ĉefa `README.md`. La ceteraj 181 lingvoj estas tradukitaj el la angla.

## Notoj

- La kajerlibro haltas se GPU ne disponeblas.
- La unua rulo elŝutas NeMo kaj la modelon (~1.29 GB).
- Longa aŭdio estas prilaborata en internaj segmentoj, kio povas influi rekonadon ĉe limoj.

## Kanonika fonto kaj generado

Kanonaj tradukeblaj fontoj:

```text
source/README.en.md
notebooks/Haas_Japanese_Colab_en.ipynb
```

`locales/en.json` estas la sinkronigita kanonika kopio. La japana estas prizorgata en `locales/ja.json`.

```bash
python scripts/sync_from_english.py
python scripts/build_languages.py
python scripts/build_notebooks.py
python scripts/build_readmes.py
python scripts/check_repository.py
```

Prizorgado de tradukoj estas aparta de kutima CI.

## Licenco

Ĉi tiu deponejo estas sub la permesilo MIT. La modelo de Third Intelligence ne estas redistribuata ĉi tie kaj estas sub **Apache-2.0**. Dependecoj de triaj partioj konservas siajn proprajn permesilojn.
