# Haas Japanese Colab

Google Colab koadernoa japonierazko audioa eta bideoa transkribatzeko Third Intelligence-ren **Haas-ja-v1.5** ereduarekin.

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/piccoripico/haas-ja-colab/blob/main/notebooks/Haas_Japanese_Colab_eu.ipynb)

## Ezaugarriak

- **Doakoa:** Google Colab-en doako GPU ingurunean exekutatzen da.
- **Japonierazko ASR:** [`third-intelligence/Haas-ja-v1.5`](https://huggingface.co/third-intelligence/Haas-ja-v1.5) (~0.63B parametro) erabiltzen du, zarata-erresistentzia eta puntuazio hobetuekin.
- **Irteera-estiloak:** Aldatu `intended` (lehenetsia) eta `verbatim` artean.
- **Foku modua:** Eman hizlari baten 0.5–60 s-ko erreferentziazko klip bat ahotsak gainjartzean hizlari horretan zentratzeko.
- **Hiztegi pertsonalizatua:** Indartu izenak eta termino teknikoak aukerako irakurketekin.
- **Aukerako motor azkarra:** `USE_FAST_ENGINE` lehenetsiz `False` da; gaitu exekuzio luze edo multzoetarako (~2 minutu lehen konpilazioa Colab T4-n).
- **Denbora-markak eta azpitituluak:** `subtitle`-k SRT sortzen du zatien gutxi gorabeherako mugekin; `none`-k denbora desgaitzen du.
- **Fitxategi luzeak:** Audio- eta bideo-fitxategi luzeak ere prozesatzen ditu.
- **Google Drive euskarria:** Igo zuzenean edo irakurri Google Drive-tik; irteerako ZIP fitxategia Drive-n gorde daiteke.
- **Irteera anitz:** TXT, Markdown, JSON, CSV, XLSX, SRT, manifest eta ZIP.

## Erabilera

1. Hautatu `INPUT_MODE` **1. Settings** atalean eta egokitu beste ezarpenak behar izanez gero.
2. Hautatu **Runtime → Run all**.
3. `INPUT_MODE = "upload"` aukerarekin, hautatu fitxategiak **2. File selection / Google Drive mount** atalean.
4. Irteerako ZIP fitxategia automatikoki deskargatzen da amaitzean.

## Irteera-estiloa, foku modua eta hiztegi pertsonalizatua

- `OUTPUT_STYLE`: `intended` (lehenetsia) testu garbia ematen du betegarririk gabe; `verbatim`-ek esan bezala transkribatzen du.
- `USE_FAST_ENGINE`: `True` denean `haas_asr.fast.accelerate(model)` gaitzen du (`False` lehenetsiz).
- `ENABLE_FOCUS_MODE` / `FOCUS_SPEAKER_PATH`: utzi hutsik 2. atalean 0.5–60 s klipa igotzeko edo zehaztu bide bat MyDrive barruan (edo absolutua).
- `CUSTOM_VOCABULARY`: sartu `Term=reading1,reading2; Term2=reading` (irakurketak normalean kanan; `=reading` aukerakoa da).

## Denbora-marka moduak

- `none`: denbora-informaziorik ez.
- `subtitle`: SRT zatien gutxi gorabeherako hasiera/amaiera denborekin (ez hitz mailako lerrokatzea).

## Deskodetzailea

Haas-ja-v1.5-ek TDT soilik erabiltzen du; CTC ez dago erabilgarri.

## Fitxategi luzeak

`CHUNK_SECONDS`-ek fitxategi luzeen barne-zatien iraupena kontrolatzen du. Kasu gehienetan lehenetsitako balioa gomendatzen da.

## Lokalizatutako interfazea

ASR eredua bera **japonierarako soilik** da. README eta Colab interfazearen lokalizazioak **ISO 639 Set 1-eko 183 hizkuntza aktiboak** hartzen ditu (`sh` zaharkitua kanpo).

Ingelesa (`en`) itzulpen-iturri kanonikoa da. Japoniera (`ja`) berrikusitako itzulpena da eta erroko `README.md` gisa kopiatzen da. Beste 181 hizkuntzak ingelesetik itzultzen dira.

## Oharrak

- Koadernoa gelditzen da GPUrik ez badago.
- Lehen exekuzioak NeMo eta eredua (~1.29 GB) deskargatzen ditu.
- Audio luzea barne-zatietan prozesatzen denez, mugek ezagutzan eragina izan dezakete.

## Iturri kanonikoa eta sorkuntza

Itzul daitezkeen iturri kanonikoak:

```text
source/README.en.md
notebooks/Haas_Japanese_Colab_en.ipynb
```

`locales/en.json` sinkronizatutako kopia kanonikoa da. Japoniera `locales/ja.json` fitxategian mantentzen da.

```bash
python scripts/sync_from_english.py
python scripts/build_languages.py
python scripts/build_notebooks.py
python scripts/build_readmes.py
python scripts/check_repository.py
```

Itzulpenen mantentzea ohiko CI-tik bereizita dago.

## Lizentzia

Biltegi hau MIT lizentziapean dago. Third Intelligence eredua ez da hemen birbanatzen eta **Apache-2.0** lizentziapean dago. Hirugarrenen mendekotasunek beren lizentziak gordetzen dituzte.
