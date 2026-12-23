# Haas Japanese Colab

Cuaderno de Google Colab para transcribir audio y vídeo en japonés con **Haas-ja-v1.5** de Third Intelligence.

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/piccoripico/haas-ja-colab/blob/main/notebooks/Haas_Japanese_Colab_es.ipynb)

## Características

- **Gratis:** Funciona en el entorno de GPU gratuito de Google Colab.
- **ASR en japonés:** Utiliza [`third-intelligence/Haas-ja-v1.5`](https://huggingface.co/third-intelligence/Haas-ja-v1.5) (~0.63B parámetros) con mayor resistencia al ruido y puntuación mejorada.
- **Estilos de salida:** Alterna entre `intended` (predeterminado) y `verbatim`.
- **Modo de enfoque:** Proporciona un clip de referencia de 0.5–60 s de un hablante para centrar la transcripción cuando se superponen voces.
- **Vocabulario personalizado:** Refuerza nombres y términos técnicos con lecturas opcionales.
- **Motor rápido opcional:** `USE_FAST_ENGINE` es `False` por defecto; actívalo para ejecuciones largas o por lotes (~2 minutos para la primera compilación en Colab T4).
- **Marcas de tiempo y subtítulos:** `subtitle` genera SRT con límites aproximados de fragmentos; `none` desactiva el tiempo.
- **Archivos largos:** También procesa archivos largos de audio y vídeo.
- **Soporte de Google Drive:** Sube archivos directamente o léelos desde Google Drive; el ZIP de salida puede guardarse en Drive.
- **Múltiples salidas:** TXT, Markdown, JSON, CSV, XLSX, SRT, manifest y ZIP.

## Uso

1. Elige `INPUT_MODE` en **1. Settings** y ajusta otras configuraciones si es necesario.
2. Selecciona **Runtime → Run all**.
3. Con `INPUT_MODE = "upload"`, elige los archivos en **2. File selection / Google Drive mount**.
4. El archivo ZIP de salida se descarga automáticamente al finalizar.

## Estilo de salida, modo de enfoque y vocabulario personalizado

- `OUTPUT_STYLE`: `intended` (predeterminado) genera texto limpio sin muletillas; `verbatim` transcribe todo literalmente.
- `USE_FAST_ENGINE`: activa `haas_asr.fast.accelerate(model)` cuando es `True` (`False` por defecto).
- `ENABLE_FOCUS_MODE` / `FOCUS_SPEAKER_PATH`: deja `FOCUS_SPEAKER_PATH` vacío para subir un clip de 0.5–60 s en la sección 2 o indica una ruta en MyDrive (o una ruta absoluta).
- `CUSTOM_VOCABULARY`: escribe `Term=reading1,reading2; Term2=reading` (las lecturas suelen ir en kana; `=reading` puede omitirse).

## Modos de marca de tiempo

- `none`: sin información de tiempo.
- `subtitle`: SRT con tiempos aproximados de inicio/fin de fragmento (no alineación a nivel de palabra).

## Decodificador

Haas-ja-v1.5 utiliza únicamente TDT; CTC no está disponible.

## Archivos largos

`CHUNK_SECONDS` controla la duración de los fragmentos internos para archivos largos. Se recomienda el valor predeterminado en la mayoría de los casos.

## Interfaz localizada

El modelo ASR en sí es **solo para japonés**. La localización del README y la interfaz de Colab cubre los **183 idiomas activos de ISO 639 Set 1** (excluyendo el obsoleto `sh`).

El inglés (`en`) es la fuente canónica de traducción. El japonés (`ja`) es una traducción revisada y se copia a la raíz como `README.md`. Los otros 181 idiomas se traducen desde el inglés.

## Notas

- El cuaderno se detiene antes de transcribir si no hay GPU disponible.
- La primera ejecución descarga NeMo y el modelo (~1.29 GB).
- El audio largo se procesa en fragmentos internos, lo que puede afectar al reconocimiento en los límites.

## Fuente canónica y generación

Fuentes traducibles canónicas:

```text
source/README.en.md
notebooks/Haas_Japanese_Colab_en.ipynb
```

`locales/en.json` es la instantánea canónica sincronizada. El japonés se mantiene en `locales/ja.json`.

```bash
python scripts/sync_from_english.py
python scripts/build_languages.py
python scripts/build_notebooks.py
python scripts/build_readmes.py
python scripts/check_repository.py
```

El mantenimiento de traducciones está separado de la CI ordinaria.

## Licencia

Este repositorio tiene licencia MIT. El modelo de Third Intelligence no se redistribuye aquí y se rige por **Apache-2.0**. Las dependencias de terceros conservan sus propias licencias.
