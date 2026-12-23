# Haas Japanese Colab

Third Intelligence ର **Haas-ja-v1.5** ସହିତ ଜାପାନୀ ଅଡିଓ ଏବଂ ଭିଡିଓ ଟ୍ରାନ୍ସକ୍ରାଇବ୍ କରିବା ପାଇଁ Google Colab ନୋଟବୁକ୍।

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/piccoripico/haas-ja-colab/blob/main/notebooks/Haas_Japanese_Colab_or.ipynb)

## ବୈଶିଷ୍ଟ୍ୟଗୁଡ଼ିକ

- **ମାଗଣା:** Google Colab ର ମାଗଣା GPU ରନଟାଇମ୍‌ରେ ଚାଲେ।
- **ଜାପାନୀ ASR:** ଉନ୍ନତ ଶବ୍ଦ ପ୍ରତିରୋଧ ଏବଂ ବିରାମଚିହ୍ନ ସହିତ [`third-intelligence/Haas-ja-v1.5`](https://huggingface.co/third-intelligence/Haas-ja-v1.5) (~0.63B ପାରାମିଟର୍) ବ୍ୟବହାର କରେ।
- **ଆଉଟପୁଟ୍ ଶୈଳୀ:** `intended` (ଡିଫଲ୍ଟ) ଏବଂ `verbatim` ମଧ୍ୟରେ ବଦଳାନ୍ତୁ।
- **ଫୋକସ୍ ମୋଡ୍:** ସ୍ୱର ମିଶିଗଲେ ଜଣେ ବକ୍ତାଙ୍କ ଉପରେ ଧ୍ୟାନ ଦେବାକୁ 0.5–60 ସେକେଣ୍ଡ ସନ୍ଦର୍ଭ କ୍ଲିପ୍ ଦିଅନ୍ତୁ।
- **କଷ୍ଟମ୍ ଶବ୍ଦକୋଷ:** ବିକଳ୍ପ ଉଚ୍ଚାରଣ ସହିତ ନାମ ଏବଂ ବୈଷୟିକ ଶବ୍ଦଗୁଡ଼ିକର ଚିହ୍ନଟ ବୃଦ୍ଧି କରନ୍ତୁ।
- **ବିକଳ୍ପ ଦ୍ରୁତ ଇଞ୍ଜିନ୍:** `USE_FAST_ENGINE` ଡିଫଲ୍ଟ ଭାବେ `False`; ଲମ୍ବା କିମ୍ବା ବ୍ୟାଚ୍ କାମ ପାଇଁ ଚାଲୁ କରନ୍ତୁ (Colab T4 ରେ ପ୍ରଥମ କମ୍ପାଇଲେସନ୍ ~2 ମିନିଟ୍)।
- **ଟାଇମଷ୍ଟାମ୍ପ୍ ଏବଂ ସବଟାଇଟଲ୍:** `subtitle` ଆନୁମାନିକ ଅଂଶ ସୀମା ସହିତ SRT ତିଆରି କରେ; `none` ସମୟ ବନ୍ଦ କରେ।
- **ଲମ୍ବା ଫାଇଲ୍ ପ୍ରକ୍ରିୟାକରଣ:** ଲମ୍ବା ଅଡିଓ ଏବଂ ଭିଡିଓ ଫାଇଲ୍ ମଧ୍ୟ ପ୍ରକ୍ରିୟାକରଣ ହୋଇପାରିବ।
- **Google Drive ସମର୍ଥନ:** ସିଧାସଳଖ ଅପଲୋଡ୍ କରନ୍ତୁ କିମ୍ବା Google Drive ରୁ ପଢ଼ନ୍ତୁ; ଆଉଟପୁଟ୍ ZIP Drive ରେ ସଞ୍ଚୟ କରାଯାଇପାରିବ।
- **ଏକାଧିକ ଆଉଟପୁଟ୍:** TXT, Markdown, JSON, CSV, XLSX, SRT, manifest ଏବଂ ZIP।

## ବ୍ୟବହାର ପ୍ରଣାଳୀ

1. **1. Settings** ରେ `INPUT_MODE` ବାଛନ୍ତୁ ଏବଂ ଆବଶ୍ୟକ ହେଲେ ଅନ୍ୟ ସେଟିଂସ୍ ସଜାଡ଼ନ୍ତୁ।
2. **Runtime → Run all** ବାଛନ୍ତୁ।
3. `INPUT_MODE = "upload"` ସହିତ **2. File selection / Google Drive mount** ରେ ଫାଇଲ୍ ବାଛନ୍ତୁ।
4. ପ୍ରକ୍ରିୟାକରଣ ଶେଷ ହେବା ପରେ ଆଉଟପୁଟ୍ ZIP ସ୍ୱୟଂଚାଳିତ ଭାବେ ଡାଉନଲୋଡ୍ ହୁଏ।

## ଆଉଟପୁଟ୍ ଶୈଳୀ, ଫୋକସ୍ ମୋଡ୍ ଏବଂ କଷ୍ଟମ୍ ଶବ୍ଦକୋଷ

- `OUTPUT_STYLE`: `intended` (ଡିଫଲ୍ଟ) ପରିଷ୍କାର ପାଠ୍ୟ ଦିଏ; `verbatim` ଶବ୍ଦଶଃ ଟ୍ରାନ୍ସକ୍ରାଇବ୍ କରେ।
- `USE_FAST_ENGINE`: `True` ଥିଲେ `haas_asr.fast.accelerate(model)` ସକ୍ରିୟ କରେ (ଡିଫଲ୍ଟ `False`)।
- `ENABLE_FOCUS_MODE` / `FOCUS_SPEAKER_PATH`: ବିଭାଗ 2 ରେ 0.5–60 ସେକେଣ୍ଡ କ୍ଲିପ୍ ଅପଲୋଡ୍ କରିବାକୁ ଖାଲି ଛାଡ଼ନ୍ତୁ, କିମ୍ବା MyDrive ପଥ (କିମ୍ବା ସମ୍ପୂର୍ଣ୍ଣ ପଥ) ଦିଅନ୍ତୁ।
- `CUSTOM_VOCABULARY`: `Term=reading1,reading2; Term2=reading` ପ୍ରବିଷ୍ଟ କରନ୍ତୁ (ଉଚ୍ଚାରଣ ସାଧାରଣତଃ କାନାରେ; `=reading` ବିକଳ୍ପ)।

## ଟାଇମଷ୍ଟାମ୍ପ୍ ମୋଡ୍

- `none`: କୌଣସି ସମୟ ସୂଚନା ନାହିଁ।
- `subtitle`: ଅଂଶଗୁଡ଼ିକର ଆନୁମାନିକ ଆରମ୍ଭ/ଶେଷ ସମୟ ସହିତ SRT (ଶବ୍ଦ ସ୍ତରୀୟ ନୁହେଁ)।

## ଡିକୋଡର୍

Haas-ja-v1.5 କେବଳ TDT ବ୍ୟବହାର କରେ; CTC ଉପଲବ୍ଧ ନୁହେଁ।

## ଲମ୍ବା ଫାଇଲ୍

`CHUNK_SECONDS` ଲମ୍ବା ଫାଇଲ୍ ପାଇଁ ଆଭ୍ୟନ୍ତରୀଣ ଅଂଶର ଅବଧି ନିୟନ୍ତ୍ରଣ କରେ। ଅଧିକାଂଶ କ୍ଷେତ୍ରରେ ଡିଫଲ୍ଟ ମୂଲ୍ୟ ସୁପାରିଶ କରାଯାଏ।

## ସ୍ଥାନୀୟକୃତ UI

ASR ମଡେଲ୍ ନିଜେ **କେବଳ ଜାପାନୀ ଭାଷା ପାଇଁ**। README ଏବଂ Colab UI ସ୍ଥାନୀୟକରଣ ସମସ୍ତ **183 ସକ୍ରିୟ ISO 639 Set 1 ଭାଷା** (`sh` ବ୍ୟତୀତ) ଆବୃତ କରେ।

ଇଂରାଜୀ (`en`) ମୁଖ୍ୟ ଅନୁବାଦ ଉତ୍ସ। ଜାପାନୀ (`ja`) ସମୀକ୍ଷିତ ଅନୁବାଦ ଏବଂ ମୁଖ୍ୟ `README.md` ଭାବେ କପି ହୁଏ। ଅନ୍ୟ 181 ଭାଷା ଇଂରାଜୀରୁ ଅନୁବାଦିତ।

## ଟିପ୍ପଣୀ

- GPU ଉପଲବ୍ଧ ନ ଥିଲେ ନୋଟବୁକ୍ ଅଟକିଯାଏ।
- ପ୍ରଥମ ରନ୍ NeMo ଏବଂ ମଡେଲ୍ (~1.29 GB) ଡାଉନଲୋଡ୍ କରେ।
- ଲମ୍ବା ଅଡିଓ ଆଭ୍ୟନ୍ତରୀଣ ଅଂଶରେ ପ୍ରକ୍ରିୟାକରଣ ହୁଏ, ଯାହା ସୀମାରେ ଚିହ୍ନଟକୁ ପ୍ରଭାବିତ କରିପାରେ।

## ମୁଖ୍ୟ ଉତ୍ସ ଏବଂ ଉତ୍ପାଦନ

ଅନୁବାଦଯୋଗ୍ୟ ମୁଖ୍ୟ ଉତ୍ସଗୁଡ଼ିକ:

```text
source/README.en.md
notebooks/Haas_Japanese_Colab_en.ipynb
```

`locales/en.json` ସମନ୍ୱିତ ମୁଖ୍ୟ କପି। ଜାପାନୀ `locales/ja.json` ରେ ରକ୍ଷଣାବେକ୍ଷଣ ହୁଏ।

```bash
python scripts/sync_from_english.py
python scripts/build_languages.py
python scripts/build_notebooks.py
python scripts/build_readmes.py
python scripts/check_repository.py
```

ଅନୁବାଦ ରକ୍ଷଣାବେକ୍ଷଣ ସାଧାରଣ CI ଠାରୁ ପୃଥକ୍।

## ଲାଇସେନ୍ସ

ଏହି ରିପୋଜିଟୋରୀ MIT ଲାଇସେନ୍ସ ଅଧୀନରେ ଅଛି। Third Intelligence ମଡେଲ୍ ଏଠାରେ ପୁନଃବିତରଣ ହୁଏ ନାହିଁ ଏବଂ ଏହା **Apache-2.0** ଅଧୀନରେ ଅଛି। ତୃତୀୟ-ପକ୍ଷ ନିର୍ଭରତାଗୁଡ଼ିକର ନିଜସ୍ୱ ଲାଇସେନ୍ସ ବଜାୟ ରହେ।
