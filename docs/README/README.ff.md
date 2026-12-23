# Haas Japanese Colab

Deftere Google Colab ngam winndude ojoo e wideyoo e ɗemngal Sapone e **Haas-ja-v1.5** mo Third Intelligence.

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/piccoripico/haas-ja-colab/blob/main/notebooks/Haas_Japanese_Colab_ff.ipynb)

## Fannuuji

- **Meere:** Ina golla e GPU runtime meere mo Google Colab.
- **ASR Sapone:** Ina huutoroo [`third-intelligence/Haas-ja-v1.5`](https://huggingface.co/third-intelligence/Haas-ja-v1.5) (~0.63B parameteer).
- **Sifaaji yaltugol:** Waylu hakkunde `intended` (fuɗɗoode) e `verbatim`.
- **Focus mode:** Waɗ ojoo yeru (0.5–60 s) mo kaaloowo gooto ngam winndude tan haala makko.
- **Saggitorde heeriinde:** Ɓeydu keɓtinol inɗe e kelme karallaagal.
- **Masin yaawɗo (cuɓagol):** `USE_FAST_ENGINE` ko `False` e fuɗɗoode; e Colab T4 compilation arandeere ina ƴetta fotde hojomaaji 2.
- **Maale waktu e subtitir:** `subtitle` ina sosa SRT; `none` ina udda waktu.
- **Piille juutɗe:** Ina waawi golloraade piille ojoo e wideyoo juutɗe.
- **Ballal Google Drive:** Yaltin piille walla tar e Google Drive; ZIP ina waawi moofteede e Drive.
- **Yaltugol keewngol:** TXT, Markdown, JSON, CSV, XLSX, SRT, manifest, e ZIP.

## No huutortee

1. Suɓo `INPUT_MODE` e **1. Settings**.
2. Suɓo **Runtime → Run all**.
3. E `INPUT_MODE = "upload"`, suɓo piille e **2. File selection / Google Drive mount**.
4. ZIP ina aawtoo e hoore mum caggal golle.

## Sifa yaltugol, focus mode e saggitorde heeriinde

- `OUTPUT_STYLE`: `intended` (fuɗɗoode) binndol laaɓtungol; `verbatim` no haaliraa nii.
- `USE_FAST_ENGINE`: so `True` ina uddita `haas_asr.fast.accelerate(model)` (`False` e fuɗɗoode).
- `ENABLE_FOCUS_MODE` / `FOCUS_SPEAKER_PATH`: accu meere ngam yaltinde 0.5–60 s e taƴre 2, walla hollu laawol MyDrive.
- `CUSTOM_VOCABULARY`: winndu `Term=reading1,reading2; Term2=reading` (`=reading` suɓaango).

## Sifaaji waktu

- `none`: alaa kabaaru waktu.
- `subtitle`: SRT e waktu puɗɗital/timmal peeje.

## Dekoder

Haas-ja-v1.5 ina huutoroo TDT tan; CTC alaa.

## Piille juutɗe

`CHUNK_SECONDS` ina laamoo njuuteendi peeje nder mum. Kiisol fuɗɗoode ina wasiyaa.

## UI e ɗemɗe keewɗe

Model ASR oo ko **ɗemngal Sapone tan**. Firo README e Colab UI ina huufna **ɗemɗe 183 ISO 639 Set 1** (`sh` ina yaltinaa).

Engele (`en`) ko iwdi firo adanndi. Sapone (`ja`) ko firo ƴeewtaango, ina huutoree e `README.md`. Ɗemɗe 181 goɗɗe ɗee firaama e Engele.

## Tesko

- Deftere ina daroo so GPU alaa.
- Golle arandeere ina aawtoo NeMo e model (~1.29 GB).
- Ojoo juutɗo ina peccitee e peeje nder mum.

## Iwdi adanndi e cosgol

Iwdiiji ɗi foti firteede:

```text
source/README.en.md
notebooks/Haas_Japanese_Colab_en.ipynb
```

`locales/en.json` ko natal iwdi; `locales/ja.json` ko firo Sapone ƴeewtaango.

```bash
python scripts/sync_from_english.py
python scripts/build_languages.py
python scripts/build_notebooks.py
python scripts/build_readmes.py
python scripts/check_repository.py
```

Toppitagol firo ina seerti e CI.

## Yamiroore

Ndii mooftirde woni ko e les yamiroore MIT. Model Third Intelligence renndintaake ɗoo kadi ina woni e les **Apache-2.0**. Kuutorɗe goɗɗe ina njogii yamirooje mum en.
