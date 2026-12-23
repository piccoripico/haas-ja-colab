# Haas Japanese Colab

Leabhar nótaí Google Colab chun fuaim agus físeán Seapáinise a thras-scríobh le **Haas-ja-v1.5** ó Third Intelligence.

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/piccoripico/haas-ja-colab/blob/main/notebooks/Haas_Japanese_Colab_ga.ipynb)

## Gnéithe

- **Saor in aisce:** Ritheann sé ar GPU saor in aisce Google Colab.
- **ASR Seapáinise:** Úsáideann sé [`third-intelligence/Haas-ja-v1.5`](https://huggingface.co/third-intelligence/Haas-ja-v1.5) (~0.63B paraiméadar) le friotaíocht fheabhsaithe i gcoinne torainn agus poncaíocht.
- **Stíleanna aschuir:** Athraigh idir `intended` (réamhshocrú) agus `verbatim`.
- **Mód fócais:** Cuir gearrthóg thagartha 0.5–60 s de chainteoir amháin ar fáil chun díriú air nuair a fhorluíonn guthanna.
- **Stór focal saincheaptha:** Treisigh ainmneacha agus téarmaí teicniúla le léamha roghnacha.
- **Inneall tapa roghnach:** Tá `USE_FAST_ENGINE` socraithe go `False` mar réamhshocrú; cumasaigh do rití fada nó baisce (~2 nóiméad don chéad tiomsú ar Colab T4).
- **Stampaí ama agus fotheidil:** Gineann `subtitle` SRT le teorainneacha garbh de chodanna; díchumasaíonn `none` an t-am.
- **Comhaid fhada:** Próiseálann sé comhaid fhada fuaime agus físe freisin.
- **Tacaíocht Google Drive:** Uaslódáil go díreach nó léigh ó Google Drive; is féidir an ZIP aschuir a shábháil i Drive.
- **Aschuir iomadúla:** TXT, Markdown, JSON, CSV, XLSX, SRT, manifest agus ZIP.

## Úsáid

1. Roghnaigh `INPUT_MODE` i **1. Settings** agus coigeartaigh socruithe eile más gá.
2. Roghnaigh **Runtime → Run all**.
3. Le `INPUT_MODE = "upload"`, roghnaigh comhaid i **2. File selection / Google Drive mount**.
4. Íoslódáltar an ZIP aschuir go huathoibríoch tar éis próiseála.

## Stíl aschuir, mód fócais agus stór focal saincheaptha

- `OUTPUT_STYLE`: Tugann `intended` (réamhshocrú) téacs glan gan fhocail líonta; tras-scríobhann `verbatim` gach focal go litriúil.
- `USE_FAST_ENGINE`: cumasaíonn sé `haas_asr.fast.accelerate(model)` nuair is `True` (`False` mar réamhshocrú).
- `ENABLE_FOCUS_MODE` / `FOCUS_SPEAKER_PATH`: fág bán chun gearrthóg 0.5–60 s a uaslódáil i rannóg 2 nó cuir cosán faoi MyDrive (nó cosán iomlán) ar fáil.
- `CUSTOM_VOCABULARY`: cuir isteach `Term=reading1,reading2; Term2=reading` (léamha i kana de ghnáth; is féidir `=reading` a fhágáil ar lár).

## Móid stampa ama

- `none`: gan eolas ama.
- `subtitle`: SRT le hamanna tosaigh/deiridh garbh do chodanna (ní ailíniú ar leibhéal an fhocail).

## Díchódóir

Úsáideann Haas-ja-v1.5 TDT amháin; níl CTC ar fáil.

## Comhaid fhada

Rialaíonn `CHUNK_SECONDS` fad na gcodanna inmheánacha do chomhaid fhada. Moltar an réamhshocrú sa chuid is mó de chásanna.

## Comhéadan logánaithe

Is don **tSeapáinis amháin** an tsamhail ASR féin. Clúdaíonn logánú README agus comhéadan Colab gach ceann de na **183 teanga ghníomhacha ISO 639 Set 1** (`sh` as feidhm eisiata).

Is é an Béarla (`en`) an fhoinse aistriúcháin chanónach. Is aistriúchán athbhreithnithe í an tSeapáinis (`ja`) agus cóipeáiltear í mar `README.md`. Aistrítear na 181 teanga eile ón mBéarla.

## Nótaí

- Stopann an leabhar nótaí mura bhfuil GPU ar fáil.
- Íoslódálann an chéad rith NeMo agus an tsamhail (~1.29 GB).
- Próiseáiltear fuaim fhada i gcodanna inmheánacha, rud a d'fhéadfadh tionchar a imirt ar aithint ag teorainneacha.

## Foinse chanónach agus giniúint

Foinsí canónacha is féidir a aistriú:

```text
source/README.en.md
notebooks/Haas_Japanese_Colab_en.ipynb
```

Is é `locales/en.json` an léargas canónach sioncronaithe. Coinnítear an tSeapáinis i `locales/ja.json`.

```bash
python scripts/sync_from_english.py
python scripts/build_languages.py
python scripts/build_notebooks.py
python scripts/build_readmes.py
python scripts/check_repository.py
```

Tá cothabháil aistriúchán scartha ó CI gnáth.

## Ceadúnas

Tá an stór seo ceadúnaithe faoin gCeadúnas MIT. Ní athdháiltear múnla Third Intelligence anseo agus tá sé faoi **Apache-2.0**. Coinníonn spleáchais tríú páirtí a gceadúnais féin.
