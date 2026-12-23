# Haas Japanese Colab

Kuatia Google Colab ohaívo audio ha video japonés ñe'ẽme **Haas-ja-v1.5** Third Intelligence mba'éva rupive.

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/piccoripico/haas-ja-colab/blob/main/notebooks/Haas_Japanese_Colab_gn.ipynb)

## Mba'épa ojapo

- **Reieténte:** Oiko Google Colab GPU runtime reietépe.
- **ASR japonés:** Oipuru [`third-intelligence/Haas-ja-v1.5`](https://huggingface.co/third-intelligence/Haas-ja-v1.5) (~0.63B parámetro).
- **Jehai reko:** Emoambue `intended` (ojeipuru ypýva) ha `verbatim` mbytépe.
- **Focus mode:** Emoĩ audio mbyky (0.5–60 s) peteĩ ñe'ẽhára mba'éva ohaívo chupe añoite.
- **Ñe'ẽndy mba'eteéva:** Emombarete téra ha ñe'ẽ técnico jeikuaa.
- **Motor pya'e (ojeiporavokuaáva):** `USE_FAST_ENGINE` ha'e `False` ypýpe; Colab T4-pe compilation peteĩha oipuru ~2 aravo'i.
- **Ára rechaukaha ha subtítulo:** `subtitle` ojapo SRT; `none` ombogue ára.
- **Archivo pukukuéra:** Omba'apo avei audio ha video pukukuérare.
- **Google Drive pytyvõ:** Ehupi derechoite térã emoñe'ẽ Google Drive-gui; ZIP ikatu oñeñongatu Drive-pe.
- **Heta ñesẽ:** TXT, Markdown, JSON, CSV, XLSX, SRT, manifest ha ZIP.

## Mba'éichapa ojepuru

1. Eiporavo `INPUT_MODE` **1. Settings**-pe.
2. Eiporavo **Runtime → Run all**.
3. `INPUT_MODE = "upload"` ndive, eiporavo archivo **2. File selection / Google Drive mount**-pe.
4. ZIP oguejy ijehegui opa rire.

## Jehai reko, focus mode ha ñe'ẽndy mba'eteéva

- `OUTPUT_STYLE`: `intended` (ypýpe) jehai potĩ; `verbatim` oje'ehagueichaite.
- `USE_FAST_ENGINE`: omyendy `haas_asr.fast.accelerate(model)` ha'érõ `True` (`False` ypýpe).
- `ENABLE_FOCUS_MODE` / `FOCUS_SPEAKER_PATH`: eheja nandi ehupi hag̃ua 0.5–60 s vorekue 2-pe térã emoĩ tape MyDrive-pe.
- `CUSTOM_VOCABULARY`: ehai `Term=reading1,reading2; Term2=reading` (`=reading` eiporavokuaa).

## Ára rechaukaha reko

- `none`: ndaipóri ára marandu.
- `subtitle`: SRT vorekue ñepyrũ/paha ára rupive.

## Decodificador

Haas-ja-v1.5 oipuru TDT añoite; CTC ndaipóri.

## Archivo pukukuéra

`CHUNK_SECONDS` omoĩ vorekue puku. Valor ypýpe iporãve py'ỹi.

## UI ñe'ẽ hetápe

Modelo ASR ha'e **japonés ñe'ẽme g̃uarã añoite**. README ha Colab UI oñembohasa **183 ñe'ẽ ISO 639 Set 1**-pe (`sh` ojeipe'a).

Inglés (`en`) ha'e ypykue ñembohasarã. Japonés (`ja`) ha'e ñembohasa ojehechajeyva'ekue ha oñemoĩ `README.md`-ramo. Ambue 181 ñe'ẽ oñembohasa inglés-gui.

## Marandu

- Kuatia opyta ndaipóriramo GPU.
- Peteĩha jey omboguejy NeMo ha modelo (~1.29 GB).
- Audio puku oñemboja'o vorekuekuérape.

## Ypykue ha apo

Ypykuéra canonical ikatúva oñembohasa ñe’ẽme:

```text
source/README.en.md
notebooks/Haas_Japanese_Colab_en.ipynb
```

`locales/en.json` ha'e ypykue; `locales/ja.json` ha'e japonés ñembohasa ojehechajeyva'ekue.

```bash
python scripts/sync_from_english.py
python scripts/build_languages.py
python scripts/build_notebooks.py
python scripts/build_readmes.py
python scripts/check_repository.py
```

Ñembohasa ñangareko ojei CI-gui.

## Licencia

Ko repositorio oĩ MIT licencia guýpe. Third Intelligence modelo ndojehepyme'ẽvéi ko'ápe ha oĩ **Apache-2.0** guýpe. Ambue tembipuru oguereko i-licencia tee.
