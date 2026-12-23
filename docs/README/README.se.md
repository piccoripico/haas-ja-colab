# Haas Japanese Colab

Google Colab -čállingirji japánagielat jietna- ja videofiillaid transkriberemii Third Intelligence **Haas-ja-v1.5** -málle bokte.

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/piccoripico/haas-ja-colab/blob/main/notebooks/Haas_Japanese_Colab_se.ipynb)

## Doaimmat

- **Nuokta:** Doaibmá Google Colab nuokta GPU-birrasis.
- **Japánagielat ASR:** Geavaha [`third-intelligence/Haas-ja-v1.5`](https://huggingface.co/third-intelligence/Haas-ja-v1.5) (~0.63B paramehtera) mas lea buoriduvvon šlámačeahppodat ja čállinmearkkat.
- **Boađusstiillat:** Molssut `intended` (standárda) ja `verbatim` gaskkas.
- **Fokusdilli:** Lasit 0.5–60 s referánsaklippa ovtta hállis vai čohkkejuvvo sutnje go jienat mannet badjálagaid.
- **Iežas sátnelistu:** Nanne namaid ja fágasániid válljejuvvon lohkanvugiiguin.
- **Válljejuvvon jođánis mohtor:** `USE_FAST_ENGINE` lea `False` standárdan; bija ala guhkes dahje máŋgga fiilla bargguide (~2 min vuosttaš kompileren Colab T4:s).
- **Áigemearkkat ja vuolliteavsttat:** `subtitle` ráhkada SRT sullasaš osiid rájiiguin; `none` jáddada áiggimálli.
- **Guhkes fiillat:** Gieđahallá maiddái guhkes jietna- ja videofiillaid.
- **Google Drive -doarjja:** Viečča njuolga dahje loga Google Drive:s; boađus-ZIP sáhttá vurket Drive:i.
- **Máŋga boađusa:** TXT, Markdown, JSON, CSV, XLSX, SRT, manifest ja ZIP.

## Geavaheapmi

1. Vállje `INPUT_MODE` oassis **1. Settings** ja rievdat eará heivehusaid dárbbu mielde.
2. Vállje **Runtime → Run all**.
3. `INPUT_MODE = "upload"` -dilis vállje fiillaid oassis **2. File selection / Google Drive mount**.
4. Boađus-ZIP viežžojuvvo automáhtalaččat loahpas.

## Boađusstiila, fokusdilli ja iežas sátnelistu

- `OUTPUT_STYLE`: `intended` (standárda) addá čielga teavstta deavdasániid haga; `verbatim` čállá sánis sátnái.
- `USE_FAST_ENGINE`: bija ala `haas_asr.fast.accelerate(model)` go lea `True` (`False` standárdan).
- `ENABLE_FOCUS_MODE` / `FOCUS_SPEAKER_PATH`: guđe guorosin oassis 2 viežžamii (0.5–60 s) dahje čále bálgá MyDrive vuolde (dahje olles bálgá).
- `CUSTOM_VOCABULARY`: čále `Term=reading1,reading2; Term2=reading` (lohkanvuogit dábálaččat kanain; `=reading` lea válljejuvvon).

## Áigemearkadilit

- `none`: ii leat áigediehtu.
- `subtitle`: SRT osiid sullasaš álgin-/loahppan-áiggiiguin (ii sániid dásis).

## Dekoder

Haas-ja-v1.5 geavaha dušše TDT; CTC ii leat olámuttus.

## Guhkes fiillat

`CHUNK_SECONDS` stivre siskkáldas osiid guhkkodaga guhkes fiillaide. Standárdaárvu ávžžuhuvvo eanaš dáhpáhusain.

## Lokaliseren geavaheaddjilakta

ASR-málle ieš lea **dušše japánagillii**. README ja Colab UI lokaliseren gokčá buot **183 aktiivvalaš giela ISO 639 Set 1:s** (boares `sh` haga).

Eaŋgalasgiella (`en`) lea kanonalaš jorgalangáldu. Japánagiella (`ja`) lea dárkkistuvvon jorgalus ja kopierejuvvo `README.md`:n. Eará 181 giela leat jorgaluvvon eaŋgalasgielas.

## Mearkkašumit

- Čállingirji bisána jos GPU ii leat olámuttus.
- Vuosttaš vuodju viežžá NeMo ja málle (~1.29 GB).
- Guhkes jietna gieđahallojuvvo siskkáldas osiiguin.

## Kanonalaš gáldu ja genereren

Kanonalaš jorgaluvvon gáldut:

```text
source/README.en.md
notebooks/Haas_Japanese_Colab_en.ipynb
```

`locales/en.json` lea synkroniserejuvvon kanonalaš kopiija. Japánagiella bajásdoallojuvvo fiillas `locales/ja.json`.

```bash
python scripts/sync_from_english.py
python scripts/build_languages.py
python scripts/build_notebooks.py
python scripts/build_readmes.py
python scripts/check_repository.py
```

Jorgalusaid bajásdoallan lea earuhuvvon dábálaš CI:s.

## Liseansa

Dát vuorká lea MIT-liseanssa vuolde. Third Intelligence -málle ii juhkkojuvvo dás ođđasit ja dan guoská **Apache-2.0**. Goalmmát oasálaččaid čanastagat doalahit iežaset liseanssaid.
