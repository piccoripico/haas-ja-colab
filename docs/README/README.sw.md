# Haas Japanese Colab

Daftari la Google Colab la kunukuu sauti na video za Kijapani kwa kutumia **Haas-ja-v1.5** ya Third Intelligence.

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/piccoripico/haas-ja-colab/blob/main/notebooks/Haas_Japanese_Colab_sw.ipynb)

## Vipengele

- **Bure:** Hufanya kazi kwenye GPU runtime ya bure ya Google Colab.
- **ASR ya Kijapani:** Hutumia [`third-intelligence/Haas-ja-v1.5`](https://huggingface.co/third-intelligence/Haas-ja-v1.5) (~0.63B parameters) yenye uwezo ulioboreshwa wa kustahimili kelele na uakifishaji.
- **Mitindo ya matokeo:** Badilisha kati ya `intended` (chaguo-msingi) na `verbatim`.
- **Hali ya umakini:** Weka kipande cha mfano (0.5–60 s) cha mzungumzaji mmoja ili kumlenga pekee sauti zinapoingiliana.
- **Msamiati maalum:** Imarisha majina na istilahi za kiufundi kwa namna ya kusoma.
- **Injini ya haraka ya hiari:** `USE_FAST_ENGINE` ni `False` kwa chaguo-msingi; washa kwa kazi ndefu au za mafungu (~dakika 2 mkusanyiko wa kwanza kwenye Colab T4).
- **Alama za muda na manukuu:** `subtitle` hutengeneza SRT kwa mipaka ya makadirio ya vipande; `none` huzima muda.
- **Faili ndefu:** Pia hushughulikia faili ndefu za sauti na video.
- **Usaidizi wa Google Drive:** Pakia moja kwa moja au soma kutoka Google Drive; ZIP ya matokeo inaweza kuhifadhiwa kwenye Drive.
- **Matokeo mengi:** TXT, Markdown, JSON, CSV, XLSX, SRT, manifest na ZIP.

## Jinsi ya Kutumia

1. Chagua `INPUT_MODE` katika **1. Settings** na urekebishe mipangilio mingine ikihitajika.
2. Chagua **Runtime → Run all**.
3. Ukiwa na `INPUT_MODE = "upload"`, chagua faili katika **2. File selection / Google Drive mount**.
4. ZIP ya matokeo hupakuliwa kiotomatiki baada ya uchakataji.

## Mtindo wa matokeo, hali ya umakini na msamiati maalum

- `OUTPUT_STYLE`: `intended` (chaguo-msingi) hutoa maandishi safi bila maneno ya ziada; `verbatim` hunukuu neno kwa neno.
- `USE_FAST_ENGINE`: inapokuwa `True` huwasha `haas_asr.fast.accelerate(model)` (`False` chaguo-msingi).
- `ENABLE_FOCUS_MODE` / `FOCUS_SPEAKER_PATH`: acha wazi ili kupakia 0.5–60 s katika sehemu ya 2, au toa njia chini ya MyDrive (au njia kamili).
- `CUSTOM_VOCABULARY`: weka `Term=reading1,reading2; Term2=reading` (namna ya kusoma kwa kawaida katika kana; `=reading` ni ya hiari).

## Hali za alama za muda

- `none`: hakuna maelezo ya muda.
- `subtitle`: SRT yenye muda wa makadirio wa kuanza/kuisha kwa vipande (si kwa neno).

## Dekoda

Haas-ja-v1.5 hutumia TDT pekee; CTC haipatikani.

## Faili ndefu

`CHUNK_SECONDS` hudhibiti urefu wa vipande vya ndani kwa faili ndefu. Thamani ya chaguo-msingi inapendekezwa katika hali nyingi.

## Kiolesura cha lugha nyingi

Muundo wa ASR wenyewe ni wa **Kijapani pekee**. Tafsiri ya README na kiolesura cha Colab inajumuisha **lugha zote 183 zinazotumika za ISO 639 Set 1** (bila `sh`).

Kiingereza (`en`) ndicho chanzo kikuu cha tafsiri. Kijapani (`ja`) ni tafsiri iliyokaguliwa na kunakiliwa kama `README.md`. Lugha nyingine 181 zimetafsiriwa kutoka Kiingereza.

## Maelezo

- Daftari husimama ikiwa hakuna GPU.
- Uendeshaji wa kwanza hupakua NeMo na muundo (~1.29 GB).
- Sauti ndefu hushughulikiwa kwa vipande vya ndani, jambo linaloweza kuathiri utambuzi kwenye mipaka.

## Chanzo kikuu na uzalishaji

Vyanzo kanoni vinavyoweza kutafsiriwa:

```text
source/README.en.md
notebooks/Haas_Japanese_Colab_en.ipynb
```

`locales/en.json` ni nakala kuu iliyosawazishwa. Kijapani huhifadhiwa katika `locales/ja.json`.

```bash
python scripts/sync_from_english.py
python scripts/build_languages.py
python scripts/build_notebooks.py
python scripts/build_readmes.py
python scripts/check_repository.py
```

Utunzaji wa tafsiri umetenganishwa na CI ya kawaida.

## Leseni

Hifadhi hii iko chini ya Leseni ya MIT. Muundo wa Third Intelligence hausambazwi tena hapa na unatawaliwa na **Apache-2.0**. Vitegemezi vya wahusika wengine vinahifadhi leseni zao wenyewe.
