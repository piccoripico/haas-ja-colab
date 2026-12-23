# Haas Japanese Colab

Quadern de Google Colab per transcriure àudio i vídeo en japonès amb **Haas-ja-v1.5** de Third Intelligence.

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/piccoripico/haas-ja-colab/blob/main/notebooks/Haas_Japanese_Colab_ca.ipynb)

## Característiques

- **Gratuït:** Funciona a l'entorn GPU gratuït de Google Colab.
- **ASR en japonès:** Utilitza [`third-intelligence/Haas-ja-v1.5`](https://huggingface.co/third-intelligence/Haas-ja-v1.5), un model d'aproximadament 0.63B paràmetres amb millor resistència al soroll i puntuació.
- **Estils de sortida:** Canvieu entre `intended` (per defecte) i `verbatim`.
- **Mode d'enfocament:** Proporcioneu opcionalment un fragment de referència de 0.5–60 s d'un parlant per enfocar-hi la transcripció quan les veus se superposen.
- **Vocabulari personalitzat:** Potencieu noms i termes tècnics amb lectures opcionals.
- **Motor ràpid opcional:** `USE_FAST_ENGINE` és `False` per defecte; activeu-lo per a execucions llargues o per lots (~2 minuts per a la primera compilació a Colab T4).
- **Marques de temps i subtítols:** `subtitle` genera SRT amb marques aproximades dels límits dels fragments; `none` desactiva el temps.
- **Processament de fitxers llargs:** També processa fitxers llargs d'àudio i vídeo.
- **Compatibilitat amb Google Drive:** Pugeu fitxers directament o llegiu-los de Google Drive; el ZIP de sortida es pot desar a Drive.
- **Múltiples sortides:** TXT, Markdown, JSON, CSV, XLSX, SRT, manifest i ZIP.

## Ús

1. Trieu `INPUT_MODE` a **1. Settings** i ajusteu altres paràmetres si cal.
2. Seleccioneu **Runtime → Run all**.
3. Amb `INPUT_MODE = "upload"`, trieu els fitxers a **2. File selection / Google Drive mount**.
4. El ZIP de sortida es descarrega automàticament en acabar.

## Estil de sortida, mode d'enfocament i vocabulari personalitzat

- `OUTPUT_STYLE`: `intended` (per defecte) produeix text net sense falques ni reinicis; `verbatim` transcriu tot tal com s'ha dit.
- `USE_FAST_ENGINE`: activa `haas_asr.fast.accelerate(model)` quan és `True` (`False` per defecte).
- `ENABLE_FOCUS_MODE` / `FOCUS_SPEAKER_PATH`: deixeu `FOCUS_SPEAKER_PATH` buit per pujar un fragment de 0.5–60 s a la secció 2 o indiqueu una ruta dins MyDrive (o absoluta).
- `CUSTOM_VOCABULARY`: introduïu `Term=reading1,reading2; Term2=reading` (les lectures solen ser en kana; es pot ometre `=reading`).

## Modes de marca de temps

- `none`: sense informació de temps.
- `subtitle`: SRT amb temps aproximats d'inici/fi de fragment (no alineació per paraula).

## Descodificador

Haas-ja-v1.5 només utilitza TDT; CTC no està disponible.

## Fitxers llargs

`CHUNK_SECONDS` controla la durada dels fragments interns per a fitxers llargs. El valor per defecte és recomanable en la majoria dels casos.

## Interfície localitzada

El model ASR en si és **només per al japonès**. La localització del README i la interfície de Colab cobreix totes les **183 llengües actives d'ISO 639 Set 1** (`sh` exclosa).

L'anglès (`en`) és la font canònica de traducció. El japonès (`ja`) és una traducció revisada i es copia com a `README.md` principal. Les altres 181 llengües es tradueixen de l'anglès.

## Observacions

- El quadern s'atura si no hi ha GPU disponible.
- La primera execució descarrega NeMo i el model (~1.29 GB).
- L'àudio llarg es processa en fragments interns, fet que pot afectar el reconeixement als límits.

## Font canònica i generació

Fonts canòniques traduïbles:

```text
source/README.en.md
notebooks/Haas_Japanese_Colab_en.ipynb
```

`locales/en.json` és la instantània canònica sincronitzada. El japonès es manté a `locales/ja.json`.

```bash
python scripts/sync_from_english.py
python scripts/build_languages.py
python scripts/build_notebooks.py
python scripts/build_readmes.py
python scripts/check_repository.py
```

El manteniment de traduccions està separat de la CI ordinària.

## Llicència

Aquest repositori està llicenciat sota la llicència MIT. El model de Third Intelligence no es redistribueix aquí i es regeix per **Apache-2.0**. Les dependències de tercers conserven les seves pròpies llicències.
