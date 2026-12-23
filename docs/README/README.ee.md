# Haas Japanese Colab

Google Colab agbalẽ si tsɔa Third Intelligence **Haas-ja-v1.5** ŋlɔa Japangbe me gbeɖiɖi kple video.

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/piccoripico/haas-ja-colab/blob/main/notebooks/Haas_Japanese_Colab_ee.ipynb)

## Nɔnɔme veviwo

- **Faa:** Ewɔa dɔ le Google Colab GPU runtime faa dzi.
- **Japangbe ASR:** Ezãa [`third-intelligence/Haas-ja-v1.5`](https://huggingface.co/third-intelligence/Haas-ja-v1.5) (~0.63B parameters).
- **Nuŋɔŋlɔ mɔnuwo:** Trɔ le `intended` (gbãtɔ) kple `verbatim` dome.
- **Focus mode:** Tsɔ nuƒola ɖeka ƒe 0.5–60 s gbeɖiɖi kpɔɖeŋu kpe ɖe eŋu.
- **Ŋutɔ ƒe nyagɔmeɖegbalẽ:** Do ŋusẽ ŋkɔwo kple dɔwɔnyawo.
- **Dɔwɔmɔ̃ kabakaba (tiametɔ):** `USE_FAST_ENGINE` nye `False` le gɔmedzedze; le Colab T4 dzi la, compilation gbãtɔ xɔa ~2 minit.
- **Ɣeyiɣi dzesiwo kple subtitles:** `subtitle` wɔa SRT; `none` tsia ɣeyiɣi.
- **Faɛl didiwo:** Ewɔa dɔ le gbeɖiɖi kple video faɛl didiwo ŋu.
- **Google Drive kpekpeɖeŋu:** Da faɛl ɖe dzi tẽe alo xlẽ tso Google Drive; woate ŋu adzra ZIP ɖo ɖe Drive dzi.
- **Nuŋɔŋlɔ geɖewo:** TXT, Markdown, JSON, CSV, XLSX, SRT, manifest kple ZIP.

## Ale si woazãe

1. Tia `INPUT_MODE` le **1. Settings** me.
2. Tia **Runtime → Run all**.
3. Kple `INPUT_MODE = "upload"`, tia faɛlwo le **2. File selection / Google Drive mount**.
4. ZIP aɖiɖi le eɖokui si ne dɔa wu enu.

## Nuŋɔŋlɔ mɔnu, focus mode, kple nyagɔmeɖegbalẽ

- `OUTPUT_STYLE`: `intended` (gbãtɔ) naa nuŋɔŋlɔ dzadzɛ; `verbatim` ŋlɔa nusianu abe ale si wogblɔe ene.
- `USE_FAST_ENGINE`: ne enye `True` la, eʋua `haas_asr.fast.accelerate(model)` (`False` le gɔmedzedze).
- `ENABLE_FOCUS_MODE` / `FOCUS_SPEAKER_PATH`: gblẽe ƒuƒlu be nàda 0.5–60 s ɖe dzi le akpa 2, alo ŋlɔ MyDrive mɔ.
- `CUSTOM_VOCABULARY`: ŋlɔ `Term=reading1,reading2; Term2=reading` (`=reading` tiatia).

## Ɣeyiɣi dzesi mɔnuwo

- `none`: ɣeyiɣi nyatakaka aɖeke meli o.
- `subtitle`: SRT kple akpawo ƒe gɔmedzedze/nuwuwu ɣeyiɣi.

## Decoder

Haas-ja-v1.5 zãa TDT ko; CTC meli o.

## Faɛl didiwo

`CHUNK_SECONDS` ɖoa akpawo ƒe didime. Gɔmedzedze xexlẽme nyo wu zi geɖe.

## Gbegbɔgblɔ geɖe UI

ASR mɔɖel la ŋutɔ nye **Japangbe ko**. README kple Colab UI kpe ɖe **183 ISO 639 Set 1 gbegbɔgblɔ** katã ŋu (`sh` mele eme o).

Eŋlisigbe (`en`) nye gɔmeɖeɖe dzɔtsoƒe vevitɔ. Japangbe (`ja`) nye gɔmeɖeɖe si wodzro me eye wotsɔe wɔ `README.md`. Gbegbɔgblɔ 181 mamlɛawo nye gɔmeɖeɖe tso Eŋlisigbe me.

## Nuxlɔ̃amewo

- Ne GPU meli o la agbalẽa atɔ.
- Gɔmedzedze gbãtɔ ɖiɖia NeMo kple ~1.29 GB mɔɖel.
- Womaa gbeɖiɖi didi me ɖe akpawo me.

## Dzɔtsoƒe vevitɔ kple wɔwɔ

Nukpɔkpɔ gã siwo wòate ŋu aɖe gbe me:

```text
source/README.en.md
notebooks/Haas_Japanese_Colab_en.ipynb
```

`locales/en.json` nye Eŋlisigbe dzɔtsoƒe; `locales/ja.json` nye Japangbe gɔmeɖeɖe si wodzro me.

```bash
python scripts/sync_from_english.py
python scripts/build_languages.py
python scripts/build_notebooks.py
python scripts/build_readmes.py
python scripts/check_repository.py
```

Gɔmeɖeɖe dzikpɔkpɔ to vovo tso CI gbɔ.

## Mɔɖegbalẽ

Dzraɖoƒe sia le MIT License te. Womenɔa Third Intelligence ƒe model la mam le afisia o, eye wòle **Apache-2.0** te. Dɔwɔnu bubuwo kplɔa wo ŋutɔwo ƒe mɔɖegbalẽwo ɖo.
