# Haas Japanese Colab

Google Colab-Notebook zur Transkription japanischer Audio- und Videodateien mit **Haas-ja-v1.5** von Third Intelligence.

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/piccoripico/haas-ja-colab/blob/main/notebooks/Haas_Japanese_Colab_de.ipynb)

## Funktionen

- **Kostenlos:** Läuft in der kostenlosen GPU-Laufzeit von Google Colab.
- **Japanische ASR:** Verwendet [`third-intelligence/Haas-ja-v1.5`](https://huggingface.co/third-intelligence/Haas-ja-v1.5) (~0.63B Parameter) mit verbesserter Rauschrobustheit und Zeichensetzung.
- **Ausgabestile:** Wechsel zwischen `intended` (Standard) und `verbatim`.
- **Fokusmodus:** Optionaler Referenzclip (0.5–60 s) einer Person zur Fokussierung bei überlappenden Stimmen.
- **Benutzerdefiniertes Vokabular:** Stärkt Namen und Fachbegriffe über optionale Lesungen.
- **Optionale schnelle Engine:** `USE_FAST_ENGINE` ist standardmäßig `False`; für lange oder Stapel-Läufe aktivierbar (~2 Minuten erste Kompilierung auf Colab T4).
- **Zeitstempel und Untertitel:** `subtitle` erzeugt SRT mit ungefähren Abschnittsgrenzen; `none` deaktiviert Zeitangaben.
- **Verarbeitung langer Dateien:** Auch lange Audio- und Videodateien werden unterstützt.
- **Google-Drive-Unterstützung:** Dateien direkt hochladen oder aus Google Drive lesen; das Ausgabe-ZIP kann in Drive gespeichert werden.
- **Mehrere Ausgaben:** TXT, Markdown, JSON, CSV, XLSX, SRT, Manifest und ZIP.

## Verwendung

1. Wählen Sie `INPUT_MODE` in **1. Settings** und passen Sie bei Bedarf weitere Einstellungen an.
2. Wählen Sie **Runtime → Run all**.
3. Bei `INPUT_MODE = "upload"` wählen Sie die Dateien in **2. File selection / Google Drive mount**.
4. Das Ausgabe-ZIP wird nach Abschluss automatisch heruntergeladen.

## Ausgabestil, Fokusmodus und benutzerdefiniertes Vokabular

- `OUTPUT_STYLE`: `intended` (Standard) liefert bereinigten Text ohne Füllwörter; `verbatim` transkribiert wortgetreu.
- `USE_FAST_ENGINE`: aktiviert `haas_asr.fast.accelerate(model)` bei `True` (Standard `False`).
- `ENABLE_FOCUS_MODE` / `FOCUS_SPEAKER_PATH`: leer lassen für den Upload (0.5–60 s) in Abschnitt 2 oder Pfad unter MyDrive (oder absoluten Pfad) angeben.
- `CUSTOM_VOCABULARY`: `Term=reading1,reading2; Term2=reading` eingeben (Lesungen meist in Kana; `=reading` ist optional).

## Zeitstempelmodi

- `none`: keine Zeitangaben.
- `subtitle`: SRT mit ungefähren Start-/Endzeiten der Audioabschnitte (keine Wort-Synchronisierung).

## Decoder

Haas-ja-v1.5 verwendet ausschließlich TDT; CTC ist nicht verfügbar.

## Lange Dateien

`CHUNK_SECONDS` steuert die Dauer der internen Abschnitte für lange Dateien. Der Standardwert wird in den meisten Fällen empfohlen.

## Lokalisierte Benutzeroberfläche

Das ASR-Modell selbst unterstützt **ausschließlich Japanisch**. Die Lokalisierung von README und Colab-UI deckt alle **183 aktiven ISO-639-Set-1-Sprachen** ab (ohne das veraltete `sh`).

Englisch (`en`) ist die kanonische Übersetzungsquelle. Japanisch (`ja`) ist eine geprüfte Übersetzung und wird als Standard-`README.md` ins Stammverzeichnis kopiert. Die übrigen 181 Sprachen werden aus dem Englischen übersetzt.

## Hinweise

- Das Notebook stoppt vor der Transkription, wenn keine GPU verfügbar ist.
- Beim ersten Durchlauf werden NeMo und das Modell (~1.29 GB) heruntergeladen.
- Lange Audiodateien werden in internen Abschnitten verarbeitet, was die Erkennung an Abschnittsgrenzen beeinflussen kann.

## Kanonische Quelle und Generierung

Kanonische übersetzbare Quellen:

```text
source/README.en.md
notebooks/Haas_Japanese_Colab_en.ipynb
```

`locales/en.json` ist der synchronisierte kanonische Snapshot. Japanisch wird in `locales/ja.json` gepflegt.

```bash
python scripts/sync_from_english.py
python scripts/build_languages.py
python scripts/build_notebooks.py
python scripts/build_readmes.py
python scripts/check_repository.py
```

Die Übersetzungspflege ist von der regulären CI getrennt.

## Lizenz

Dieses Repository steht unter der MIT-Lizenz. Das Third-Intelligence-Modell wird hier nicht weiterverbreitet und unterliegt **Apache-2.0**. Abhängigkeiten von Drittanbietern behalten ihre eigenen Lizenzen.
