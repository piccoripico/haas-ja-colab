# Haas Japanese Colab

Third Intelligence ના **Haas-ja-v1.5** દ્વારા જાપાનીઝ ઓડિયો અને વિડિયો ટ્રાન્સક્રાઇબ કરવા માટે Google Colab નોટબુક.

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/piccoripico/haas-ja-colab/blob/main/notebooks/Haas_Japanese_Colab_gu.ipynb)

## વિશેષતાઓ

- **મફત:** Google Colab ના મફત GPU રનટાઇમ પર ચાલે છે.
- **જાપાનીઝ ASR:** સુધારેલ ઘોંઘાટ પ્રતિકાર અને વિરામચિહ્નો સાથે [`third-intelligence/Haas-ja-v1.5`](https://huggingface.co/third-intelligence/Haas-ja-v1.5) (~0.63B પેરામીટર) વાપરે છે.
- **આઉટપુટ શૈલીઓ:** `intended` (ડિફૉલ્ટ) અને `verbatim` વચ્ચે બદલો.
- **ફોકસ મોડ:** અવાજો ભેગા થાય ત્યારે એક વક્તા પર ધ્યાન કેન્દ્રિત કરવા 0.5–60 સેકન્ડની રેફરન્સ ક્લિપ આપો.
- **કસ્ટમ શબ્દભંડોળ:** નામો અને ટેકનિકલ શબ્દોની ઓળખ સુધારો.
- **વૈકલ્પિક ઝડપી એન્જિન:** `USE_FAST_ENGINE` ડિફૉલ્ટ રીતે `False` છે; લાંબી કે બેચ ફાઇલો માટે ચાલુ કરો (Colab T4 પર પ્રથમ કમ્પાઇલેશન ~2 મિનિટ).
- **ટાઇમસ્ટેમ્પ અને સબટાઇટલ:** `subtitle` અંદાજિત ભાગોની મર્યાદા સાથે SRT બનાવે છે; `none` સમય બંધ કરે છે.
- **લાંબી ફાઇલો:** લાંબી ઓડિયો અને વિડિયો ફાઇલો પણ પ્રોસેસ થઈ શકે છે.
- **Google Drive સપોર્ટ:** સીધી અપલોડ કરો અથવા Google Drive માંથી વાંચો; આઉટપુટ ZIP Drive માં સાચવી શકાય છે.
- **અનેક આઉટપુટ:** TXT, Markdown, JSON, CSV, XLSX, SRT, manifest અને ZIP.

## ઉપયોગની રીત

1. **1. Settings** માં `INPUT_MODE` પસંદ કરો અને જરૂર મુજબ અન્ય સેટિંગ્સ ગોઠવો.
2. **Runtime → Run all** પસંદ કરો.
3. `INPUT_MODE = "upload"` સાથે **2. File selection / Google Drive mount** માં ફાઇલો પસંદ કરો.
4. પ્રક્રિયા પૂર્ણ થયા પછી આઉટપુટ ZIP આપમેળે ડાઉનલોડ થાય છે.

## આઉટપુટ શૈલી, ફોકસ મોડ અને કસ્ટમ શબ્દભંડોળ

- `OUTPUT_STYLE`: `intended` (ડિફૉલ્ટ) સ્વચ્છ અને વાંચી શકાય તેવું લખાણ આપે છે; `verbatim` જેમ બોલાયું તેમ લખે છે.
- `USE_FAST_ENGINE`: `True` હોય ત્યારે `haas_asr.fast.accelerate(model)` સક્રિય કરે છે (ડિફૉલ્ટ `False`).
- `ENABLE_FOCUS_MODE` / `FOCUS_SPEAKER_PATH`: વિભાગ 2 માં 0.5–60 સેકન્ડની ક્લિપ અપલોડ કરવા ખાલી રાખો અથવા MyDrive નો પાથ (અથવા પૂર્ણ પાથ) આપો.
- `CUSTOM_VOCABULARY`: `Term=reading1,reading2; Term2=reading` લખો (ઉચ્ચારણ સામાન્ય રીતે કાનામાં; `=reading` વૈકલ્પિક છે).

## ટાઇમસ્ટેમ્પ મોડ્સ

- `none`: સમયની કોઈ માહિતી નહીં.
- `subtitle`: ભાગોના અંદાજિત શરૂઆત/અંત સમય સાથે SRT (શબ્દ-સ્તરનું સંરેખણ નથી).

## ડીકોડર

Haas-ja-v1.5 માત્ર TDT વાપરે છે; CTC ઉપલબ્ધ નથી.

## લાંબી ફાઇલો

`CHUNK_SECONDS` લાંબી ફાઇલો માટે આંતરિક ભાગની અવધિ નિયંત્રિત કરે છે. મોટા ભાગના કિસ્સાઓમાં ડિફૉલ્ટ મૂલ્ય ભલામણ કરાય છે.

## સ્થાનિકીકૃત UI

ASR મોડેલ પોતે **માત્ર જાપાનીઝ માટે** છે. README અને Colab UI નું સ્થાનિકીકરણ તમામ **183 સક્રિય ISO 639 Set 1 ભાષાઓ** (`sh` સિવાય) આવરી લે છે.

અંગ્રેજી (`en`) મુખ્ય અનુવાદ સ્ત્રોત છે. જાપાનીઝ (`ja`) સમીક્ષિત અનુવાદ છે અને મુખ્ય `README.md` તરીકે કૉપિ થાય છે. બાકીની 181 ભાષાઓ અંગ્રેજીમાંથી અનુવાદિત છે.

## નોંધ

- GPU ઉપલબ્ધ ન હોય તો નોટબુક અટકી જાય છે.
- પ્રથમ વખત ચલાવતી વખતે NeMo અને મોડેલ (~1.29 GB) ડાઉનલોડ થાય છે.
- લાંબો ઓડિયો આંતરિક ભાગોમાં પ્રોસેસ થાય છે, જે સીમાઓ પર ઓળખને અસર કરી શકે છે.

## મુખ્ય સ્ત્રોત અને નિર્માણ

Canonical અનુવાદયોગ્ય સ્ત્રોત:

```text
source/README.en.md
notebooks/Haas_Japanese_Colab_en.ipynb
```

`locales/en.json` સમન્વયિત મુખ્ય સ્નેપશોટ છે. જાપાનીઝ `locales/ja.json` માં જાળવવામાં આવે છે.

```bash
python scripts/sync_from_english.py
python scripts/build_languages.py
python scripts/build_notebooks.py
python scripts/build_readmes.py
python scripts/check_repository.py
```

અનુવાદ જાળવણી સામાન્ય CI થી અલગ છે.

## લાઇસન્સ

આ રિપોઝિટરી MIT લાઇસન્સ હેઠળ છે. Third Intelligence મોડેલ અહીં પુનઃવિતરિત કરવામાં આવતું નથી અને તે **Apache-2.0** ને આધીન છે. તૃતીય-પક્ષ નિર્ભરતાઓના પોતાના લાઇસન્સ લાગુ રહે છે.
