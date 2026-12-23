# Haas Japanese Colab

מחברת Google Colab לתמלול אודיו ווידאו ביפנית עם **Haas-ja-v1.5** של Third Intelligence.

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/piccoripico/haas-ja-colab/blob/main/notebooks/Haas_Japanese_Colab_he.ipynb)

## תכונות

- **חינמי:** פועל בסביבת ה-GPU החינמית של Google Colab.
- **ASR ליפנית:** משתמש ב-[`third-intelligence/Haas-ja-v1.5`](https://huggingface.co/third-intelligence/Haas-ja-v1.5) (~0.63B פרמטרים) עם עמידות משופרת לרעש ופיסוק משופר.
- **סגנונות פלט:** מעבר בין `intended` (ברירת מחדל) ל-`verbatim`.
- **מצב מיקוד:** ספקו קטע ייחוס בן 0.5–60 שניות של דובר אחד כדי להתמקד בו בעת חפיפת קולות.
- **אוצר מילים מותאם אישית:** חיזוק שמות ומונחים טכניים באמצעות קריאות אופציונליות.
- **מנוע מהיר אופציונלי:** `USE_FAST_ENGINE` כבוי כברירת מחדל (`False`); הפעילו לעיבוד ארוך או אצווה (~2 דקות להידור ראשון ב-Colab T4).
- **חותמות זמן וכתוביות:** `subtitle` מייצר SRT עם גבולות מקטעים משוערים; `none` מבטל תזמון.
- **עיבוד קבצים ארוכים:** תומך גם בקובצי אודיו ווידאו ארוכים.
- **תמיכה ב-Google Drive:** העלאה ישירה או קריאה מ-Google Drive; ניתן לשמור את קובץ ה-ZIP ב-Drive.
- **פורמטים מרובים:** TXT, Markdown, JSON, CSV, XLSX, SRT, manifest ו-ZIP.

## אופן השימוש

1. בחרו `INPUT_MODE` בסעיף **1. Settings** והתאימו הגדרות אחרות לפי הצורך.
2. בחרו **Runtime → Run all**.
3. כאשר `INPUT_MODE = "upload"`, בחרו קבצים בסעיף **2. File selection / Google Drive mount**.
4. קובץ ה-ZIP יורד אוטומטית בסיום העיבוד.

## סגנון פלט, מצב מיקוד ואוצר מילים מותאם אישית

- `OUTPUT_STYLE`: `intended` (ברירת מחדל) מפיק טקסט נקי ללא מילות מילוי; `verbatim` מתמלל מילה במילה.
- `USE_FAST_ENGINE`: מפעיל את `haas_asr.fast.accelerate(model)` כאשר ערכו `True` (`False` כברירת מחדל).
- `ENABLE_FOCUS_MODE` / `FOCUS_SPEAKER_PATH`: השאירו ריק להעלאת קטע (0.5–60 שניות) בסעיף 2, או ספקו נתיב ב-MyDrive (או נתיב מוחלט).
- `CUSTOM_VOCABULARY`: הזינו `Term=reading1,reading2; Term2=reading` (הקריאות בדרך כלל בקאנה; ניתן להשמיט `=reading`).

## מצבי חותמות זמן

- `none`: ללא מידע תזמון.
- `subtitle`: קובץ SRT עם זמני התחלה/סיום משוערים של מקטעים (לא יישור ברמת מילה).

## מפענח

Haas-ja-v1.5 משתמש ב-TDT בלבד; CTC אינו זמין.

## קבצים ארוכים

`CHUNK_SECONDS` שולט במשך המקטעים הפנימיים עבור קבצים ארוכים. ברוב המקרים מומלץ להשאיר את ערך ברירת המחדל.

## ממשק משתמש מתורגם

מודל ה-ASR עצמו מיועד **ליפנית בלבד**. תרגום ה-README וממשק Colab מכסה את כל **183 השפות הפעילות ב-ISO 639 Set 1** (למעט `sh` שהוצאה משימוש).

אנגלית (`en`) היא מקור התרגום הקנוני. יפנית (`ja`) היא תרגום מבוקר ומועתקת לשורש כ-`README.md`. יתר 181 השפות מתורגמות מאנגלית.

## הערות

- המחברת נעצרת אם אין GPU זמין.
- ההרצה הראשונה מורידה את NeMo ואת המודל (~1.29 GB).
- אודיו ארוך מעובד במקטעים פנימיים, מה שעלול להשפיע על הזיהוי בגבולות.

## מקור קנוני והפקה

מקורות קנוניים לתרגום:

```text
source/README.en.md
notebooks/Haas_Japanese_Colab_en.ipynb
```

`locales/en.json` הוא העותק הקנוני המסונכרן. יפנית מתוחזקת ב-`locales/ja.json`.

```bash
python scripts/sync_from_english.py
python scripts/build_languages.py
python scripts/build_notebooks.py
python scripts/build_readmes.py
python scripts/check_repository.py
```

תחזוקת התרגומים מופרדת מ-CI רגיל.

## רישיון

מאגר זה מופץ תחת רישיון MIT. המודל של Third Intelligence אינו מופץ כאן מחדש וכפוף לרישיון **Apache-2.0**. תלויות צד שלישי שומרות על הרישיונות שלהן.
