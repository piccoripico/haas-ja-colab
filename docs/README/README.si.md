# Haas Japanese Colab

Third Intelligence හි **Haas-ja-v1.5** භාවිතයෙන් ජපන් ශ්‍රව්‍ය සහ දෘශ්‍ය පිටපත් කිරීම සඳහා Google Colab සටහන් පොත.

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/piccoripico/haas-ja-colab/blob/main/notebooks/Haas_Japanese_Colab_si.ipynb)

## විශේෂාංග

- **නොමිලේ:** Google Colab හි නොමිලේ GPU ධාවන පරිසරය මත ක්‍රියාත්මක වේ.
- **ජපන් ASR:** වැඩිදියුණු කළ ඝෝෂා ප්‍රතිරෝධය සහ විරාම ලකුණු සහිත [`third-intelligence/Haas-ja-v1.5`](https://huggingface.co/third-intelligence/Haas-ja-v1.5) (~0.63B පරාමිති) භාවිතා කරයි.
- **ප්‍රතිදාන ශෛලීන්:** `intended` (පෙරනිමි) සහ `verbatim` අතර මාරු වන්න.
- **ෆෝකස් මාදිලිය:** කටහඬවල් එකවර ඇසෙන විට එක් කථිකයෙකු වෙත අවධානය යොමු කිරීමට තත්පර 0.5–60 යොමු හඬ පටයක් ලබා දෙන්න.
- **අභිරුචි වචන මාලාව:** විකල්ප උච්චාරණ සමඟ නම් සහ තාක්ෂණික පද ශක්තිමත් කරන්න.
- **විකල්ප වේගවත් එන්ජිම:** `USE_FAST_ENGINE` පෙරනිමියෙන් `False` වේ; දිගු හෝ සමූහ ධාවන සඳහා සක්‍රීය කරන්න (Colab T4 මත පළමු සම්පාදනය ~මිනිත්තු 2).
- **වේලා මුද්‍රා සහ උපසිරැසි:** `subtitle` ආසන්න කොටස් සීමාවන් සහිත SRT ජනනය කරයි; `none` වේලා අක්‍රීය කරයි.
- **දිගු ගොනු සැකසීම:** දිගු ශ්‍රව්‍ය සහ දෘශ්‍ය ගොනුද සකසයි.
- **Google Drive සහාය:** සෘජුවම උඩුගත කරන්න හෝ Google Drive වෙතින් කියවන්න; ප්‍රතිදාන ZIP Drive හි සුරැකිය හැකිය.
- **බහු ප්‍රතිදාන:** TXT, Markdown, JSON, CSV, XLSX, SRT, manifest සහ ZIP.

## භාවිතා කරන ආකාරය

1. **1. Settings** හි `INPUT_MODE` තෝරා අවශ්‍ය නම් අනෙකුත් සැකසුම් සකසන්න.
2. **Runtime → Run all** තෝරන්න.
3. `INPUT_MODE = "upload"` සමඟ **2. File selection / Google Drive mount** හි ගොනු තෝරන්න.
4. සැකසීම අවසන් වූ පසු ZIP ස්වයංක්‍රීයව බාගත වේ.

## ප්‍රතිදාන ශෛලිය, ෆෝකස් මාදිලිය සහ අභිරුචි වචන මාලාව

- `OUTPUT_STYLE`: `intended` (පෙරනිමි) පිරිසිදු පෙළ ලබා දෙයි; `verbatim` වචනානුසාරයෙන් පිටපත් කරයි.
- `USE_FAST_ENGINE`: `True` විට `haas_asr.fast.accelerate(model)` සක්‍රීය කරයි (`False` පෙරනිමිය).
- `ENABLE_FOCUS_MODE` / `FOCUS_SPEAKER_PATH`: කොටස 2 හි තත්පර 0.5–60 ක්ලිප් උඩුගත කිරීමට හිස්ව තබන්න හෝ MyDrive මාර්ගයක් (හෝ සම්පූර්ණ මාර්ගයක්) දෙන්න.
- `CUSTOM_VOCABULARY`: `Term=reading1,reading2; Term2=reading` ඇතුළත් කරන්න (උච්චාරණ සාමාන්‍යයෙන් කානා වලින්; `=reading` විකල්ප වේ).

## වේලා මුද්‍රා මාදිලි

- `none`: වේලා තොරතුරු නැත.
- `subtitle`: ශ්‍රව්‍ය කොටස්වල ආසන්න ආරම්භ/අවසන් වේලාවන් සහිත SRT (වචන මට්ටමින් නොවේ).

## විකේතකය

Haas-ja-v1.5 භාවිතා කරන්නේ TDT පමණි; CTC නොමැත.

## දිගු ගොනු

`CHUNK_SECONDS` දිගු ගොනු සඳහා අභ්‍යන්තර කොටස් කාලසීමාව පාලනය කරයි. බොහෝ අවස්ථාවල පෙරනිමි අගය නිර්දේශ කෙරේ.

## දේශීයකරණය කළ UI

ASR මාදිලිය **ජපන් භාෂාව සඳහා පමණි**. README සහ Colab UI දේශීයකරණය **ISO 639 Set 1 හි සියලුම සක්‍රීය භාෂා 183** (`sh` හැර) ආවරණය කරයි.

ඉංග්‍රීසි (`en`) මූලික පරිවර්තන මූලාශ්‍රයයි. ජපන් (`ja`) සමාලෝචනය කළ පරිවර්තනය වන අතර ප්‍රධාන `README.md` ලෙස පිටපත් කෙරේ. අනෙකුත් භාෂා 181 ඉංග්‍රීසියෙන් පරිවර්තනය කර ඇත.

## සටහන්

- GPU නොමැති නම් සටහන් පොත නතර වේ.
- පළමු ධාවනයේදී NeMo සහ මාදිලිය (~1.29 GB) බාගත වේ.
- දිගු ශ්‍රව්‍ය අභ්‍යන්තර කොටස් වශයෙන් සකසනු ලැබේ, එය සීමාවන්හි හඳුනාගැනීමට බලපෑ හැකිය.

## මූලික මූලාශ්‍රය සහ ජනනය

පරිවර්තනය කළ හැකි canonical sources:

```text
source/README.en.md
notebooks/Haas_Japanese_Colab_en.ipynb
```

`locales/en.json` සමමුහුර්ත කළ මූලික පිටපතයි. ජපන් `locales/ja.json` හි නඩත්තු කෙරේ.

```bash
python scripts/sync_from_english.py
python scripts/build_languages.py
python scripts/build_notebooks.py
python scripts/build_readmes.py
python scripts/check_repository.py
```

පරිවර්තන නඩත්තුව සාමාන්‍ය CI වෙතින් වෙන් කර ඇත.

## බලපත්‍රය

මෙම ගබඩාව MIT බලපත්‍රය යටතේ පවතී. Third Intelligence මාදිලිය මෙහි නැවත බෙදා හරිනු නොලබන අතර **Apache-2.0** මගින් පාලනය වේ. තෙවන පාර්ශ්වීය පරායත්තතා තමන්ගේම බලපත්‍ර රඳවා ගනී.
