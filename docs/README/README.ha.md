# Haas Japanese Colab

Littafin Google Colab don rubuta sauti da bidiyo na Japananci ta amfani da **Haas-ja-v1.5** na Third Intelligence.

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/piccoripico/haas-ja-colab/blob/main/notebooks/Haas_Japanese_Colab_ha.ipynb)

## Fasaloli

- **Kyauta:** Yana aiki a kan GPU runtime na kyauta na Google Colab.
- **ASR na Japananci:** Yana amfani da [`third-intelligence/Haas-ja-v1.5`](https://huggingface.co/third-intelligence/Haas-ja-v1.5) (~0.63B parameters) tare da ingantaccen juriya ga hayaniya da alamomin rubutu.
- **Salon fitarwa:** Sauya tsakanin `intended` (na asali) da `verbatim`.
- **Yanayin mai da hankali:** Sanya gajeren sautin misali (0.5–60 s) na mai magana ɗaya don mai da hankali kan shi lokacin da muryoyi suka haɗu.
- **Ƙamus na musamman:** Ƙarfafa sunaye da kalmomin fasaha da karantawa na zaɓi.
- **Injin gaggawa na zaɓi:** `USE_FAST_ENGINE` yana `False` ta asali; kunna shi don dogayen ayyuka ko masu yawa (~mintuna 2 don tara farko a Colab T4).
- **Alamomin lokaci da fassarar ƙasa:** `subtitle` yana samar da SRT da kiyasin iyakokin sassa; `none` yana kashe lokaci.
- **Dogayen fayiloli:** Yana kuma sarrafa dogayen fayilolin sauti da bidiyo.
- **Tallafin Google Drive:** Loda kai tsaye ko karanta daga Google Drive; ana iya ajiye ZIP a Drive.
- **Fitarwa da yawa:** TXT, Markdown, JSON, CSV, XLSX, SRT, manifest da ZIP.

## Yadda ake amfani

1. Zaɓi `INPUT_MODE` a **1. Settings** kuma gyara sauran saituna idan akwai buƙata.
2. Zaɓi **Runtime → Run all**.
3. Da `INPUT_MODE = "upload"`, zaɓi fayiloli a **2. File selection / Google Drive mount**.
4. ZIP na sakamako yana saukowa ta atomatik bayan sarrafawa.

## Salon fitarwa, yanayin mai da hankali da ƙamus na musamman

- `OUTPUT_STYLE`: `intended` (na asali) yana ba da rubutu mai tsafta ba tare da kalmomin cikewa ba; `verbatim` yana rubuta komai yadda aka faɗa.
- `USE_FAST_ENGINE`: yana kunna `haas_asr.fast.accelerate(model)` idan `True` (`False` ta asali).
- `ENABLE_FOCUS_MODE` / `FOCUS_SPEAKER_PATH`: bar fanko don lodawa (0.5–60 s) a sashe na 2 ko sanya hanya a ƙarƙashin MyDrive (ko cikakkiyar hanya).
- `CUSTOM_VOCABULARY`: shigar da `Term=reading1,reading2; Term2=reading` (karantawa yawanci a kana; ana iya barin `=reading`).

## Yanayin alamomin lokaci

- `none`: babu bayanin lokaci.
- `subtitle`: SRT da kiyasin lokacin farawa/ƙarewa na sassa (ba daidaitawa ta kalma ba).

## Decoder

Haas-ja-v1.5 yana amfani da TDT kaɗai; CTC ba ya samuwa.

## Dogayen fayiloli

`CHUNK_SECONDS` yana sarrafa tsawon sassa na ciki don dogayen fayiloli. An fi ba da shawarar ƙimar asali a mafi yawan lokuta.

## Fassarar harsuna da yawa na UI

Samfurin ASR da kansa na **Japananci ne kaɗai**. Fassarar README da Colab UI ta ƙunshi dukkan **harsuna 183 masu aiki na ISO 639 Set 1** (banda `sh` da aka daina amfani da shi).

Turanci (`en`) shi ne tushen fassara na asali. Japananci (`ja`) fassara ce da aka duba kuma aka kwafe ta zuwa `README.md`. Sauran harsuna 181 an fassara su daga Turanci.

## Bayanan kula

- Littafin yana tsayawa idan babu GPU.
- Gudu na farko yana sauke NeMo da samfurin (~1.29 GB).
- Ana sarrafa dogon sauti a sassa na ciki, wanda zai iya shafar ganewa a iyakoki.

## Tushen asali da samarwa

Tushen canonical da za a iya fassara:

```text
source/README.en.md
notebooks/Haas_Japanese_Colab_en.ipynb
```

`locales/en.json` shi ne kwafin asali da aka daidaita. Ana kula da Japananci a `locales/ja.json`.

```bash
python scripts/sync_from_english.py
python scripts/build_languages.py
python scripts/build_notebooks.py
python scripts/build_readmes.py
python scripts/check_repository.py
```

Kula da fassarori ya rabu da CI na yau da kullun.

## Lasisi

Wannan ma'ajiya tana ƙarƙashin lasisin MIT. Ba a sake rarraba samfurin Third Intelligence anan ba kuma yana ƙarƙashin **Apache-2.0**. Sauran kayan aikin ɓangare na uku suna riƙe da nasu lasisin.
