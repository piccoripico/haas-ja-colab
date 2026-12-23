# Haas Japanese Colab

Google Colab bilježnica za transkripciju japanskog audija i videa pomoću Third Intelligence **Haas-ja-v1.5**.

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/piccoripico/haas-ja-colab/blob/main/notebooks/Haas_Japanese_Colab_bs.ipynb)

## Mogućnosti

- **Besplatno:** Radi na besplatnom GPU okruženju Google Colaba.
- **Japanski ASR:** Koristi [`third-intelligence/Haas-ja-v1.5`](https://huggingface.co/third-intelligence/Haas-ja-v1.5), model s oko 0.63B parametara s poboljšanom otpornošću na šum i interpunkcijom.
- **Stilovi izlaza:** Prebacujte između `intended` (zadano) i `verbatim`.
- **Način fokusa:** Opcionalno priložite referentni isječak (0.5–60 s) jednog govornika kako biste se fokusirali na njega pri preklapanju glasova.
- **Prilagođeni rječnik:** Pojačajte imena i tehničke termine uz opcionalna čitanja.
- **Opcionalni brzi engine:** `USE_FAST_ENGINE` je zadano `False`; uključite za duge ili grupne obrade (~2 minute za prvu kompilaciju na Colab T4).
- **Vremenske oznake i titlovi:** `subtitle` generira SRT s približnim vremenskim granicama segmenata; `none` isključuje vrijeme.
- **Obrada dugih datoteka:** Podržava duge audio i video datoteke.
- **Podrška za Google Drive:** Otpremite direktno ili čitajte s Google Drivea; izlazni ZIP može se sačuvati na Driveu.
- **Više izlaza:** TXT, Markdown, JSON, CSV, XLSX, SRT, manifest i ZIP.

## Upotreba

1. Odaberite `INPUT_MODE` u **1. Settings** i prilagodite ostale postavke po potrebi.
2. Odaberite **Runtime → Run all**.
3. Kod `INPUT_MODE = "upload"` odaberite datoteke u **2. File selection / Google Drive mount**.
4. Izlazni ZIP se preuzima automatski nakon obrade.

## Stil izlaza, način fokusa i prilagođeni rječnik

- `OUTPUT_STYLE`: `intended` (zadano) proizvodi čist tekst bez poštapalica; `verbatim` transkribira sve tačno kako je izgovoreno.
- `USE_FAST_ENGINE`: uključuje `haas_asr.fast.accelerate(model)` kada je `True` (`False` zadano).
- `ENABLE_FOCUS_MODE` / `FOCUS_SPEAKER_PATH`: ostavite `FOCUS_SPEAKER_PATH` prazno za otpremanje 0.5–60 s isječka u odjeljku 2 ili unesite putanju u MyDriveu (ili apsolutnu putanju).
- `CUSTOM_VOCABULARY`: unesite `Term=reading1,reading2; Term2=reading` (čitanja su obično u kani; `=reading` se može izostaviti).

## Načini vremenskih oznaka

- `none`: bez vremenskih informacija.
- `subtitle`: SRT s približnim početnim/završnim vremenima segmenata (nije poravnanje na nivou riječi).

## Dekoder

Haas-ja-v1.5 koristi samo TDT; CTC nije dostupan.

## Duge datoteke

`CHUNK_SECONDS` kontrolira trajanje internih segmenata za duge datoteke. Zadana vrijednost se preporučuje u većini slučajeva.

## Lokalizovani interfejs

Sam ASR model je **samo za japanski jezik**. Lokalizacija README-a i Colab interfejsa obuhvata svih **183 aktivnih jezika ISO 639 Set 1** (bez zastarjelog `sh`).

Engleski (`en`) je kanonski izvor prevoda. Japanski (`ja`) je pregledani prevod i kopira se kao zadani `README.md`. Ostalih 181 jezika prevedeno je s engleskog.

## Napomene

- Bilježnica se zaustavlja ako GPU nije dostupan.
- Prvo pokretanje preuzima NeMo i model (~1.29 GB).
- Dugi audio se obrađuje u internim segmentima, što može uticati na prepoznavanje na granicama.

## Kanonski izvor i generisanje

Kanonski izvori za prevod:

```text
source/README.en.md
notebooks/Haas_Japanese_Colab_en.ipynb
```

`locales/en.json` je sinhronizirani kanonski snimak. Japanski se održava u `locales/ja.json`.

```bash
python scripts/sync_from_english.py
python scripts/build_languages.py
python scripts/build_notebooks.py
python scripts/build_readmes.py
python scripts/check_repository.py
```

Održavanje prevoda odvojeno je od redovnog CI-ja.

## Licenca

Ovaj repozitorij je licenciran pod MIT licencom. Model Third Intelligence se ovdje ne redistribuira i podliježe licenci **Apache-2.0**. Zavisnosti trećih strana zadržavaju vlastite licence.
