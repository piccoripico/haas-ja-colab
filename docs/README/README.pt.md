# Haas Japanese Colab

Notebook do Google Colab para transcrever áudio e vídeo em japonês com o **Haas-ja-v1.5** da Third Intelligence.

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/piccoripico/haas-ja-colab/blob/main/notebooks/Haas_Japanese_Colab_pt.ipynb)

## Recursos

- **Gratuito:** Executa no ambiente de GPU gratuito do Google Colab.
- **ASR em japonês:** Utiliza [`third-intelligence/Haas-ja-v1.5`](https://huggingface.co/third-intelligence/Haas-ja-v1.5) (~0.63B parâmetros) com maior resistência a ruído e pontuação aprimorada.
- **Estilos de saída:** Alterne entre `intended` (padrão) e `verbatim`.
- **Modo foco:** Forneça um clipe de referência de 0.5–60 s de um falante para focar nele quando houver vozes sobrepostas.
- **Vocabulário personalizado:** Reforce nomes e termos técnicos com leituras opcionais.
- **Motor rápido opcional:** `USE_FAST_ENGINE` é `False` por padrão; ative para execuções longas ou em lote (~2 minutos para a primeira compilação no Colab T4).
- **Carimbos de data/hora e legendas:** `subtitle` gera SRT com limites aproximados de segmentos; `none` desativa o tempo.
- **Processamento de arquivos longos:** Também processa arquivos longos de áudio e vídeo.
- **Suporte ao Google Drive:** Envie diretamente ou leia do Google Drive; o ZIP de saída pode ser salvo no Drive.
- **Múltiplas saídas:** TXT, Markdown, JSON, CSV, XLSX, SRT, manifest e ZIP.

## Como usar

1. Escolha `INPUT_MODE` em **1. Settings** e ajuste outras configurações se necessário.
2. Selecione **Runtime → Run all**.
3. Com `INPUT_MODE = "upload"`, escolha os arquivos em **2. File selection / Google Drive mount**.
4. O arquivo ZIP de saída é baixado automaticamente ao final.

## Estilo de saída, modo foco e vocabulário personalizado

- `OUTPUT_STYLE`: `intended` (padrão) produz texto limpo sem palavras de preenchimento; `verbatim` transcreve literalmente.
- `USE_FAST_ENGINE`: ativa `haas_asr.fast.accelerate(model)` quando `True` (`False` por padrão).
- `ENABLE_FOCUS_MODE` / `FOCUS_SPEAKER_PATH`: deixe vazio para enviar um clipe de 0.5–60 s na seção 2 ou informe um caminho em MyDrive (ou caminho absoluto).
- `CUSTOM_VOCABULARY`: informe `Term=reading1,reading2; Term2=reading` (leituras normalmente em kana; `=reading` é opcional).

## Modos de carimbo de data/hora

- `none`: sem informações de tempo.
- `subtitle`: SRT com tempos aproximados de início/fim de segmento (não alinhamento por palavra).

## Decodificador

Haas-ja-v1.5 usa apenas TDT; CTC não está disponível.

## Arquivos longos

`CHUNK_SECONDS` controla a duração dos segmentos internos para arquivos longos. O valor padrão é recomendado na maioria dos casos.

## Interface localizada

O modelo ASR em si é **apenas para japonês**. A localização do README e da interface do Colab cobre todos os **183 idiomas ativos do ISO 639 Set 1** (excluindo o obsoleto `sh`).

O inglês (`en`) é a fonte canônica de tradução. O japonês (`ja`) é uma tradução revisada copiada como `README.md`. Os outros 181 idiomas são traduzidos do inglês.

## Notas

- O notebook para se nenhuma GPU estiver disponível.
- A primeira execução baixa o NeMo e o modelo (~1.29 GB).
- Áudios longos são processados em segmentos internos, o que pode afetar o reconhecimento nos limites.

## Fonte canônica e geração

Fontes canônicas traduzíveis:

```text
source/README.en.md
notebooks/Haas_Japanese_Colab_en.ipynb
```

`locales/en.json` é o snapshot canônico sincronizado. O japonês é mantido em `locales/ja.json`.

```bash
python scripts/sync_from_english.py
python scripts/build_languages.py
python scripts/build_notebooks.py
python scripts/build_readmes.py
python scripts/check_repository.py
```

A manutenção das traduções é separada da CI comum.

## Licença

Este repositório está sob a licença MIT. O modelo da Third Intelligence não é redistribuído aqui e é regido pela **Apache-2.0**. Dependências de terceiros mantêm suas próprias licenças.
