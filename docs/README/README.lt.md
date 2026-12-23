# Haas Japanese Colab

Google Colab užrašinė japonų kalbos garso ir vaizdo failams transkribuoti naudojant Third Intelligence **Haas-ja-v1.5**.

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/piccoripico/haas-ja-colab/blob/main/notebooks/Haas_Japanese_Colab_lt.ipynb)

## Funkcijos

- **Nemokama:** Veikia nemokamoje Google Colab GPU aplinkoje.
- **Japonų ASR:** Naudoja [`third-intelligence/Haas-ja-v1.5`](https://huggingface.co/third-intelligence/Haas-ja-v1.5) (~0.63B parametrų) su geresniu atsparumu triukšmui ir skyryba.
- **Išvesties stiliai:** Perjunkite tarp `intended` (numatytasis) ir `verbatim`.
- **Fokusavimo režimas:** Pateikite 0.5–60 s vieno kalbėtojo garso pavyzdį, kad persidengiant balsams būtų sutelkta į jį.
- **Pasirinktinis žodynas:** Sustiprinkite vardų ir techninių terminų atpažinimą nurodydami skaitymus.
- **Pasirinktinis greitasis variklis:** `USE_FAST_ENGINE` numatytai yra `False`; įjunkite ilgiems ar paketiniams darbams (~2 min. pirmojo kompiliavimo Colab T4).
- **Laiko žymos ir subtitrai:** `subtitle` generuoja SRT su apytikslėmis atkarpų ribomis; `none` išjungia laiką.
- **Ilgų failų apdorojimas:** Palaiko ir ilgus garso bei vaizdo failus.
- **Google Drive palaikymas:** Įkelkite tiesiogiai arba skaitykite iš Google Drive; ZIP galima išsaugoti Drive.
- **Kelios išvestys:** TXT, Markdown, JSON, CSV, XLSX, SRT, manifest ir ZIP.

## Naudojimas

1. Pasirinkite `INPUT_MODE` skyriuje **1. Settings** ir prireikus pakoreguokite kitus nustatymus.
2. Pasirinkite **Runtime → Run all**.
3. Su `INPUT_MODE = "upload"` pasirinkite failus skyriuje **2. File selection / Google Drive mount**.
4. Išvesties ZIP atsisiunčiamas automatiškai pasibaigus apdorojimui.

## Išvesties stilius, fokusavimo režimas ir pasirinktinis žodynas

- `OUTPUT_STYLE`: `intended` (numatytasis) sukuria švarų tekstą be užpildymo žodžių; `verbatim` transkribuoja pažodžiui.
- `USE_FAST_ENGINE`: įjungia `haas_asr.fast.accelerate(model)`, kai `True` (`False` numatytai).
- `ENABLE_FOCUS_MODE` / `FOCUS_SPEAKER_PATH`: palikite tuščią, kad 2 skyriuje įkeltumėte 0.5–60 s klipą, arba nurodykite kelią MyDrive (arba absoliutų kelią).
- `CUSTOM_VOCABULARY`: įveskite `Term=reading1,reading2; Term2=reading` (skaitymai paprastai kana; `=reading` neprivaloma).

## Laiko žymų režimai

- `none`: jokios laiko informacijos.
- `subtitle`: SRT su apytiksliais garso atkarpų pradžios/pabaigos laikais (ne žodžių lygio lygiavimas).

## Dekoderis

Haas-ja-v1.5 naudoja tik TDT; CTC nepasiekiamas.

## Ilgi failai

`CHUNK_SECONDS` kontroliuoja vidinių atkarpų trukmę ilgiems failams. Daugeliu atvejų rekomenduojama numatytoji reikšmė.

## Lokalizuota sąsaja

Pats ASR modelis skirtas **tik japonų kalbai**. README ir Colab sąsajos lokalizacija apima visas **183 aktyvias ISO 639 Set 1 kalbas** (išskyrus pasenusią `sh`).

Anglų (`en`) yra kanoninis vertimo šaltinis. Japonų (`ja`) yra peržiūrėtas vertimas, kopijuojamas į pagrindinį `README.md`. Kitos 181 kalbos išverstos iš anglų kalbos.

## Pastabos

- Užrašinė sustoja, jei nėra GPU.
- Pirmasis paleidimas atsisiunčia NeMo ir modelį (~1.29 GB).
- Ilgas garsas apdorojamas vidinėmis atkarpomis, o tai gali paveikti atpažinimą ties ribomis.

## Kanoninis šaltinis ir generavimas

Kanoniniai verčiami šaltiniai:

```text
source/README.en.md
notebooks/Haas_Japanese_Colab_en.ipynb
```

`locales/en.json` yra sinchronizuotas kanoninis vaizdas. Japonų kalba palaikoma `locales/ja.json`.

```bash
python scripts/sync_from_english.py
python scripts/build_languages.py
python scripts/build_notebooks.py
python scripts/build_readmes.py
python scripts/check_repository.py
```

Vertimų priežiūra atskirta nuo įprasto CI.

## Licencija

Ši saugykla licencijuota pagal MIT licenciją. Third Intelligence modelis čia neplatinamas iš naujo ir jam taikoma **Apache-2.0**. Trečiųjų šalių priklausomybėms galioja jų pačių licencijos.
