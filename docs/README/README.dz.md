# Haas Japanese Colab

Third Intelligence **Haas-ja-v1.5** ལག་ལེན་འཐབ་སྟེ་ ཇ་པཱན་སྐད་ཀྱི་སྒྲ་དང་གློག་བརྙན་ཡིག་ཐོག་ལུ་ཕབ་པའི་ Google Colab འབྲི་དེབ།

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/piccoripico/haas-ja-colab/blob/main/notebooks/Haas_Japanese_Colab_dz.ipynb)

## ཁྱད་ཆོས་ཚུ།

- **རིན་མེད:** Google Colab གི་རིན་མེད་ GPU ཁོར་ཡུག་ཐོག་ལཱ་འབདཝ་ཨིན།
- **ཇ་པཱན་ ASR:** [`third-intelligence/Haas-ja-v1.5`](https://huggingface.co/third-intelligence/Haas-ja-v1.5) (~0.63B ཚད་གཞི) ལག་ལེན་འཐབ་ཨིན།
- **ཕྱིར་བཏོན་བཟོ་རྣམ:** `intended` (སྔོན་སྒྲིག) དང་ `verbatim` གཉིས་བར་སོར་བསྒྱུར་འབད།
- **དམིགས་གཏད་ཐབས་ལམ:** སླབ་མི་གཅིག་ལུ་དམིགས་གཏད་འབད་ནི་ལུ་ 0.5–60 སྐར་ཆའི་དཔེ་སྒྲ་བྱིན་ཚུགས།
- **རང་སྒྲིག་ཚིག་མཛོད:** མིང་དང་འཕྲུལ་རིག་མིང་ཚིག་ཚུ་ཤུགས་ཅན་བཟོ།
- **མགྱོགས་པའི་འཕྲུལ་ཆས་ (གདམ་ཁ):** `USE_FAST_ENGINE` སྔོན་སྒྲིག་ `False` ཨིན། Colab T4 ཐོག་འགོ་དང་པའི་སྒྲིག་སྦྱོར་ ~2 སྐར་མ།
- **དུས་རྟགས་དང་ཡིག་བརྙན:** `subtitle` གིས་ SRT བཟོཝ་ཨིན། `none` གིས་དུས་ཚོད་བཀགཔ་ཨིན།
- **ཡིག་སྣོད་རིངམ:** སྒྲ་དང་གློག་བརྙན་རིངམ་ཡང་ལཱ་འབད་ཚུགས།
- **Google Drive རྒྱབ་སྐྱོར:** ཐད་ཀར་སྐྱེལ་བཙུགས་འབད་ ཡང་ན་ Google Drive ལས་ལྷག། ZIP ཡིག་སྣོད་ Drive ནང་སྲུང་བཞག་ཚུགས།
- **ཕྱིར་བཏོན་མངམ:** TXT, Markdown, JSON, CSV, XLSX, SRT, manifest, ZIP།

## ལག་ལེན་འཐབ་ཐངས།

1. **1. Settings** ནང་ `INPUT_MODE` གདམ་ཁ་རྐྱབ།
2. **Runtime → Run all** གདམ་ཁ་རྐྱབ།
3. `INPUT_MODE = "upload"` སྐབས་ **2. File selection / Google Drive mount** ནང་ཡིག་སྣོད་གདམ་ཁ་རྐྱབ།
4. མཇུག་བསྡུ་ཞིནམ་ལས་ ZIP རང་བཞིན་གྱིས་ཕབ་ལེན་འགྱོ་འོང་།

## ཕྱིར་བཏོན་བཟོ་རྣམ་དང་དམིགས་གཏད་ཐབས་ལམ། རང་སྒྲིག་ཚིག་མཛོད།

- `OUTPUT_STYLE`: `intended` (སྔོན་སྒྲིག) གཙང་མའི་ཡིག་ཐོག། `verbatim` སླབ་དོ་བཟུམ།
- `USE_FAST_ENGINE`: `True` སྐབས་ `haas_asr.fast.accelerate(model)` ཁ་ཕྱེཝ་ཨིན (`False` སྔོན་སྒྲིག)།
- `ENABLE_FOCUS_MODE` / `FOCUS_SPEAKER_PATH`: དོན་ཚན་ 2 ནང་ 0.5–60 སྐར་ཆའི་དཔེ་སྒྲ་སྐྱེལ་བཙུགས་འབད་ནི་ལུ་སྟོངམ་བཞག་ ཡང་ན་ MyDrive ལམ་བཀོད།
- `CUSTOM_VOCABULARY`: `Term=reading1,reading2; Term2=reading` བཀོད། (`=reading` གདམ་ཁ་ཅན)

## དུས་རྟགས་ཐབས་ལམ།

- `none`: དུས་ཚོད་བརྡ་དོན་མེད།
- `subtitle`: ཆ་ཤས་ཀྱི་རགས་རྩིས་དུས་ཚོད་ཅན་གྱི་ SRT།

## སྒྲོལ་ཆས།

Haas-ja-v1.5 གིས་ TDT རྐྱངམ་གཅིག་ལག་ལེན་འཐབ་ཨིན། CTC མེད།

## ཡིག་སྣོད་རིངམ།

`CHUNK_SECONDS` གིས་ཆ་ཤས་ཀྱི་རིང་ཚད་ཚད་འཛིན་འབདཝ་ཨིན། སྔོན་སྒྲིག་གནས་གོང་ལེགས་ཤོས་ཨིན།

## སྐད་ཡིག་མང་པོའི་ངོས་འདྲ།

ASR དཔེ་ཚད་རང་ཉིད་**ཇ་པཱན་སྐད་རྐྱངམ་གཅིག**་ཨིན། README དང་ Colab UI འདི་ **ISO 639 Set 1 སྐད་ཡིག་ 183** (`sh` མེད་པར) ཚང་མར་བསྒྱུར་ཡོད།

ཨིང་ལིཤ་ (`en`) འདི་གཞི་འཛིན་འབྱུང་ཁུངས་ཨིན། ཇ་པཱན་སྐད་ (`ja`) འདི་བསྐྱར་ཞིབ་འབད་ཡོད་པའི་སྐད་བསྒྱུར་ཨིནམ་དང་ `README.md` སྦེ་བཞག་ཡོད། གཞན་སྐད་ཡིག་ 181 ཨིང་ལིཤ་ལས་སྐད་བསྒྱུར་འབད་ཡོད།

## དྲན་གསོ།

- GPU མེད་པ་ཅིན་འབྲི་དེབ་བཀག་འགྱོ་འོང་།
- འགོ་དང་པ་ལག་ལེན་སྐབས་ NeMo དང་ ~1.29 GB དཔེ་ཚད་ཕབ་ལེན་འགྱོཝ་ཨིན།
- སྒྲ་རིངམ་ནང་འཁོད་ལུ་ཆ་ཤས་སྦེ་ལཱ་འབདཝ་ཨིན།

## གཞི་འཛིན་འབྱུང་ཁུངས་དང་བཟོ་སྐྲུན།

སྐད་བསྒྱུར་འབད་ཆོག་པའི་ཚད་ལྡན་འབྱུང་ཁུངས།

```text
source/README.en.md
notebooks/Haas_Japanese_Colab_en.ipynb
```

`locales/en.json` གཞི་འཛིན་པར་གཞི་ཨིན། ཇ་པཱན་སྐད་ `locales/ja.json` ནང་བཞག་ཡོད།

```bash
python scripts/sync_from_english.py
python scripts/build_languages.py
python scripts/build_notebooks.py
python scripts/build_readmes.py
python scripts/check_repository.py
```

སྐད་བསྒྱུར་བདག་འཛིན་འདི་ CI ལས་སོ་སོ་ཨིན།

## ཆོག་ཐམ།

མཛོད་ཁང་འདི་ MIT ཆོག་ཐམ་འོག་ལུ་ཡོད། Third Intelligence དཔེ་ཚད་འདི་ནཱ་ལུ་བསྐྱར་འགྲེམས་མི་འབད་བར་ **Apache-2.0** གི་འོག་ལུ་ཡོད། ཕྱི་ཁའི་བརྟེན་ཆས་གཞན་ཚུ་ལུ་རང་སོའི་ཆོག་ཐམ་ཡོད།
