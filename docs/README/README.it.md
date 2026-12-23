# Haas Japanese Colab

Notebook Google Colab per trascrivere audio e video in giapponese con **Haas-ja-v1.5** di Third Intelligence.

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/piccoripico/haas-ja-colab/blob/main/notebooks/Haas_Japanese_Colab_it.ipynb)

## Funzionalità

- **Gratuito:** Funziona sul runtime GPU gratuito di Google Colab.
- **ASR giapponese:** Utilizza [`third-intelligence/Haas-ja-v1.5`](https://huggingface.co/third-intelligence/Haas-ja-v1.5) (~0.63B parametri) con maggiore resistenza al rumore e punteggiatura migliorata.
- **Stili di output:** Passa tra `intended` (predefinito) e `verbatim`.
- **Modalità focus:** Fornisci una clip di riferimento (0.5–60 s) di un parlante per concentrare la trascrizione su di lui quando le voci si sovrappongono.
- **Vocabolario personalizzato:** Potenzia nomi propri e termini tecnici con letture opzionali.
- **Motore veloce opzionale:** `USE_FAST_ENGINE` è `False` per impostazione predefinita; abilitalo per elaborazioni lunghe o batch (~2 minuti per la prima compilazione su Colab T4).
- **Timestamp e sottotitoli:** `subtitle` genera SRT con limiti approssimativi dei segmenti; `none` disabilita la temporizzazione.
- **Elaborazione file lunghi:** Supporta anche file audio e video di lunga durata.
- **Supporto Google Drive:** Carica direttamente o leggi da Google Drive; il file ZIP di output può essere salvato su Drive.
- **Output multipli:** TXT, Markdown, JSON, CSV, XLSX, SRT, manifest e ZIP.

## Utilizzo

1. Scegli `INPUT_MODE` in **1. Settings** e modifica le altre impostazioni se necessario.
2. Seleziona **Runtime → Run all**.
3. Con `INPUT_MODE = "upload"`, seleziona i file in **2. File selection / Google Drive mount**.
4. Il file ZIP di output viene scaricato automaticamente al termine.

## Stile di output, modalità focus e vocabolario personalizzato

- `OUTPUT_STYLE`: `intended` (predefinito) produce testo pulito senza intercalari; `verbatim` trascrive parola per parola.
- `USE_FAST_ENGINE`: abilita `haas_asr.fast.accelerate(model)` quando è `True` (`False` predefinito).
- `ENABLE_FOCUS_MODE` / `FOCUS_SPEAKER_PATH`: lascia vuoto per caricare una clip (0.5–60 s) nella sezione 2 o indica un percorso in MyDrive (o assoluto).
- `CUSTOM_VOCABULARY`: inserisci `Term=reading1,reading2; Term2=reading` (letture solitamente in kana; `=reading` è opzionale).

## Modalità timestamp

- `none`: nessuna informazione temporale.
- `subtitle`: SRT con tempi approssimativi di inizio/fine segmento (non allineamento a livello di parola).

## Decoder

Haas-ja-v1.5 utilizza solo TDT; CTC non è disponibile.

## File lunghi

`CHUNK_SECONDS` controlla la durata dei segmenti interni per i file lunghi. Nella maggior parte dei casi si consiglia il valore predefinito.

## Interfaccia localizzata

Il modello ASR in sé è **solo per il giapponese**. La localizzazione di README e interfaccia Colab copre tutte le **183 lingue attive di ISO 639 Set 1** (`sh` obsoleto escluso).

L'inglese (`en`) è la fonte canonica di traduzione. Il giapponese (`ja`) è una traduzione revisionata copiata come `README.md`. Le altre 181 lingue sono tradotte dall'inglese.

## Note

- Il notebook si arresta se non è disponibile una GPU.
- La prima esecuzione scarica NeMo e il modello (~1.29 GB).
- L'audio lungo viene elaborato in segmenti interni, il che può influenzare il riconoscimento ai confini.

## Fonte canonica e generazione

Fonti traducibili canoniche:

```text
source/README.en.md
notebooks/Haas_Japanese_Colab_en.ipynb
```

`locales/en.json` è lo snapshot canonico sincronizzato. Il giapponese è mantenuto in `locales/ja.json`.

```bash
python scripts/sync_from_english.py
python scripts/build_languages.py
python scripts/build_notebooks.py
python scripts/build_readmes.py
python scripts/check_repository.py
```

La manutenzione delle traduzioni è separata dalla CI ordinaria.

## Licenza

Questo repository è rilasciato con licenza MIT. Il modello di Third Intelligence non è ridistribuito qui ed è regolato da **Apache-2.0**. Le dipendenze di terze parti mantengono le rispettive licenze.
