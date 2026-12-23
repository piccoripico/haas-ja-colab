# Haas Japanese Colab

ብ **Haas-ja-v1.5** ናይ Third Intelligence ጃፓንኛ ድምጽን ቪድዮን ናብ ጽሑፍ ንምቕያር Google Colab ደብተር።

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/piccoripico/haas-ja-colab/blob/main/notebooks/Haas_Japanese_Colab_ti.ipynb)

## ባህርያት

- **ብነጻ:** ኣብ ናይ Google Colab ነጻ GPU runtime ይሰርሕ።
- **ጃፓንኛ ASR:** ዝተመሓየሸ ናይ ጫውጫውታ ተጻዋርነትን ስርዓተ-ነጥብን ዘለዎ [`third-intelligence/Haas-ja-v1.5`](https://huggingface.co/third-intelligence/Haas-ja-v1.5) (~0.63B) ይጥቀም።
- **ቅዲ ውጽኢት:** ኣብ መንጎ `intended` (ነባሪ) ከምኡ'ውን `verbatim` ቀይር።
- **Focus mode:** ድምጽታት ክሕወሱ ከለዉ ኣብ ሓደ ተዛራባይ ንምትኳር 0.5–60 ካልኢት መወከሲ ድምጺ ኣእቱ።
- **ብሕታዊ መዝገበ-ቃላት:** ኣስማትን ቴክኒካዊ ቃላትን ምስ ኣንባብኦም ኣሐይል።
- **ቅልጡፍ ሞተር (ኣማራጺ):** `USE_FAST_ENGINE` ብነባሪ `False` እዩ፤ ንነዋሕቲ ወይ ብዙሓት ስራሓት ክፈት (~2 ደቒቕ ቀዳማይ ምድላው ኣብ Colab T4)።
- **ምልክታት ግዜን ንኡስ-ኣርእስትን:** `subtitle` ብግምታዊ ደረት ክፋላት SRT ይፈጥር፤ `none` ግዜ የጥፍእ።
- **ነዋሕቲ ፋይላት:** ነዋሕቲ ድምጽን ቪድዮን ፋይላት እውን ይሰርሕ።
- **ደገፍ Google Drive:** ብቀጥታ ጸዓን ወይ ካብ Google Drive ኣንብብ፤ ውጽኢት ZIP ኣብ Drive ክዕቀብ ይኽእል።
- **ብዙሕ ውጽኢታት:** TXT, Markdown, JSON, CSV, XLSX, SRT, manifest ከምኡ'ውን ZIP።

## ኣጠቓቕማ

1. ኣብ **1. Settings** `INPUT_MODE` ምረጽ፣ ዘድሊ እንተኾይኑ ካልኦት ቅንብራት ቀይር።
2. **Runtime → Run all** ምረጽ።
3. ብ `INPUT_MODE = "upload"` ኣብ **2. File selection / Google Drive mount** ፋይላት ምረጽ።
4. ስራሕ ምስ ተወድአ ZIP ብርእሱ ይወርድ።

## ቅዲ ውጽኢት፣ Focus mode ከምኡ'ውን ብሕታዊ መዝገበ-ቃላት

- `OUTPUT_STYLE`: `intended` (ነባሪ) ጽሩይ ጽሑፍ ይህብ፤ `verbatim` ቃል ብቃል ይጽሕፍ።
- `USE_FAST_ENGINE`: `True` ክኸውን ከሎ `haas_asr.fast.accelerate(model)` የብርህ (`False` ነባሪ)።
- `ENABLE_FOCUS_MODE` / `FOCUS_SPEAKER_PATH`: ኣብ ክፋል 2 0.5–60 ካልኢት ንምጽዓን ባዶ ግደፎ ወይ ኣብ MyDrive ዘሎ መገዲ ሃብ።
- `CUSTOM_VOCABULARY`: `Term=reading1,reading2; Term2=reading` ኣእቱ (ኣንባብኡ መብዛሕትኡ ብካና፤ `=reading` ኣማራጺ እዩ)።

## ዓይነታት ምልክት ግዜ

- `none`: ሓበሬታ ግዜ የለን።
- `subtitle`: SRT ምስ ግምታዊ መጀመርታ/መወዳእታ ግዜ ክፋላት (ብደረጃ ቃል ኣይኮነን)።

## ዲኮደር

Haas-ja-v1.5 TDT ጥራይ ይጥቀም፤ CTC የለን።

## ነዋሕቲ ፋይላት

`CHUNK_SECONDS` ንነዋሕቲ ፋይላት ናይ ውሽጣዊ ክፋላት ንውሓት ይቆጻጸር። ኣብ መብዛሕትኡ ኩነታት ነባሪ ዋጋ ይምከር።

## ብብዙሕ ቋንቋታት ዝተተርጎመ UI

እቲ ASR ሞዴል **ንጃፓንኛ ጥራይ** እዩ። ትርጉም README ከምኡ'ውን Colab UI ንኹሎም **183 ንጡፋት ቋንቋታት ISO 639 Set 1** (`sh` ዘይሓወሰ) ይሽፍን።

እንግሊዝኛ (`en`) ቀንዲ ምንጪ ትርጉም እዩ። ጃፓንኛ (`ja`) ዝተገምገመ ትርጉም ኮይኑ ከም `README.md` ይቕዳሕ። እቶም 181 ቋንቋታት ካብ እንግሊዝኛ ዝተተርጎሙ እዮም።

## መዘኻኸሪ

- GPU እንተዘየለ ደብተር ደው ይብል።
- ቀዳማይ ምጅማር NeMo ከምኡ'ውን ሞዴል (~1.29 GB) የውርድ።
- ነዊሕ ድምጺ ብውሽጣዊ ክፋላት ይስራሕ።

## ቀንዲ ምንጭን ምፍጣርን

ዝትርጎሙ ቀንዲ ምንጭታት:

```text
source/README.en.md
notebooks/Haas_Japanese_Colab_en.ipynb
```

`locales/en.json` ዝተሰማምዐ ቀንዲ ቅዳሕ እዩ። ጃፓንኛ ኣብ `locales/ja.json` ይዕቀብ።

```bash
python scripts/sync_from_english.py
python scripts/build_languages.py
python scripts/build_notebooks.py
python scripts/build_readmes.py
python scripts/check_repository.py
```

ምክንኻን ትርጉማት ካብ ስሩዕ CI ዝተፈለየ እዩ።

## ፍቓድ

እዚ መኽዘን (repository) ኣብ ትሕቲ ፍቓድ MIT እዩ። ናይ Third Intelligence ሞዴል ኣብዚ ዳግም ኣይዝርጋሕን ብ **Apache-2.0** ይመሓደር። ካልኦት ደገፍቲ ናይ ባዕሎም ፍቓድ ይሕዙ።
