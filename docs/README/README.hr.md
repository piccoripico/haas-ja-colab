# Haas Japanese Colab

Google Colab bilježnica za transkripciju japanskog audija i videa pomoću modela **Haas-ja-v1.5** tvrtke Third Intelligence.

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/piccoripico/haas-ja-colab/blob/main/notebooks/Haas_Japanese_Colab_hr.ipynb)

## Značajke

- **Besplatno:** Radi u besplatnom GPU okruženju Google Colaba.
- **Japanski ASR:** Koristi [`third-intelligence/Haas-ja-v1.5`](https://huggingface.co/third-intelligence/Haas-ja-v1.5) (~0.63B parametara) s poboljšanom otpornošću na šum i interpunkcijom.
- **Stilovi izlaza:** Birajte između `intended` (zadano) i `verbatim`.
- **Način fokusa:** Opcionalno priložite referentni isječak (0.5–60 s) jednog govornika za fokusiranje pri preklapanju glasova.
- **Prilagođeni rječnik:** Pojačajte imena i stručne pojmove uz opcionalna čitanja.
- **Opcionalni brzi engine:** `USE_FAST_ENGINE` je zadano `False`; uključite za duge ili skupne obrade (~2 minute za prvo prevođenje na Colab T4).
- **Vremenske oznake i titlovi:** `subtitle` generira SRT s približnim granicama odsječaka; `none` isključuje vrijeme.
- **Obrada dugih datoteka:** Podržava duge audio i video datoteke.
- **Podrška za Google Drive:** Prenesite izravno ili čitajte s Google Drivea; izlazni ZIP može se spremiti na Drive.
- **Više izlaza:** TXT, Markdown, JSON, CSV, XLSX, SRT, manifest i ZIP.

## Upotreba

1. Odaberite `INPUT_MODE` u **1. Settings** i po potrebi prilagodite ostale postavke.
2. Odaberite **Runtime → Run all**.
3. Uz `INPUT_MODE = "upload"` odaberite datoteke u **2. File selection / Google Drive mount**.
4. Izlazni ZIP automatski se preuzima nakon obrade.

## Stil izlaza, način fokusa i prilagođeni rječnik

- `OUTPUT_STYLE`: `intended` (zadano) daje čist tekst bez poštapalica; `verbatim` transkribira doslovno.
- `USE_FAST_ENGINE`: uključuje `haas_asr.fast.accelerate(model)` kada je `True` (`False` zadano).
- `ENABLE_FOCUS_MODE` / `FOCUS_SPEAKER_PATH`: ostavite prazno za prijenos isječka (0.5–60 s) u odjeljku 2 ili navedite putanju u MyDriveu (ili apsolutnu putanju).
- `CUSTOM_VOCABULARY`: unesite `Term=reading1,reading2; Term2=reading` (čitanja su obično u kani; `=reading` može se izostaviti).

## Načini vremenskih oznaka

- `none`: bez vremenskih informacija.
- `subtitle`: SRT s približnim početnim/završnim vremenima odsječaka (nije poravnanje na razini riječi).

## Dekoder

Haas-ja-v1.5 koristi samo TDT; CTC nije dostupan.

## Duge datoteke

`CHUNK_SECONDS` određuje trajanje internih odsječaka za duge datoteke. Zadana vrijednost preporučuje se u većini slučajeva.

## Lokalizirano sučelje

Sam ASR model namijenjen je **isključivo japanskom jeziku**. Lokalizacija README-a i Colab sučelja pokriva svih **183 aktivnih jezika ISO 639 Set 1** (bez zastarjelog `sh`).

Engleski (`en`) je kanonski izvor prijevoda. Japanski (`ja`) je pregledani prijevod i kopira se kao zadani `README.md`. Ostalih 181 jezika prevedeno je s engleskog.

## Napomene

- Bilježnica se zaustavlja ako GPU nije dostupan.
- Prvo pokretanje preuzima NeMo i model (~1.29 GB).
- Dugi audio obrađuje se u internim odsječcima, što može utjecati na prepoznavanje na granicama.

## Kanonski izvor i generiranje

Kanonski izvori za prijevod:

```text
source/README.en.md
notebooks/Haas_Japanese_Colab_en.ipynb
```

`locales/en.json` sinkronizirana je kanonska snimka. Japanski se održava u `locales/ja.json`.

```bash
python scripts/sync_from_english.py
python scripts/build_languages.py
python scripts/build_notebooks.py
python scripts/build_readmes.py
python scripts/check_repository.py
```

Održavanje prijevoda odvojeno je od uobičajenog CI-ja.

## Licenca

Ovaj je repozitorij licenciran pod MIT licencom. Model Third Intelligence ovdje se ne distribuira ponovno i podliježe licenci **Apache-2.0**. Ovisnosti trećih strana zadržavaju vlastite licence.
