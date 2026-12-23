# Haas Japanese Colab

Notabuk Google Colab ad penön toni e biomagodi Yapänapükik me **Haas-ja-v1.5** fa Third Intelligence.

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/piccoripico/haas-ja-colab/blob/main/notebooks/Haas_Japanese_Colab_vo.ipynb)

## Kalads

- **Glatik:** Vobon su GPU-zümöp glatik fa Google Colab.
- **ASR Yapänapükik:** Gebon [`third-intelligence/Haas-ja-v1.5`](https://huggingface.co/third-intelligence/Haas-ja-v1.5) (~0.63B parametis) ko tadunam gudikum ta böset e pünam.
- **Stüls sesedama:** Votükolös bevü `intended` (städik) e `verbatim`.
- **Fokusamod:** Lükololös tonabreti (0.5–60 s) spikana bal ad fokusön su om ven vögs läsikons.
- **Vödabuk pesönik:** Stöfükolös nemis e vödis kaenavik me lilädams vilik.
- **Mufin vifika vilik:** `USE_FAST_ENGINE` binon `False` städiko; maifolös pro vobs lunik u mödiks (~minuts 2 kompilam balid su Colab T4).
- **Timamals e donatiäds:** `subtitle` jafon SRT ko mieds nilikum dilas; `none` färmükon timi.
- **Ragivs lunik:** Stüton i ragivis lunik tonik e biomagodik.
- **Stüt Google Drive:** Lödükolös stediko u lilädolös se Google Drive; ZIP kanon dakipön in Drive.
- **Sesedams mödik:** TXT, Markdown, JSON, CSV, XLSX, SRT, manifest e ZIP.

## Geb

1. Välolös `INPUT_MODE` in **1. Settings** e votükolös paramedis votik if zesüdik.
2. Välolös **Runtime → Run all**.
3. Ko `INPUT_MODE = "upload"`, välolös ragivis in **2. File selection / Google Drive mount**.
4. ZIP padonlödükon itjäfidiko pos fin.

## Stül sesedama, fokusamod e vödabuk pesönik

- `OUTPUT_STYLE`: `intended` (städik) givon vödemi kliniko; `verbatim` penon vödiko.
- `USE_FAST_ENGINE`: if `True`, maifon `haas_asr.fast.accelerate(model)` (`False` städiko).
- `ENABLE_FOCUS_MODE` / `FOCUS_SPEAKER_PATH`: lüvolös vägi ad lödükön 0.5–60 s in dil 2, u jonolös vegi in MyDrive.
- `CUSTOM_VOCABULARY`: penolös `Term=reading1,reading2; Term2=reading` (lilädams in kana; `=reading` vilik).

## Mods timamala

- `none`: nunod timik nonik.
- `subtitle`: SRT ko tims nilikum prima/fina dilas (no in nivod vöda).

## Dekodian

Haas-ja-v1.5 gebon te TDT; CTC no gebidon.

## Ragivs lunik

`CHUNK_SECONDS` kontrolon duli dilas ninik pro ragivs lunik. Völad städik pakomendon in mödikün jenets.

## Yümef pükamödik

Mod ASR it binon **te pro Yapänapük**. Tradutod README e Colab UI tegon **pükis jäfidik 183 valik in ISO 639 Set 1** (plä `sh`).

Linglänapük (`en`) binon fonät cifik tradutoda. Yapänapük (`ja`) binon tradutod perevidöl e pakopiedon as `README.md`. Püks votik 181 petradutons se Linglänapük.

## Nots

- Notabuk stopon if GPU nonik gebidon.
- Jon balid donlödükon NeMo e modi (~1.29 GB).
- Ton lunik pavobon in dils ninik.

## Fonät cifik e jafam

Fons kanonik tradutovik:

```text
source/README.en.md
notebooks/Haas_Japanese_Colab_en.ipynb
```

`locales/en.json` binon kopied cifik. Yapänapük dakipon in `locales/ja.json`.

```bash
python scripts/sync_from_english.py
python scripts/build_languages.py
python scripts/build_notebooks.py
python scripts/build_readmes.py
python scripts/check_repository.py
```

Kud tradutodas pateilon de CI kösömik.

## Däl

Ragivöp at binon lä däl MIT. Mod fa Third Intelligence no padistribüton dönu is e binon lä däl **Apache-2.0**. Dependots votik dakipons dälis okik.
