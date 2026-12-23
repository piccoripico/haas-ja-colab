# Haas Japanese Colab

Google Colab тетрад япойнаг аудио ӕмӕ видео текстмӕ рафыссынӕн Third Intelligence-ы **Haas-ja-v1.5** модельимӕ.

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/piccoripico/haas-ja-colab/blob/main/notebooks/Haas_Japanese_Colab_os.ipynb)

## Гӕнӕнтӕ

- **Лӕвар:** Кусы Google Colab-ы лӕвар GPU средӕйы.
- **Япойнаг ASR:** Пайда кӕны [`third-intelligence/Haas-ja-v1.5`](https://huggingface.co/third-intelligence/Haas-ja-v1.5) (~0.63B параметры) хуыздӕр уынӕрхъахъхъӕд ӕмӕ пунктуациимӕ.
- **Рауагъды стильтӕ:** Ивӕн ис `intended` (развӕлгъау) ӕмӕ `verbatim` ӕхсӕн.
- **Фокус режим:** Бавӕр 0.5–60 с дӕнцӕг аудио иу дзурӕгӕй, цӕмӕй хъӕлӕстӕ куы схӕццӕ уой, уӕд ууыл сфокус уа.
- **Хи дзырдуат:** Нӕмттӕ ӕмӕ техникон терминтӕ тыхджындӕр кӕн кӕсыны фӕтктимӕ.
- **Фӕндоныл тагъд змӕлӕг:** `USE_FAST_ENGINE` развӕлгъау `False` у; даргъ кӕнӕ бирӕ файлтӕн байгом кӕн (~2 минуты фыццаг компиляцийӕн Colab T4-ыл).
- **Рӕстӕджы нысӕнттӕ ӕмӕ субтитртӕ:** `subtitle` аразы SRT сегментты ӕввахс арӕнтимӕ; `none` ахуыссын кӕны рӕстӕг.
- **Даргъ файлтӕ:** Кусы даргъ аудио ӕмӕ видео файлтимӕ дӕр.
- **Google Drive ӕххуыс:** Комкоммӕ сӕвӕр кӕнӕ бакӕс Google Drive-ӕй; ZIP гӕнӕн ис бавӕрын Drive-ы.
- **Бирӕ рауагъдтӕ:** TXT, Markdown, JSON, CSV, XLSX, SRT, manifest ӕмӕ ZIP.

## Куыд пайда кӕнын хъӕуы

1. **1. Settings** хайы равзар `INPUT_MODE` ӕмӕ хъӕугӕ уӕвгӕйӕ баив ӕндӕр бавӕрдтӕ.
2. Равзар **Runtime → Run all**.
3. `INPUT_MODE = "upload"` уӕвгӕйӕ равзар файлтӕ **2. File selection / Google Drive mount** хайы.
4. Куыст куы фӕуа, уӕд ZIP файл йӕхӕдӕг ӕрбавгӕндзӕн.

## Рауагъды стиль, фокус режим ӕмӕ хи дзырдуат

- `OUTPUT_STYLE`: `intended` (развӕлгъау) дӕтты сыгъдӕг текст; `verbatim` фыссы дзырдӕй-дзырдмӕ.
- `USE_FAST_ENGINE`: `True` куы уа, уӕд байгом кӕны `haas_asr.fast.accelerate(model)` (`False` развӕлгъау).
- `ENABLE_FOCUS_MODE` / `FOCUS_SPEAKER_PATH`: ныууадз афтидӕй 2-аг хайы 0.5–60 с сӕвӕрынӕн, кӕнӕ бавдис фӕндаг MyDrive-ы (кӕнӕ ӕххӕст фӕндаг).
- `CUSTOM_VOCABULARY`: бафысс `Term=reading1,reading2; Term2=reading` (кӕсыны фӕтк арӕхдӕр канайӕ; `=reading` ӕнӕмӕнг нӕу).

## Рӕстӕджы нысӕнтты режимтӕ

- `none`: рӕстӕджы тыххӕй информаци нӕй.
- `subtitle`: SRT аудио хӕйтты ӕввахс райдайӕн/кӕрон рӕстӕгимӕ (дзырдты ӕмвӕзадыл нӕ).

## Декодер

Haas-ja-v1.5 пайда кӕны ӕрмӕст TDT-ӕй; CTC нӕй.

## Даргъ файлтӕ

`CHUNK_SECONDS` бӕрӕг кӕны мидӕггаг хӕйтты дӕргъ даргъ файлтӕн. Фылдӕр хатт развӕлгъау бӕрц хуыздӕр у.

## Бирӕӕвзагон UI

ASR модель йӕхӕдӕг у **ӕрмӕст япойнаг ӕвзагӕн**. README ӕмӕ Colab UI тӕлмац аххӕссы **ISO 639 Set 1-ы 183 активон ӕвзагыл** (`sh` йеддӕмӕ).

Англисаг (`en`) у сӕйраг тӕлмац гуырӕн. Япойнаг (`ja`) у бӕрӕггонд тӕлмац ӕмӕ фыст ӕрцӕуы `README.md`-ы. Иннӕ 181 ӕвзаг тӕлмацгонд сты англисагӕй.

## Фиппаинӕгтӕ

- Кӕд GPU нӕй, уӕд тетрад фӕлӕууы.
- Фыццаг ауадзыныл ӕрбавгӕнынц NeMo ӕмӕ ~1.29 GB модель.
- Даргъ аудио мидӕггаг хӕйттӕй куыст цӕуы.

## Сӕйраг гуырӕн ӕмӕ генераци

Тӕлмац кӕнинаг сӕйраг гуырӕнтӕ:

```text
source/README.en.md
notebooks/Haas_Japanese_Colab_en.ipynb
```

`locales/en.json` у синхронизацигонд сӕйраг копи. Япойнаг хъахъхъӕд цӕуы `locales/ja.json`-ы.

```bash
python scripts/sync_from_english.py
python scripts/build_languages.py
python scripts/build_notebooks.py
python scripts/build_readmes.py
python scripts/check_repository.py
```

Тӕлмацты куыст хицӕнгонд у хуымӕтӕг CI-ӕй.

## Лицензи

Ацы репозиторий у MIT лицензийы бын. Third Intelligence модель ам нӕ парахат цӕуы ӕмӕ у **Apache-2.0** лицензийы бын. Ӕндӕр бастдзинӕдтӕ хъахъхъӕнынц сӕхи лицензитӕ.
