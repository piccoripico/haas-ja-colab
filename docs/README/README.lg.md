# Haas Japanese Colab

Ekitabo kya Google Colab eky'okuwandiika amaloboozi ne vidiyo mu Lujapani nga okozesa **Haas-ja-v1.5** eya Third Intelligence.

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/piccoripico/haas-ja-colab/blob/main/notebooks/Haas_Japanese_Colab_lg.ipynb)

## Ebikikola eky'enjawulo

- **Bwereere:** Kikolera ku GPU runtime ey'obwereere eya Google Colab.
- **ASR y'Olujapani:** Ekozesezza [`third-intelligence/Haas-ja-v1.5`](https://huggingface.co/third-intelligence/Haas-ja-v1.5) (~0.63B parameters) erina obusobozi obulungi okulwanyisa leekaana n'obubonero bw'okuwandiika.
- **Enkola z'okufulumya:** Kyusa wakati wa `intended` (enkomerero) ne `verbatim`.
- **Focus mode:** Teekamu eddoboozi ettono (0.5–60 s) ery'omwogezi omu okussa essira ku ye yekka.
- **Enkuluze ey'obuntu:** Nyweza amannya n'ebigambo eby'ekikugu.
- **Yingini ey'amangu (ey'okwerondera):** `USE_FAST_ENGINE` eba `False` ku ntandikwa; ku Colab T4 okutegeka okusooka kutwala eddakiika ~2.
- **Obubonero bw'obudde ne subtitles:** `subtitle` ekola SRT; `none` eggalawo obudde.
- **Fayiro empanvu:** Ekola ne ku fayiro empanvu ez'amaloboozi ne vidiyo.
- **Obuyambi bwa Google Drive:** Tekayo butereevu oba soma okuva mu Google Drive; ZIP esobola okuterekebwa mu Drive.
- **Ebifulumizibwa bingi:** TXT, Markdown, JSON, CSV, XLSX, SRT, manifest ne ZIP.

## Engeri y'okukikozesa

1. Londa `INPUT_MODE` mu **1. Settings** era okyuse enteekateeka endala bw'oba okwetaaga.
2. Londa **Runtime → Run all**.
3. Nga `INPUT_MODE = "upload"`, londa fayiro mu **2. File selection / Google Drive mount**.
4. ZIP ey'ebivuddemu ewanulwa yokka ng'omulimu guwedde.

## Enkola y'okufulumya, focus mode n'enkuluze ey'obuntu

- `OUTPUT_STYLE`: `intended` (enkomerero) ekola ekiwandiiko ekiyonjo; `verbatim` ewandiika buli kigambo nga bwe kyayogerwa.
- `USE_FAST_ENGINE`: bw'eba `True` eggulawo `haas_asr.fast.accelerate(model)` (`False` ku ntandikwa).
- `ENABLE_FOCUS_MODE` / `FOCUS_SPEAKER_PATH`: leka nga temuli kantu okutekayo 0.5–60 s mu kitundu 2, oba wandiika ekkubo mu MyDrive.
- `CUSTOM_VOCABULARY`: wandiika `Term=reading1,reading2; Term2=reading` (`=reading` si kya tteeka).

## Enkola z'obubonero bw'obudde

- `none`: tewali bubaka bwa budde.
- `subtitle`: SRT n'obudde obuteeberezebwa bw'ebitundu.

## Decoder

Haas-ja-v1.5 ekozesa TDT yokka; CTC tekola.

## Fayiro empanvu

`CHUNK_SECONDS` efuga obuwanvu bw'ebitundu munda. Omuwendo ogw'entandikwa gwe gusinga okusemba.

## UI y'ennimi nnyingi

Model ya ASR yennyini ya **Lujapani lwokka**. Enkyusa ya README ne Colab UI ekoleddwa mu **nnimi 183 ezikola eza ISO 639 Set 1** (`sh` teliimu).

Olungereza (`en`) lwe nsibuko y'enkyusa. Olujapani (`ja`) nkyusa eyakeberebwa era y'efuuka `README.md`. Ennimi 181 endala zikyusiddwa okuva mu Lungereza.

## Eby'okumanya

- Ekitabo kiyimirira bw'oba tolina GPU.
- Omulundi ogusooka guwanula NeMo ne model (~1.29 GB).
- Eddoboozi eddene likolebwako mu bitundu munda.

## Ensibuko n'okukola

Ensibuko ennene ez’okuvvuunula:

```text
source/README.en.md
notebooks/Haas_Japanese_Colab_en.ipynb
```

`locales/en.json` y'ensibuko; `locales/ja.json` y'enkyusa y'Olujapani eyakeberebwa.

```bash
python scripts/sync_from_english.py
python scripts/build_languages.py
python scripts/build_notebooks.py
python scripts/build_readmes.py
python scripts/check_repository.py
```

Okulabirira enkyusa kwawuliddwa ku CI eya bulijjo.

## Layisinsi

Etterekero lino liri wansi wa layisinsi ya MIT. Model ya Third Intelligence teyongerwa kusaasaanyizibwa wano era eri wansi wa **Apache-2.0**. Ebyetaagibwa ebirala bisigaza layisinsi zaabyo.
