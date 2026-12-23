# Haas Japanese Colab

Lioar-noteyn Google Colab dy aascreeu sheean as feeshan Shapaanagh lesh **Haas-ja-v1.5** veih Third Intelligence.

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/piccoripico/haas-ja-colab/blob/main/notebooks/Haas_Japanese_Colab_gv.ipynb)

## Troyn

- **Nastee:** Roie er GPU nastee Google Colab.
- **ASR Shapaanagh:** Jannoo ymmyd jeh [`third-intelligence/Haas-ja-v1.5`](https://huggingface.co/third-intelligence/Haas-ja-v1.5) (~0.63B paramederyn).
- **Agyn asschur:** Caghlaa eddyr `intended` (roie-reih) as `verbatim`.
- **Mod focus:** Cur sampleyr 0.5–60 s jeh un loayreyder dy chur yn aascreeu er ny lomarcan.
- **Fockleyr persoonagh:** Niartaghey ennymyn as focklyn çhaghnoil.
- **Jeshaght leah reihagh:** Ta `USE_FAST_ENGINE` `False` myr roie-reih; er Colab T4 ta'n chied çhaglym goaill ~2 vinnid.
- **Stampyn traa as fo-hiddlyn:** Ta `subtitle` croo SRT; ta `none` dooney traa.
- **Coadanyn liauyrey:** Obbraghey er coadanyn liauyrey sheean as feeshan.
- **Pohlldey Google Drive:** Laad seose dy jeeragh ny lhaih veih Google Drive; foddee ZIP ve sauçhit ayns Drive.
- **Ymmodee asschuryn:** TXT, Markdown, JSON, CSV, XLSX, SRT, manifest as ZIP.

## Ymmyd

1. Reih `INPUT_MODE` ayns **1. Settings**.
2. Reih **Runtime → Run all**.
3. Lesh `INPUT_MODE = "upload"`, reih coadanyn ayns **2. File selection / Google Drive mount**.
4. Ta'n ZIP laadit neose dy seyr lurg obbyr.

## Ag asschur, mod focus as fockleyr persoonagh

- `OUTPUT_STYLE`: `intended` (roie-reih) teks glen; `verbatim` myr v'eh loayrit.
- `USE_FAST_ENGINE`: foshil `haas_asr.fast.accelerate(model)` tra `True` (`False` myr roie-reih).
- `ENABLE_FOCUS_MODE` / `FOCUS_SPEAKER_PATH`: faag follym dy laadey seose 0.5–60 s ayns ayrn 2 ny cur cassan fo MyDrive.
- `CUSTOM_VOCABULARY`: screeu `Term=reading1,reading2; Term2=reading` (`=reading` reihagh).

## Moddyn stampyn traa

- `none`: gyn fys traa.
- `subtitle`: SRT lesh traa garroo meeryn.

## Deechodeyr

Cha nel Haas-ja-v1.5 jannoo ymmyd agh jeh TDT; cha nel CTC ry-gheddyn.

## Coadanyn liauyrey

Ta `CHUNK_SECONDS` stiurey lhiurid ny meeryn sthie. Ta'n roie-reih coyrlit dy cadjin.

## Eaghtyr çhengaghyn

Ta'n cummey ASR hene **son Shapaanish ny lomarcan**. Ta çhyndaa README as Colab UI coodaghey **183 çhengaghyn bio ISO 639 Set 1** (`sh` faagit magh).

She Baarle (`en`) y bun-choyrtys. She Shapaanish (`ja`) çhyndaa scrutit ta copyit myr `README.md`. Ta ny 181 çhengaghyn elley çhyndaait veih'n Vaarle.

## Noteyn

- Ta'n lioar-noteyn shassoo mannagh vel GPU ayn.
- Ta'n chied roie laadey neose NeMo as y cummey (~1.29 GB).
- Ta sheean liauyr goll er obbraghey ayns meeryn sthie.

## Bun-choyrtys as croo

Bunyn canonical ry çhyndaa:

```text
source/README.en.md
notebooks/Haas_Japanese_Colab_en.ipynb
```

`locales/en.json` y bun-choyrtys; `locales/ja.json` y çhyndaa Shapaanagh scrutit.

```bash
python scripts/sync_from_english.py
python scripts/build_languages.py
python scripts/build_notebooks.py
python scripts/build_readmes.py
python scripts/check_repository.py
```

Ta freayll çhyndaa scarrit veih CI cadjin.

## Kied

Ta'n stoyr shoh fo kiedoonys MIT. Cha nel modyl Third Intelligence goll er aarheynn ayns shoh as t'eh fo **Apache-2.0**. Ta ny kiedoonysyn oc hene ec co-oltyn elley.
