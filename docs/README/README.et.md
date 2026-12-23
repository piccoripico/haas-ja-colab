# Haas Japanese Colab

Google Colabi märkmik jaapanikeelse heli ja video transkribeerimiseks Third Intelligence'i mudeliga **Haas-ja-v1.5**.

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/piccoripico/haas-ja-colab/blob/main/notebooks/Haas_Japanese_Colab_et.ipynb)

## Funktsioonid

- **Tasuta:** Töötab Google Colabi tasuta GPU-keskkonnas.
- **Jaapani ASR:** Kasutab [`third-intelligence/Haas-ja-v1.5`](https://huggingface.co/third-intelligence/Haas-ja-v1.5) (~0.63B parameetrit) parema mürakindluse ja kirjavahemärkidega.
- **Väljundstiilid:** Vaheta `intended` (vaikimisi) ja `verbatim` vahel.
- **Fookusrežiim:** Lisa ühe kõneleja 0.5–60 s näidisklipp, et keskenduda talle häälte kattumisel.
- **Kohandatud sõnastik:** Tõsta nimede ja terminite tuvastamist valikuliste lugemisviisidega.
- **Valikuline kiire mootor:** `USE_FAST_ENGINE` on vaikimisi `False`; luba pikkade või mahukate tööde jaoks (~2 minutit esmaseks kompileerimiseks Colab T4-l).
- **Ajatemplid ja subtiitrid:** `subtitle` loob SRT ligikaudsete lõigupiiridega; `none` keelab ajastuse.
- **Pikkade failide töötlemine:** Toetab ka pikki heli- ja videofaile.
- **Google Drive'i tugi:** Laadi otse üles või loe Google Drive'ist; väljund-ZIP saab salvestada Drive'i.
- **Mitu väljundit:** TXT, Markdown, JSON, CSV, XLSX, SRT, manifest ja ZIP.

## Kasutamine

1. Vali `INPUT_MODE` jaotises **1. Settings** ja kohanda vajadusel muid sätteid.
2. Vali **Runtime → Run all**.
3. Kui `INPUT_MODE = "upload"`, vali failid jaotises **2. File selection / Google Drive mount**.
4. Väljund-ZIP laaditakse pärast töö lõppu automaatselt alla.

## Väljundstiil, fookusrežiim ja kohandatud sõnastik

- `OUTPUT_STYLE`: `intended` (vaikimisi) loob puhta teksti ilma täitesõnadeta; `verbatim` transkribeerib sõna-sõnalt.
- `USE_FAST_ENGINE`: lubab `haas_asr.fast.accelerate(model)`, kui väärtus on `True` (vaikimisi `False`).
- `ENABLE_FOCUS_MODE` / `FOCUS_SPEAKER_PATH`: jäta tühjaks 0.5–60 s klipi üleslaadimiseks jaotises 2 või määra tee MyDrive'is (või absoluutne tee).
- `CUSTOM_VOCABULARY`: sisesta `Term=reading1,reading2; Term2=reading` (lugemised tavaliselt kanas; `=reading` võib ära jätta).

## Ajatempli režiimid

- `none`: ajainfo puudub.
- `subtitle`: SRT ligikaudsete helilõikude algus-/lõppaegadega (mitte sõnatasemel joondus).

## Dekooder

Haas-ja-v1.5 kasutab ainult TDT-d; CTC pole saadaval.

## Pikad failid

`CHUNK_SECONDS` määrab sisemise lõigu pikkuse pikkade failide jaoks. Enamikul juhtudel on soovitatav vaikeväärtus.

## Lokaliseeritud kasutajaliides

ASR-mudel ise on **ainult jaapani keele jaoks**. README ja Colabi liidese lokaliseerimine hõlmab kõiki **183 aktiivset ISO 639 Set 1 keelt** (v.a aegunud `sh`).

Inglise keel (`en`) on kanooniline tõlkeallikas. Jaapani keel (`ja`) on ülevaadatud tõlge ja kopeeritakse juurkataloogi `README.md`-ks. Ülejäänud 181 keelt on tõlgitud inglise keelest.

## Märkused

- Märkmik peatub, kui GPU pole saadaval.
- Esimesel käivitusel laaditakse alla NeMo ja mudel (~1.29 GB).
- Pikka heli töödeldakse sisemiste lõikudena, mis võib mõjutada tuvastust piiridel.

## Kanooniline allikas ja genereerimine

Kanoonilised tõlgitavad allikad:

```text
source/README.en.md
notebooks/Haas_Japanese_Colab_en.ipynb
```

`locales/en.json` on sünkroonitud kanooniline tõmmis. Jaapani keelt hoitakse failis `locales/ja.json`.

```bash
python scripts/sync_from_english.py
python scripts/build_languages.py
python scripts/build_notebooks.py
python scripts/build_readmes.py
python scripts/check_repository.py
```

Tõlgete haldus on tavalisest CI-st eraldatud.

## Litsents

See repositoorium on litsentseeritud MIT-litsentsi alusel. Third Intelligence'i mudelit siin ei levitata ja sellele kehtib **Apache-2.0**. Kolmandate osapoolte sõltuvustele kehtivad nende endi litsentsid.
