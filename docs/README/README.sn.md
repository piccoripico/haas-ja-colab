# Haas Japanese Colab

Bhuku reGoogle Colab rekunyora audio nevhidhiyo yechiJapan ne**Haas-ja-v1.5** yeThird Intelligence.

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/piccoripico/haas-ja-colab/blob/main/notebooks/Haas_Japanese_Colab_sn.ipynb)

## Zvinhu zvirimo

- **Mahara:** Rinoshanda paGPU runtime yemahara yeGoogle Colab.
- **ASR yechiJapan:** Rinoshandisa [`third-intelligence/Haas-ja-v1.5`](https://huggingface.co/third-intelligence/Haas-ja-v1.5) (~0.63B parameters) ine simba riri nani pakurwisa ruzha nezvimiso.
- **Maitiro ekuburitsa:** Sarudza pakati pe`intended` (yakajairwa) ne`verbatim`.
- **Focus mode:** Isa chidimbu cheaudio (0.5–60 s) chemutauri mumwe chete kuti utarise paari kana manzwi asangana.
- **Duramazwi rako wega:** Simbisa mazita nemazwi ehunyanzvi nemaverengero ekusarudza.
- **Injini yekukurumidza (yekusarudza):** `USE_FAST_ENGINE` ndeye`False` pakutanga; batidza pamabasa marefu kana akawanda (~maminitsi 2 compilation yekutanga paColab T4).
- **Zviratidzo zvenguva nema-subtitle:** `subtitle` inogadzira SRT nemiganhu yezvidimbu; `none` inodzima nguva.
- **Mafaera marefu:** Rinotsigirawo mafaera marefu eaudio nevhidhiyo.
- **Tsigiro yeGoogle Drive:** Isa zvakananga kana kuverenga kubva kuGoogle Drive; ZIP inogona kuchengetwa muDrive.
- **Zvinobuda zvakawanda:** TXT, Markdown, JSON, CSV, XLSX, SRT, manifest neZIP.

## Mashandisiro

1. Sarudza `INPUT_MODE` mu**1. Settings** wobva wagadzirisa zvimwe zvigadziriso.
2. Sarudza **Runtime → Run all**.
3. Ne`INPUT_MODE = "upload"`, sarudza mafaera mu**2. File selection / Google Drive mount**.
4. ZIP richadhaunirodha rega basa rapera.

## Maitiro ekuburitsa, focus mode neduramazwi rako

- `OUTPUT_STYLE`: `intended` (yakajairwa) inopa chinyorwa chakachena; `verbatim` inonyora shoko neshoko.
- `USE_FAST_ENGINE`: kana iri `True` inobatidza `haas_asr.fast.accelerate(model)` (`False` pakutanga).
- `ENABLE_FOCUS_MODE` / `FOCUS_SPEAKER_PATH`: siya pasina chinhu kuti uise 0.5–60 s muchikamu 2, kana nyora nzira muMyDrive (kana nzira yakazara).
- `CUSTOM_VOCABULARY`: nyora `Term=reading1,reading2; Term2=reading` (maverengero anowanzova mukana; `=reading` ndeyekusarudza).

## Mhando dzezviratidzo zvenguva

- `none`: hapana ruzivo rwenguva.
- `subtitle`: SRT ine nguva dzekutanga/kupera dzezvidimbu (kwete pashoko rimwe).

## Decoder

Haas-ja-v1.5 inoshandisa TDT chete; CTC haimo.

## Mafaera marefu

`CHUNK_SECONDS` inotonga kureba kwezvidimbu mukati. Nhamba yakajairwa inokurudzirwa kazhinji.

## UI yemitauro yakawanda

Modheru yeASR pachayo **ndeyechiJapan chete**. Shanduro yeREADME neColab UI inofukidza **mitauro yose 183 inoshanda yeISO 639 Set 1** (kunze kwe`sh`).

Chirungu (`en`) ndicho chisikwa chikuru cheshanduro. ChiJapan (`ja`) ishanduro yakaongororwa uye inoiswa se`README.md`. Mimwe mitauro 181 yakashandurwa kubva kuChirungu.

## Cherechedzo

- Bhuku rinomira kana pasina GPU.
- Kutanga kwekutanga kunodhaunirodha NeMo nemodheru (~1.29 GB).
- Audio refu inoshandwa muzvidimbu mukati.

## Chisikwa chikuru nekugadzira

Zvinyorwa zvikuru zvinodudzirika:

```text
source/README.en.md
notebooks/Haas_Japanese_Colab_en.ipynb
```

`locales/en.json` ikopi yakabatana. ChiJapan chinochengetwa mu`locales/ja.json`.

```bash
python scripts/sync_from_english.py
python scripts/build_languages.py
python scripts/build_notebooks.py
python scripts/build_readmes.py
python scripts/check_repository.py
```

Kuchengetedza shanduro kwakaparadzana kubva kuCI yakajairwa.

## Rezinesi

Chitoro chino chiri pasi perezinesi reMIT. Modheru yeThird Intelligence haigoverwezve pano uye iri pasi pe**Apache-2.0**. Zvimwe zvinoenderana zvinochengeta marezinesi azvo.
