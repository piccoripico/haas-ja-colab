# Haas Japanese Colab

Buku ya Google Colab yo tsala mpfumawulo na vhidiyo ya Xijapani hi **Haas-ja-v1.5** ya Third Intelligence.

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/piccoripico/haas-ja-colab/blob/main/notebooks/Haas_Japanese_Colab_ts.ipynb)

## Swihlawulekisi

- **Mahala:** Yi tirha eka GPU runtime ya mahala ya Google Colab.
- **ASR ya Xijapani:** Yi tirhisa [`third-intelligence/Haas-ja-v1.5`](https://huggingface.co/third-intelligence/Haas-ja-v1.5) (~0.63B parameters) leyi nga na vuswikoti lebyi antswisiweke byo lwa na pongo na swikoweto swo tsala.
- **Switayele swo humesa:** Hlawula exikarhi ka `intended` (ya ntolovelo) na `verbatim`.
- **Focus mode:** Nghenisa mpfumawulo wa xikombiso (0.5–60 s) wa muvulavuri un'we ku kongoma eka yena loko marito ya hlangana.
- **Xihlamusela-marito xa wena:** Tiyisa mavito na marito ya xithekiniki hi tindlela to hlaya.
- **Injini yo hatlisa (yo hlawula):** `USE_FAST_ENGINE` i `False` eku sunguleni; yi pfule eka mintirho yo leha kumbe yo tala (~timinete ti 2 compilation yo sungula eka Colab T4).
- **Swikoweto swa nkarhi na ti-subtitle:** `subtitle` yi endla SRT hi mindzelekano yo ringanyetiwa; `none` yi pfala nkarhi.
- **Tifayela to leha:** Yi seketela na tifayela to leha ta mpfumawulo na vhidiyo.
- **Nseketelo wa Google Drive:** Rhumela hi ku kongoma kumbe u hlaya ku suka eka Google Drive; ZIP yi nga hlayisiwa eka Drive.
- **Swihumelo swo tala:** TXT, Markdown, JSON, CSV, XLSX, SRT, manifest na ZIP.

## Matirhiselo

1. Hlawula `INPUT_MODE` eka **1. Settings** kutani u cinca swin'wana loko swi laveka.
2. Hlawula **Runtime → Run all**.
3. Hi `INPUT_MODE = "upload"`, hlawula tifayela eka **2. File selection / Google Drive mount**.
4. ZIP yi ta kokiwa hi yoxe loko ntirho wu hela.

## Xitayele xo humesa, focus mode na xihlamusela-marito

- `OUTPUT_STYLE`: `intended` (ya ntolovelo) tsalwa ro basa; `verbatim` rito hi rito.
- `USE_FAST_ENGINE`: loko yi ri `True`, yi pfula `haas_asr.fast.accelerate(model)` (`False` eku sunguleni).
- `ENABLE_FOCUS_MODE` / `FOCUS_SPEAKER_PATH`: siya ku nga ri na nchumu ku rhumela 0.5–60 s eka xiphemu xa 2 kumbe u tsala ndlela eka MyDrive.
- `CUSTOM_VOCABULARY`: nghenisa `Term=reading1,reading2; Term2=reading` (ku hlaya hakanyingi ku le ka kana; `=reading` a swi bohi).

## Tindlela ta swikoweto swa nkarhi

- `none`: a ku na mahungu ya nkarhi.
- `subtitle`: SRT leyi nga na minkarhi yo ringanyetiwa yo sungula/ku hela ya swiphemu (ku nga ri rito hi rito).

## Decoder

Haas-ja-v1.5 yi tirhisa TDT ntsena; CTC a yi kona.

## Tifayela to leha

`CHUNK_SECONDS` yi lawula ku leha ka swiphemu endzeni. Nhlayo ya ntolovelo yi bumabumeriwa hakanyingi.

## UI ya tindzimi to tala

Model ya ASR hi yoxe i ya **Xijapani ntsena**. Vuhundzuluxeri bya README na Colab UI byi katsa **tindzimi hinkwato ta 183 leti tirhaka ta ISO 639 Set 1** (handle ka `sh`).

Xinghezi (`en`) i xihlovo lexikulu xa vuhundzuluxeri. Xijapani (`ja`) i vuhundzuluxeri lebyi kamberiweke naswona byi kopiwa tanihi `README.md`. Tindzimi tin'wana ta 181 ti hundzuluxeriwile ku suka eka Xinghezi.

## Xiya

- Buku yi ta yima loko ku nga ri na GPU.
- Ntirho wo sungula wu koka NeMo na model (~1.29 GB).
- Mpfumawulo wo leha wu tirhiwa hi swiphemu endzeni.

## Xihlovo lexikulu na ku endla

Swihlovo swa nkoka leswi hundzuluxekaka:

```text
source/README.en.md
notebooks/Haas_Japanese_Colab_en.ipynb
```

`locales/en.json` i kopi ya xihlovo. Xijapani xi hlayisiwa eka `locales/ja.json`.

```bash
python scripts/sync_from_english.py
python scripts/build_languages.py
python scripts/build_notebooks.py
python scripts/build_readmes.py
python scripts/check_repository.py
```

Ku hlayisa vuhundzuluxeri swi hambanisiwile na CI ya ntolovelo.

## Layisense

Vuhlayiselo lebyi byi le hansi ka Layisense ya MIT. Model ya Third Intelligence a yi hangalasiwi nakambe laha naswona yi le hansi ka **Apache-2.0**. Switirhisiwa swin'wana swi hlayisa tilayisense ta swona.
