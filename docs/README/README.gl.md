# Haas Japanese Colab

Caderno de Google Colab para transcribir son e vídeo en xaponés con **Haas-ja-v1.5** de Third Intelligence.

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/piccoripico/haas-ja-colab/blob/main/notebooks/Haas_Japanese_Colab_gl.ipynb)

## Características

- **De balde:** Execútase no contorno GPU gratuíto de Google Colab.
- **ASR en xaponés:** Usa [`third-intelligence/Haas-ja-v1.5`](https://huggingface.co/third-intelligence/Haas-ja-v1.5) (~0.63B parámetros) con mellor resistencia ao ruído e puntuación.
- **Estilos de saída:** Alterna entre `intended` (predeterminado) e `verbatim`.
- **Modo de enfoque:** Proporciona un clip de referencia de 0.5–60 s dun falante para centrarse nel cando se superpoñen voces.
- **Vocabulario personalizado:** Reforza nomes e termos técnicos con lecturas opcionais.
- **Motor rápido opcional:** `USE_FAST_ENGINE` é `False` por defecto; actívao para execucións longas ou lotes (~2 minutos na primeira compilación en Colab T4).
- **Marcas de tempo e subtítulos:** `subtitle` xera SRT con límites aproximados de fragmentos; `none` desactiva o tempo.
- **Ficheiros longos:** Tamén procesa ficheiros longos de son e vídeo.
- **Soporte de Google Drive:** Sube directamente ou le desde Google Drive; o ZIP de saída pode gardarse en Drive.
- **Múltiples saídas:** TXT, Markdown, JSON, CSV, XLSX, SRT, manifest e ZIP.

## Uso

1. Escolle `INPUT_MODE` en **1. Settings** e axusta outras opcións se é necesario.
2. Selecciona **Runtime → Run all**.
3. Con `INPUT_MODE = "upload"`, escolle os ficheiros en **2. File selection / Google Drive mount**.
4. O ZIP de saída descárgase automaticamente ao rematar.

## Estilo de saída, modo de enfoque e vocabulario personalizado

- `OUTPUT_STYLE`: `intended` (predeterminado) produce texto limpo sen recheos; `verbatim` transcribe literalmente.
- `USE_FAST_ENGINE`: activa `haas_asr.fast.accelerate(model)` cando é `True` (`False` por defecto).
- `ENABLE_FOCUS_MODE` / `FOCUS_SPEAKER_PATH`: deixa baleiro para subir un clip de 0.5–60 s na sección 2 ou indica unha ruta en MyDrive (ou absoluta).
- `CUSTOM_VOCABULARY`: escribe `Term=reading1,reading2; Term2=reading` (lecturas adoitan ir en kana; `=reading` é opcional).

## Modos de marca de tempo

- `none`: sen información de tempo.
- `subtitle`: SRT con tempos aproximados de inicio/fin de fragmento (non aliñamento por palabra).

## Decodificador

Haas-ja-v1.5 usa unicamente TDT; CTC non está dispoñible.

## Ficheiros longos

`CHUNK_SECONDS` controla a duración dos fragmentos internos para ficheiros longos. Recoméndase o valor predeterminado na maioría dos casos.

## Interface localizada

O modelo ASR en si é **só para xaponés**. A localización do README e da interface de Colab abrangue os **183 idiomas activos de ISO 639 Set 1** (`sh` excluído).

O inglés (`en`) é a fonte canónica de tradución. O xaponés (`ja`) é unha tradución revisada e cópiase como `README.md`. Os outros 181 idiomas tradúcense desde o inglés.

## Notas

- O caderno detense se non hai GPU dispoñible.
- A primeira execución descarga NeMo e o modelo (~1.29 GB).
- O son longo procésase en fragmentos internos, o que pode afectar ao recoñecemento nos límites.

## Fonte canónica e xeración

Fontes canónicas traducibles:

```text
source/README.en.md
notebooks/Haas_Japanese_Colab_en.ipynb
```

`locales/en.json` é a instantánea canónica sincronizada. O xaponés mantense en `locales/ja.json`.

```bash
python scripts/sync_from_english.py
python scripts/build_languages.py
python scripts/build_notebooks.py
python scripts/build_readmes.py
python scripts/check_repository.py
```

O mantemento de traducións está separado da CI ordinaria.

## Licenza

Este repositorio ten licenza MIT. O modelo de Third Intelligence non se redistribúe aquí e réxese por **Apache-2.0**. As dependencias de terceiros conservan as súas propias licenzas.
