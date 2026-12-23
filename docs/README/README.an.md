# Haas Japanese Colab

Cuaderno de Google Colab ta transcribir audio y video en chaponés con Third Intelligence **Haas-ja-v1.5**.

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/piccoripico/haas-ja-colab/blob/main/notebooks/Haas_Japanese_Colab_an.ipynb)

## Caracteristicas

- **De baldre:** Funciona en a GPU de baldre de Google Colab.
- **ASR en chaponés:** Emplega [`third-intelligence/Haas-ja-v1.5`](https://huggingface.co/third-intelligence/Haas-ja-v1.5), un modelo d'alto u baixo 0.63B parametros con millor resistencia a lo rudio y puntuación.
- **Estilos de salida:** Cambia entre `intended` (por defecto) y `verbatim`.
- **Modo enfoque:** Opcionalment proporciona un audio de referencia de 0.5–60 s d'un fablant ta enfocar-se en él cuan se superposan voces.
- **Vocabulario personalizau:** Refuerza nombres y termins tecnicos con lecturas opcionals.
- **Motor rapido opcional:** `USE_FAST_ENGINE` ye `False` por defecto; activa-lo ta procesos largos u lotes (uns 2 minutos de compilación inicial en Colab T4).
- **Marcas de tiempo y subtitols:** `subtitle` chenera SRT con tiempos aproximaus de bloques; `none` desactiva lo tiempo.
- **Fichers largos:** Tamién procesa fichers largos d'audio y video.
- **Soporte de Google Drive:** Puya fichers dreitament u leye-los dende Google Drive; o ZIP de salida puede alzar-se en Drive.
- **Multiples salidas:** TXT, Markdown, JSON, CSV, XLSX, SRT, manifest y ZIP.

## Uso

1. Triga `INPUT_MODE` en **1. Settings** y achusta atros parametros si cal.
2. Selecciona **Runtime → Run all**.
3. Con `INPUT_MODE = "upload"`, triga os fichers en **2. File selection / Google Drive mount**.
4. O ZIP de salida se descarga automaticament en rematar.

## Estilo de salida, modo enfoque y vocabulario personalizau

- `OUTPUT_STYLE`: `intended` (por defecto) chenera texto limpio sin moletiellas; `verbatim` transcribe tot tal como se diz.
- `USE_FAST_ENGINE`: activa `haas_asr.fast.accelerate(model)` cuan ye `True` (`False` por defecto).
- `ENABLE_FOCUS_MODE` / `FOCUS_SPEAKER_PATH`: cuan ye activau, deixa `FOCUS_SPEAKER_PATH` vuedo ta puyar 0.5–60 s en a sección 2 u indica una rota en MyDrive (u absoluta).
- `CUSTOM_VOCABULARY`: escribe `Term=reading1,reading2; Term2=reading` (`=reading` opcional).

## Modos de marca de tiempo

- `none`: sin información de tiempo.
- `subtitle`: SRT con tiempos aproximaus d'inicio/fin de bloque.

## Decodificador

Haas-ja-v1.5 nomás emplega TDT; CTC no ye disponible.

## Fichers largos

`CHUNK_SECONDS` controla a duración d'os bloques internos ta fichers largos. Se recomienda lo valor por defecto en a mayoría d'os casos.

## Interfaz localizada

O modelo ASR ye **nomás en chaponés**. A localización d'o README y a interfaz de Colab cubre os **183 idiomas activos d'ISO 639 Set 1** (`sh` excluiu).

L'anglés (`en`) ye a fuent canonica de traducción. O chaponés (`ja`) ye una traducción revisada y se copia como `README.md` principal. Os atros 181 idiomas se traducen dende l'anglés.

## Notas

- O cuaderno s'atura si no bi ha GPU.
- A primera execución descarga NeMo y o modelo d'alto u baixo 1.29 GB.
- L'audio largo se procesa en bloques internos.

## Fuent canonica y cheneración

Fuents canonicas traducibles:

```text
source/README.en.md
notebooks/Haas_Japanese_Colab_en.ipynb
```

`locales/en.json` ye a instantania canonica sincronizada. O chaponés se mantiene en `locales/ja.json`.

```bash
python scripts/sync_from_english.py
python scripts/build_languages.py
python scripts/build_notebooks.py
python scripts/build_readmes.py
python scripts/check_repository.py
```

O mantenimiento de traduccions ye separau d'o CI ordinario.

## Licencia

Iste repositorio ye baixo licencia MIT. O modelo de Third Intelligence no se redistribuye aquí y se riche por **Apache-2.0**. As dependencias de tercers conservan as suyas propias licencias.
