# Haas Japanese Colab

Third Intelligence **Haas-ja-v1.5** modeli bilen ýapon dilindäki audio we wideony transkripsiýa etmek üçin Google Colab depderi.

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/piccoripico/haas-ja-colab/blob/main/notebooks/Haas_Japanese_Colab_tk.ipynb)

## Aýratynlyklar

- **Mugt:** Google Colab-yň mugt GPU gurşawynda işleýär.
- **Ýapon ASR:** Galmagala durnuklylygy we dyngy belgileri gowulandyrylan [`third-intelligence/Haas-ja-v1.5`](https://huggingface.co/third-intelligence/Haas-ja-v1.5) (~0.63B parametr) ulanýar.
- **Çykyş stilleri:** `intended` (başlangyç) we `verbatim` arasynda geçiň.
- **Fokus tertibi:** Sesler gatyşanda bir gürleýjä üns bermek üçin 0.5–60 sek nusga klip beriň.
- **Ýörite sözlük:** Atlary we tehniki adalgalary okalyşlary bilen güýçlendiriň.
- **Goşmaça çalt hereketlendiriji:** `USE_FAST_ENGINE` başlangyçda `False`; uzyn ýa-da köp işler üçin açyň (Colab T4-de ilkinji kompilýasiýa ~2 minut).
- **Wagt bellikleri we subtitrler:** `subtitle` bölekleriň çaklamaly çäkleri bilen SRT döredýär; `none` wagty öçürýär.
- **Uzyn faýllary işlemek:** Uzyn audio we wideo faýllaryny hem goldaýar.
- **Google Drive goldawy:** Göni ýükläň ýa-da Google Drive-dan okaň; netije ZIP Drive-da saklanyp bilner.
- **Birnäçe çykyş:** TXT, Markdown, JSON, CSV, XLSX, SRT, manifest we ZIP.

## Ulanylyşy

1. **1. Settings** bölüminde `INPUT_MODE` saýlaň we zerur bolsa beýleki sazlamalary sazlaň.
2. **Runtime → Run all** saýlaň.
3. `INPUT_MODE = "upload"` bilen **2. File selection / Google Drive mount** bölüminde faýllary saýlaň.
4. Iş tamamlanandan soň ZIP awtomatiki göçürilip alynýar.

## Çykyş stili, fokus tertibi we ýörite sözlük

- `OUTPUT_STYLE`: `intended` (başlangyç) arassa tekst berýär; `verbatim` sözme-söz ýazýar.
- `USE_FAST_ENGINE`: `True` bolanda `haas_asr.fast.accelerate(model)` açýar (`False` başlangyç).
- `ENABLE_FOCUS_MODE` / `FOCUS_SPEAKER_PATH`: 2-nji bölümde 0.5–60 sek klip ýüklemek üçin boş goýuň ýa-da MyDrive ýoluny (ýa-da doly ýoly) görkeziň.
- `CUSTOM_VOCABULARY`: `Term=reading1,reading2; Term2=reading` giriziň (okalyşlar adatça kana bilen; `=reading` hökmany däl).

## Wagt belligi tertipleri

- `none`: wagt maglumaty ýok.
- `subtitle`: audio bölekleriniň çaklamaly başlangyç/soňky wagtlary bilen SRT (söz derejesinde däl).

## Dekoder

Haas-ja-v1.5 diňe TDT ulanýar; CTC elýeterli däl.

## Uzyn faýllar

`CHUNK_SECONDS` uzyn faýllar üçin içerki bölek dowamlylygyny dolandyrýar. Köp halatda başlangyç baha maslahat berilýär.

## Lokalizirlenen interfeýs

ASR modeliniň özi **diňe ýapon dili üçindir**. README we Colab interfeýsiniň lokalizasiýasy **ISO 639 Set 1-iň ähli 183 işjeň dilini** (`sh` hasaba almazdan) öz içine alýar.

Iňlis dili (`en`) esasy terjime çeşmesidir. Ýapon dili (`ja`) barlanan terjimedir we esasy `README.md` hökmünde göçürilýär. Galan 181 dil iňlis dilinden terjime edildi.

## Bellikler

- GPU elýeterli bolmasa depder durar.
- Ilkinji gezek işledilende NeMo we model (~1.29 GB) göçürilip alynýar.
- Uzyn audio içerki böleklerde işlenýär, bu bolsa çäklerde tanamaga täsir edip biler.

## Esasy çeşme we döretmek

Terjime edilýän esasy çeşmeler:

```text
source/README.en.md
notebooks/Haas_Japanese_Colab_en.ipynb
```

`locales/en.json` sinhronizirlenen esasy nusgadyr. Ýapon dili `locales/ja.json` faýlynda saklanýar.

```bash
python scripts/sync_from_english.py
python scripts/build_languages.py
python scripts/build_notebooks.py
python scripts/build_readmes.py
python scripts/check_repository.py
```

Terjimelere ideg etmek adaty CI-dan aýrydyr.

## Ygtyýarnama

Bu repozitoriýa MIT ygtyýarnamasy astyndadyr. Third Intelligence modeli bu ýerde gaýtadan paýlanmaýar we **Apache-2.0** ygtyýarnamasyna tabyn. Üçünji tarap baglylyklary öz ygtyýarnamalaryny saklaýar.
