# Haas Japanese Colab

Google Colab piezīmjdators japāņu audio un video transkribēšanai ar Third Intelligence **Haas-ja-v1.5**.

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/piccoripico/haas-ja-colab/blob/main/notebooks/Haas_Japanese_Colab_lv.ipynb)

## Funkcijas

- **Bezmaksas:** Darbojas Google Colab bezmaksas GPU vidē.
- **Japāņu ASR:** Izmanto [`third-intelligence/Haas-ja-v1.5`](https://huggingface.co/third-intelligence/Haas-ja-v1.5) (~0.63B parametru) ar uzlabotu trokšņu noturību un pieturzīmēm.
- **Izvades stili:** Pārslēdzieties starp `intended` (noklusējums) un `verbatim`.
- **Fokusa režīms:** Pievienojiet 0.5–60 s viena runātāja parauga ierakstu, lai balsu pārklāšanās gadījumā koncentrētos uz viņu.
- **Pielāgota vārdnīca:** Pastipriniet vārdu un tehnisko terminu atpazīšanu ar izvēles lasījumiem.
- **Izvēles ātrais dzinējs:** `USE_FAST_ENGINE` pēc noklusējuma ir `False`; ieslēdziet gariem vai pakešu darbiem (~2 min. pirmā kompilācija Colab T4).
- **Laika zīmogi un subtitri:** `subtitle` ģenerē SRT ar aptuvenām fragmentu robežām; `none` atspējo laiku.
- **Garu failu apstrāde:** Atbalsta arī garus audio un video failus.
- **Google Drive atbalsts:** Augšupielādējiet tieši vai lasiet no Google Drive; izvades ZIP var saglabāt Drive.
- **Vairākas izvades:** TXT, Markdown, JSON, CSV, XLSX, SRT, manifest un ZIP.

## Lietošana

1. Izvēlieties `INPUT_MODE` sadaļā **1. Settings** un pēc vajadzības pielāgojiet citus iestatījumus.
2. Izvēlieties **Runtime → Run all**.
3. Ar `INPUT_MODE = "upload"` izvēlieties failus sadaļā **2. File selection / Google Drive mount**.
4. Izvades ZIP tiek lejupielādēts automātiski pēc apstrādes.

## Izvades stils, fokusa režīms un pielāgota vārdnīca

- `OUTPUT_STYLE`: `intended` (noklusējums) dod tīru tekstu bez parazītvārdiem; `verbatim` transkribē vārds vārdā.
- `USE_FAST_ENGINE`: iespējo `haas_asr.fast.accelerate(model)`, ja `True` (`False` pēc noklusējuma).
- `ENABLE_FOCUS_MODE` / `FOCUS_SPEAKER_PATH`: atstājiet tukšu, lai 2. sadaļā augšupielādētu 0.5–60 s klipu, vai norādiet ceļu MyDrive (vai absolūto ceļu).
- `CUSTOM_VOCABULARY`: ievadiet `Term=reading1,reading2; Term2=reading` (lasījumi parasti kanā; `=reading` ir izvēles).

## Laika zīmogu režīmi

- `none`: bez laika informācijas.
- `subtitle`: SRT ar aptuveniem audio fragmentu sākuma/beigu laikiem (ne vārdu līmeņa sinhronizācija).

## Dekoderis

Haas-ja-v1.5 izmanto tikai TDT; CTC nav pieejams.

## Gari faili

`CHUNK_SECONDS` kontrolē iekšējo fragmentu ilgumu gariem failiem. Lielākajā daļā gadījumu ieteicama noklusējuma vērtība.

## Lokalizēta saskarne

Pats ASR modelis ir paredzēts **tikai japāņu valodai**. README un Colab saskarnes lokalizācija aptver visas **183 aktīvās ISO 639 Set 1 valodas** (izņemot novecojušo `sh`).

Angļu (`en`) ir kanoniskais tulkošanas avots. Japāņu (`ja`) ir pārskatīts tulkojums un tiek kopēts kā saknes `README.md`. Pārējā 181 valoda ir tulkota no angļu valodas.

## Piezīmes

- Piezīmjdators apstājas, ja GPU nav pieejams.
- Pirmā palaišana lejupielādē NeMo un modeli (~1.29 GB).
- Garš audio tiek apstrādāts iekšējos fragmentos, kas var ietekmēt atpazīšanu pie robežām.

## Kanoniskais avots un ģenerēšana

Kanoniskie tulkojamie avoti:

```text
source/README.en.md
notebooks/Haas_Japanese_Colab_en.ipynb
```

`locales/en.json` ir sinhronizēts kanoniskais momentuzņēmums. Japāņu valoda tiek uzturēta `locales/ja.json`.

```bash
python scripts/sync_from_english.py
python scripts/build_languages.py
python scripts/build_notebooks.py
python scripts/build_readmes.py
python scripts/check_repository.py
```

Tulkojumu uzturēšana ir atdalīta no parastās CI.

## Licence

Šī repozitorija saturs ir licencēts ar MIT licenci. Third Intelligence modelis šeit netiek izplatīts atkārtoti, un uz to attiecas **Apache-2.0**. Trešo pušu atkarības saglabā savas licences.
