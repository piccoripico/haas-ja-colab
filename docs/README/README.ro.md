# Haas Japanese Colab

Caiet Google Colab pentru transcrierea audio și video în japoneză cu **Haas-ja-v1.5** de la Third Intelligence.

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/piccoripico/haas-ja-colab/blob/main/notebooks/Haas_Japanese_Colab_ro.ipynb)

## Funcționalități

- **Gratuit:** Rulează pe mediul GPU gratuit din Google Colab.
- **ASR în japoneză:** Utilizează [`third-intelligence/Haas-ja-v1.5`](https://huggingface.co/third-intelligence/Haas-ja-v1.5) (~0.63B parametri) cu rezistență îmbunătățită la zgomot și punctuație.
- **Stiluri de ieșire:** Comutați între `intended` (implicit) și `verbatim`.
- **Mod focus:** Oferiți un clip de referință (0.5–60 s) al unui vorbitor pentru a vă concentra pe acesta când vocile se suprapun.
- **Vocabular personalizat:** Consolidați numele și termenii tehnici cu citiri opționale.
- **Motor rapid opțional:** `USE_FAST_ENGINE` este `False` implicit; activați pentru rulări lungi sau loturi (~2 minute prima compilare pe Colab T4).
- **Marcaje temporale și subtitrări:** `subtitle` generează SRT cu limite aproximative ale segmentelor; `none` dezactivează timpul.
- **Procesarea fișierelor lungi:** Suportă și fișiere audio și video lungi.
- **Suport Google Drive:** Încărcați direct sau citiți din Google Drive; arhiva ZIP poate fi salvată în Drive.
- **Ieșiri multiple:** TXT, Markdown, JSON, CSV, XLSX, SRT, manifest și ZIP.

## Utilizare

1. Alegeți `INPUT_MODE` în **1. Settings** și ajustați alte setări dacă este necesar.
2. Selectați **Runtime → Run all**.
3. Cu `INPUT_MODE = "upload"`, selectați fișierele în **2. File selection / Google Drive mount**.
4. Arhiva ZIP de ieșire se descarcă automat la final.

## Stil de ieșire, mod focus și vocabular personalizat

- `OUTPUT_STYLE`: `intended` (implicit) produce text curat fără cuvinte de umplutură; `verbatim` transcrie cuvânt cu cuvânt.
- `USE_FAST_ENGINE`: activează `haas_asr.fast.accelerate(model)` când este `True` (`False` implicit).
- `ENABLE_FOCUS_MODE` / `FOCUS_SPEAKER_PATH`: lăsați gol pentru a încărca un clip de 0.5–60 s în secțiunea 2 sau indicați o cale în MyDrive (sau absolută).
- `CUSTOM_VOCABULARY`: introduceți `Term=reading1,reading2; Term2=reading` (citirile de obicei în kana; `=reading` este opțional).

## Moduri de marcaj temporal

- `none`: fără informații temporale.
- `subtitle`: SRT cu timpi aproximativi de început/sfârșit ai segmentelor (nu aliniere la nivel de cuvânt).

## Decodor

Haas-ja-v1.5 folosește exclusiv TDT; CTC nu este disponibil.

## Fișiere lungi

`CHUNK_SECONDS` controlează durata segmentelor interne pentru fișiere lungi. Valoarea implicită este recomandată în majoritatea cazurilor.

## Interfață localizată

Modelul ASR în sine este **doar pentru japoneză**. Localizarea README și a interfeței Colab acoperă toate cele **183 de limbi active ISO 639 Set 1** (excluzând `sh` învechit).

Engleza (`en`) este sursa canonică de traducere. Japoneza (`ja`) este o traducere revizuită și copiată ca `README.md` principal. Celelalte 181 de limbi sunt traduse din engleză.

## Note

- Caietul se oprește dacă nu este disponibil un GPU.
- Prima rulare descarcă NeMo și modelul (~1.29 GB).
- Audio lung este procesat în segmente interne, ceea ce poate afecta recunoașterea la limite.

## Sursă canonică și generare

Surse canonice traductibile:

```text
source/README.en.md
notebooks/Haas_Japanese_Colab_en.ipynb
```

`locales/en.json` este copia canonică sincronizată. Japoneza este menținută în `locales/ja.json`.

```bash
python scripts/sync_from_english.py
python scripts/build_languages.py
python scripts/build_notebooks.py
python scripts/build_readmes.py
python scripts/check_repository.py
```

Întreținerea traducerilor este separată de CI obișnuit.

## Licență

Acest depozit este licențiat sub licența MIT. Modelul Third Intelligence nu este redistribuit aici și este guvernat de **Apache-2.0**. Dependențele terțe își păstrează propriile licențe.
