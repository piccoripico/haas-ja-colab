# Haas Japanese Colab

የጃፓንኛ ድምፅ እና ቪዲዮን በThird Intelligence **Haas-ja-v1.5** ወደ ጽሑፍ ለመቀየር የተዘጋጀ Google Colab ማስታወሻ ደብተር።

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/piccoripico/haas-ja-colab/blob/main/notebooks/Haas_Japanese_Colab_am.ipynb)

## ባህሪያት

- **ነፃ:** በGoogle Colab ነፃ የGPU ሩጫ ጊዜ ላይ ይሰራል።
- **የጃፓንኛ ASR:** [`third-intelligence/Haas-ja-v1.5`](https://huggingface.co/third-intelligence/Haas-ja-v1.5) የተሻሻለ የጫጫታ መቋቋምና ሥርዓተ ነጥብ ያለውን 0.63B ፓራሜትር ሞዴል ይጠቀማል።
- **የውጤት ስልቶች:** በ`intended` (ነባሪ) እና `verbatim` መካከል መቀያየር ይቻላል።
- **የትኩረት ሁነታ:** ድምፆች ሲደራረቡ በአንድ ተናጋሪ ላይ ለማተኮር የ0.5–60 ሰከንድ ማጣቀሻ ድምፅ መስጠት ይቻላል።
- **ብጁ መዝገበ ቃላት:** ስሞችን እና ቴክኒካዊ ቃላትን ከአነባበብ ጋር ያጠናክራል።
- **አማራጭ ፈጣን ሞተር:** `USE_FAST_ENGINE` በነባሪነት `False` ነው፤ ለረጅም ወይም ለብዙ ፋይሎች ያንቁት (በColab T4 ላይ የመጀመሪያው ማቀናበር ወደ 2 ደቂቃ ይወስዳል)።
- **የጊዜ ማኅተሞች እና ንዑስ ርዕሶች:** `subtitle` በግምታዊ የክፍል ወሰኖች SRT ይፈጥራል፤ `none` ጊዜን ያጠፋል።
- **ረጅም ፋይሎች:** ረጅም የድምፅ እና ቪዲዮ ፋይሎችን ማስኬድ ይቻላል።
- **Google Drive ድጋፍ:** ፋይሎችን በቀጥታ ይስቀሉ ወይም ከGoogle Drive ያንብቡ፤ የውጤት ZIP ወደ Drive መቀመጥ ይችላል።
- **በርካታ ውጤቶች:** TXT, Markdown, JSON, CSV, XLSX, SRT, manifest እና ZIP።

## አጠቃቀም

1. በ**1. Settings** ውስጥ `INPUT_MODE`ን ይምረጡ እና ሌሎች ቅንብሮችን እንደ አስፈላጊነቱ ያስተካክሉ።
2. **Runtime → Run all**ን ይምረጡ።
3. `INPUT_MODE = "upload"` ከሆነ በ**2. File selection / Google Drive mount** ውስጥ ፋይሎችን ይምረጡ።
4. ሂደቱ ሲጠናቀቅ የውጤት ZIP በራስ-ሰር ይወርዳል።

## የውጤት ስልት፣ የትኩረት ሁነታ እና ብጁ መዝገበ ቃላት

- `OUTPUT_STYLE`: `intended` (ነባሪ) ንጹሕ ጽሑፍ ያወጣል፤ `verbatim` እንደተነገረው ይጽፋል።
- `USE_FAST_ENGINE`: `True` ሲሆን `haas_asr.fast.accelerate(model)`ን ያነቃል (ነባሪ `False`)።
- `ENABLE_FOCUS_MODE` / `FOCUS_SPEAKER_PATH`: ሲነቃ በክፍል 2 የ0.5–60 ሰከንድ ድምፅ ለመስቀል ባዶ ይተዉ፣ ወይም በMyDrive ስር ያለ መንገድ (ወይም ሙሉ መንገድ) ያስገቡ።
- `CUSTOM_VOCABULARY`: `Term=reading1,reading2; Term2=reading` ያስገቡ። (`=reading` አማራጭ)

## የጊዜ ማኅተም ሁነታዎች

- `none`: ምንም የጊዜ መረጃ የለም።
- `subtitle`: በግምታዊ የክፍል መጀመሪያ/መጨረሻ ጊዜ SRT ይፈጥራል።

## ዲኮደር

Haas-ja-v1.5 TDT ብቻ ይጠቀማል፤ CTC አይገኝም።

## ረጅም ፋይሎች

`CHUNK_SECONDS` ለረጅም ፋይሎች የውስጥ ክፍል ርዝመትን ይቆጣጠራል። በአብዛኛው ነባሪው ዋጋ ይመከራል።

## የተተረጎመ UI

የASR ሞዴሉ ራሱ **ጃፓንኛ ብቻ** ነው። README እና Colab UI ሁሉንም **183 ንቁ ISO 639 Set 1 ቋንቋዎች** (`sh` ሳይጨምር) ይሸፍናሉ።

እንግሊዝኛ (`en`) ዋናው የትርጉም ምንጭ ነው። ጃፓንኛ (`ja`) የተገመገመ ትርጉም ሆኖ እንደ ነባሪ `README.md` ይቀመጣል። ሌሎቹ 181 ቋንቋዎች ከእንግሊዝኛ የተተረጎሙ ናቸው።

## ማስታወሻዎች

- GPU ከሌለ ማስታወሻ ደብተሩ ይቆማል።
- የመጀመሪያው ሩጫ NeMo እና ወደ 1.29 GB ሞዴል ያወርዳል።
- ረጅም ድምፅ በውስጥ ክፍሎች ስለሚከፋፈል በወሰኖች አካባቢ ማወቂያው ሊነካ ይችላል።

## ዋና ምንጭ እና ማመንጨት

ቀኖናዊ ሊተረጎሙ የሚችሉ ምንጮች፦

```text
source/README.en.md
notebooks/Haas_Japanese_Colab_en.ipynb
```

`locales/en.json` የተመሳሰለው ዋና ቅጂ ነው። ጃፓንኛ በ`locales/ja.json` ውስጥ ይጠበቃል።

```bash
python scripts/sync_from_english.py
python scripts/build_languages.py
python scripts/build_notebooks.py
python scripts/build_readmes.py
python scripts/check_repository.py
```

የትርጉም ጥገና ከመደበኛ CI የተለየ ነው።

## ፈቃድ

ይህ ማከማቻ (repository) በMIT ፈቃድ ስር ነው። የThird Intelligence ሞዴል እዚህ ዳግም አይሰራጭም እና በ**Apache-2.0** ፈቃድ ስር ነው። ሌሎች የሶስተኛ ወገን ጥገኞች የራሳቸው ፈቃድ አላቸው።
