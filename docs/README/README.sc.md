# Haas Japanese Colab

Cuadernu Google Colab pro transcrìere àudio e vìdeo in giaponesu cun **Haas-ja-v1.5** de Third Intelligence.

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/piccoripico/haas-ja-colab/blob/main/notebooks/Haas_Japanese_Colab_sc.ipynb)

## Funtzionalidades

- **De badas:** Funtzionat in sa GPU de badas de Google Colab.
- **ASR giaponesu:** Impreat [`third-intelligence/Haas-ja-v1.5`](https://huggingface.co/third-intelligence/Haas-ja-v1.5) (~0.63B paràmetros) cun resistèntzia mezorada a su rimore e puntegiadura.
- **Istiles de essida:** Càmbia intre `intended` (predefinidu) e `verbatim`.
- **Modalidade focus:** Fruni unu tretu de riferimentu (0.5–60 s) de unu faeddadori pro ti cuntzentrare subra de isse cando sas boghes si subraponent.
- **Vocabulàriu personalizadu:** Afortiat nùmenes e tèrmines tècnicos cun leturas optzionales.
- **Motore lestru optzionale:** `USE_FAST_ENGINE` est `False` comente predefinidu; ativa pro esecutziones longas o lotes (~2 minutos prima compilatzione in Colab T4).
- **Marcas de tempus e sutatìtulos:** `subtitle` generat SRT cun làcanas aprossimadas de segmentos; `none` disativat su tempus.
- **File longos:** Elaborat fintzas file longos de àudio e vìdeo.
- **Suportu Google Drive:** Càrriga diretamente o leghe dae Google Drive; su ZIP de essida si podet sarvare in Drive.
- **Essidas mùltiplas:** TXT, Markdown, JSON, CSV, XLSX, SRT, manifest e ZIP.

## Impreu

1. Sèbera `INPUT_MODE` in **1. Settings** e càmbia àteras impostatziones si serbit.
2. Sèbera **Runtime → Run all**.
3. Cun `INPUT_MODE = "upload"`, sèbera sos file in **2. File selection / Google Drive mount**.
4. Su ZIP de essida benit iscarrigadu automaticamente a sa fine.

## Istile de essida, modalidade focus e vocabulàriu personalizadu

- `OUTPUT_STYLE`: `intended` (predefinidu) dat testu lìmpiu chene paràulas de prenimentu; `verbatim` transcriet paràula pro paràula.
- `USE_FAST_ENGINE`: ativat `haas_asr.fast.accelerate(model)` cando est `True` (`False` predefinidu).
- `ENABLE_FOCUS_MODE` / `FOCUS_SPEAKER_PATH`: lassa bòidu pro carrigare 0.5–60 s in sa setzione 2 o ìndica unu caminu in MyDrive (o assolutu).
- `CUSTOM_VOCABULARY`: inserta `Term=reading1,reading2; Term2=reading` (leturas de sòlitu in kana; `=reading` est optzionale).

## Modalidades de marca de tempus

- `none`: peruna informatzione de tempus.
- `subtitle`: SRT cun tempos aprossimados de incumintzu/fine de segmentos (no a livellu de paràula).

## Decodificadore

Haas-ja-v1.5 impreat solu TDT; CTC no est disponìbile.

## File longos

`CHUNK_SECONDS` controllat sa durada de sos segmentos internos pro file longos. Su valore predefinidu est cussigiadu in sa prus parte de sos casos.

## Interfache localizada

Su modellu ASR etotu est **solu pro su giaponesu**. Sa localizatzione de README e Colab UI còberit totu sas **183 limbas ativas de ISO 639 Set 1** (`sh` esclùdida).

S'inglesu (`en`) est sa fonte canònica de tradutzione. Su giaponesu (`ja`) est una tradutzione revisionada e copiada comente `README.md`. Sas àteras 181 limbas sunt traduidas dae s'inglesu.

## Notas

- Su cuadernu si firmat si no b'at GPU disponìbile.
- Sa prima esecutzione iscàrrigat NeMo e su modellu (~1.29 GB).
- S'àudio longu est elaboradu in segmentos internos, chi podet influentzare su reconnoschimentu a sas làcanas.

## Fonte canònica e generatzione

Fontes canònicas chi si podent tradùere:

```text
source/README.en.md
notebooks/Haas_Japanese_Colab_en.ipynb
```

`locales/en.json` est sa còpia canònica sincronizada. Su giaponesu est mantènnidu in `locales/ja.json`.

```bash
python scripts/sync_from_english.py
python scripts/build_languages.py
python scripts/build_notebooks.py
python scripts/build_readmes.py
python scripts/check_repository.py
```

Su mantenimentu de sas tradutziones est separadu dae sa CI ordinària.

## Litzèntzia

Custu depòsitu est suta sa litzèntzia MIT. Su modellu Third Intelligence no est ridistribuidu inoghe e est suta **Apache-2.0**. Sas dipendèntzias de tertzos mantenent sas litzèntzias issoro.
