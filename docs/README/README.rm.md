# Haas Japanese Colab

Cudesch da notas Google Colab per transcriver audio e video giapunais cun **Haas-ja-v1.5** da Third Intelligence.

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/piccoripico/haas-ja-colab/blob/main/notebooks/Haas_Japanese_Colab_rm.ipynb)

## Funcziuns

- **Gratuit:** Funcziunescha sin la GPU gratuita da Google Colab.
- **ASR giapunais:** Utilisescha [`third-intelligence/Haas-ja-v1.5`](https://huggingface.co/third-intelligence/Haas-ja-v1.5) (~0.63B parameters) cun meglra resistenza encunter canera e punctuaziun.
- **Stils da sortida:** Midar tranter `intended` (standard) e `verbatim`.
- **Modus focus:** Inditgar in extract da referenza (0.5–60 s) d'in pledader per sa concentrar sin el cur che vuschs sa survetschan.
- **Vocabulari persunalisà:** Rinforzar nums e terms tecnics cun lecturas opziunalas.
- **Motor spert opziunal:** `USE_FAST_ENGINE` è `False` sco standard; activar per execuziuns lungas u batch (~2 minutas emprima compilaziun sin Colab T4).
- **Marcas da temp e suttitels:** `subtitle` generescha SRT cun cunfins approximativs da segments; `none` deactivescha il temp.
- **Datotecas lungas:** Elavurescha era datotecas lungas dad audio e video.
- **Sustegn Google Drive:** Chargiar si directamain u leger ord Google Drive; il ZIP da sortida po vegnir memorisà sin Drive.
- **Pliras sortidas:** TXT, Markdown, JSON, CSV, XLSX, SRT, manifest e ZIP.

## Utilisaziun

1. Tscherner `INPUT_MODE` en **1. Settings** ed adattar auters parameters sche necessari.
2. Tscherner **Runtime → Run all**.
3. Cun `INPUT_MODE = "upload"`, tscherner datotecas en **2. File selection / Google Drive mount**.
4. Il ZIP da sortida vegn telechargià automaticamain suenter l'elavuraziun.

## Stil da sortida, modus focus e vocabulari persunalisà

- `OUTPUT_STYLE`: `intended` (standard) furnescha text schuber senza pleds d'emplenida; `verbatim` transcriva pled per pled.
- `USE_FAST_ENGINE`: activescha `haas_asr.fast.accelerate(model)` sche `True` (`False` standard).
- `ENABLE_FOCUS_MODE` / `FOCUS_SPEAKER_PATH`: laschar vid per chargiar si 0.5–60 s en la secziun 2 u inditgar in percurs en MyDrive (u absolut).
- `CUSTOM_VOCABULARY`: endatar `Term=reading1,reading2; Term2=reading` (lecturas per ordinari en kana; `=reading` è opziunal).

## Modus da marcas da temp

- `none`: nagina infurmaziun da temp.
- `subtitle`: SRT cun temps approximativs da cumenzament/fin dals segments (betg al nivel da pled).

## Decodader

Haas-ja-v1.5 utilisescha mo TDT; CTC n'è betg disponibel.

## Datotecas lungas

`CHUNK_SECONDS` controllescha la durada dals segments interns per datotecas lungas. La valur standard è recumandada en la gronda part dals cas.

## Interfatscha localisada

Il model ASR sez è **mo per giapunais**. La localisaziun da README e Colab UI cumpiglia tut las **183 linguas activas dad ISO 639 Set 1** (`sh` exclus).

Englais (`en`) è la funtauna canonica da translaziun. Giapunais (`ja`) è ina translaziun revidida e vegn copiada sco `README.md`. Las autras 181 linguas èn translatadas ord l'englais.

## Remartgas

- Il cudesch da notas sa ferma sche nagina GPU n'è disponibla.
- L'emprima execuziun telechargia NeMo ed il model (~1.29 GB).
- Audio lung vegn elavurà en segments interns, quai che po influenzar la renconuschientscha als cunfins.

## Funtauna canonica e generaziun

Funtaunas canonicas translatablas:

```text
source/README.en.md
notebooks/Haas_Japanese_Colab_en.ipynb
```

`locales/en.json` è la copia canonica sincronisada. Giapunais vegn mantegnì en `locales/ja.json`.

```bash
python scripts/sync_from_english.py
python scripts/build_languages.py
python scripts/build_notebooks.py
python scripts/build_readmes.py
python scripts/check_repository.py
```

Il mantegniment da translaziuns è separà dal CI ordinari.

## Licenza

Quest deposit è sut la licenza MIT. Il model da Third Intelligence na vegn betg redistribuì qua ed è sut **Apache-2.0**. Dependenzas da terzs mantegnan lur atgnas licenzas.
