# Haas Japanese Colab

Google Colab qillqana mayt'u japonés rimaypi audio hinallataq video qillqanapaq **Haas-ja-v1.5** Third Intelligence-pa modelonwan.

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/piccoripico/haas-ja-colab/blob/main/notebooks/Haas_Japanese_Colab_qu.ipynb)

## Ruwayninkuna

- **Mana qullqiyuq:** Google Colab-pa mana qullqiyuq GPU runtime-ninpi llamk'an.
- **Japonés ASR:** [`third-intelligence/Haas-ja-v1.5`](https://huggingface.co/third-intelligence/Haas-ja-v1.5) (~0.63B parámetros) aswan allin ch'aqwa hark'ayniyuq qillqa unanchakunawan llamk'achin.
- **Lluqsiy rikch'aykuna:** Akllay `intended` (qallariymanta) hinallataq `verbatim` chawpipi.
- **Focus mode:** Huk rimaqllap 0.5–60 s tupanachiq uyarinanta churay kunkakuna chaqrukaptin payllapi yuyayta churanapaq.
- **Kikiykip simi taqiyki:** Sutikunata técnico simikunatapas ñawiriykunawan kallpachay.
- **Utqaylla motor (akllanapaq):** `USE_FAST_ENGINE` qallariypi `False`; suni utaq achka llamk'aykunapaq kichariy (~2 minuto ñawpaq compilación Colab T4-pi).
- **Pacha unanchakuna hinallataq subtítulos:** `subtitle` t'aqakunap qaylla pachankunawan SRT ruran; `none` pachata wañuchin.
- **Suni willañiqikuna:** Suni audio hinallataq video willañiqikunatapas llamk'an.
- **Google Drive yanapay:** Chiqalla wichariy utaq Google Drive-manta ñawiriy; ZIP-qa Drive-pi waqaychasqa kanman.
- **Achka lluqsiykuna:** TXT, Markdown, JSON, CSV, XLSX, SRT, manifest hinallataq ZIP.

## Imayna llamk'achiy

1. **1. Settings** nisqapi `INPUT_MODE` akllay, munasqa kaptinqa huk churaykunata allichay.
2. **Runtime → Run all** akllay.
3. `INPUT_MODE = "upload"` nisqawan **2. File selection / Google Drive mount** nisqapi willañiqikunata akllay.
4. Llamk'ay tukukuptinqa ZIP kikillanmanta uraykun.

## Lluqsiy rikch'ay, focus mode hinallataq simi taqi

- `OUTPUT_STYLE`: `intended` (qallariymanta) ch'uya qillqa; `verbatim` simimanta simiman.
- `USE_FAST_ENGINE`: `True` kaptin `haas_asr.fast.accelerate(model)` kicharin (`False` qallariypi).
- `ENABLE_FOCUS_MODE` / `FOCUS_SPEAKER_PATH`: ch'usaqta saqiy 2 kaq t'aqapi 0.5–60 s wicharinapaq, utaq MyDrive ñanta qillqay.
- `CUSTOM_VOCABULARY`: `Term=reading1,reading2; Term2=reading` qillqay (ñawiriykuna kana-pi; `=reading` akllanapaq).

## Pacha unancha rikch'aykuna

- `none`: mana pacha willakuyniyuq.
- `subtitle`: SRT t'aqakunap qaylla qallariy/tukukuy pachankunawan (manam sapa simimantachu).

## Decodificador

Haas-ja-v1.5qa TDT-llata llamk'achin; CTC mana kanchu.

## Suni willañiqikuna

`CHUNK_SECONDS` suni willañiqikunap ukunpi t'aqankunap pachanta kamachin. Achka kutipi qallariymanta chani aswan allin.

## Achka simiyuq UI

ASR modeloqa **japonés simillapaqmi**. README hinallataq Colab UI t'ikrayqa tukuy **183 kawsaq ISO 639 Set 1 simikunata** (`sh` mana yupasqa) qatapan.

Inglés (`en`) qallariy t'ikray pukyum. Japonés (`ja`) qhawasqa t'ikraymi, `README.md` hinam churasqa. Huk 181 simikunaqa inglés-manta t'ikrasqam.

## Yuyarinapaq

- GPU mana kaptinqa mayt'uqa sayan.
- Ñawpaq kutipi NeMo hinallataq modelo (~1.29 GB) uraykachin.
- Suni uyarinaqa ukunpi t'aqakunapi llamk'asqa.

## Qallariy pukyu hinallataq ruray

Tikray atina ñawpaq pukyukuna:

```text
source/README.en.md
notebooks/Haas_Japanese_Colab_en.ipynb
```

`locales/en.json` qallariy pukyu; `locales/ja.json` qhawasqa japonés t'ikray.

```bash
python scripts/sync_from_english.py
python scripts/build_languages.py
python scripts/build_notebooks.py
python scripts/build_readmes.py
python scripts/check_repository.py
```

T'ikray waqaychayqa sapa p'unchaw CI-manta rakisqam.

## Licencia

Kay repositorioqa MIT licencia urapi kachkan. Third Intelligence modeloqa manam kaypi hukmanta rakisqachu, **Apache-2.0** urapi kachkan. Wak yanapaqkunaqa kikinpa licenciankunata waqaychanku.
