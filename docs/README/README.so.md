# Haas Japanese Colab

Buug Google Colab ah oo loogu talagalay in maqalka iyo muuqaalka afka Jabbaanka qoraal loogu beddelo iyadoo la adeegsanayo **Haas-ja-v1.5** ee Third Intelligence.

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/piccoripico/haas-ja-colab/blob/main/notebooks/Haas_Japanese_Colab_so.ipynb)

## Astaamaha

- **Bilaash:** Wuxuu ku shaqeeyaa GPU runtime-ka bilaashka ah ee Google Colab.
- **ASR Afka Jabbaanka:** Wuxuu adeegsadaa [`third-intelligence/Haas-ja-v1.5`](https://huggingface.co/third-intelligence/Haas-ja-v1.5) (~0.63B parameters) oo leh u adkaysi buuq iyo calaamado qoraal oo la wanaajiyay.
- **Qaababka qoraalka:** Kala dooro `intended` (caadi) iyo `verbatim`.
- **Habka diiradda:** Ku dar 0.5–60 s maqal tixraac ah oo hal qof ah si diiradda loogu saaro isaga marka codad isku dhacaan.
- **Qaamuuska gaarka ah:** Xooji magacyada iyo ereyada farsamada adigoo ku daraya qaabka akhriska.
- **Mishiinka degdegga ah (ikhtiyaari):** `USE_FAST_ENGINE` waa `False` bilowga; daar shaqooyinka dhaadheer ama badan (~2 daqiiqo isu-duwidda koowaad ee Colab T4).
- **Calaamadaha waqtiga iyo qoraalka hoose:** `subtitle` wuxuu sameeyaa SRT leh xuduudo qiyaas ah; `none` wuxuu damiyaa waqtiga.
- **Faylasha dhaadheer:** Wuxuu kaloo taageeraa faylasha maqalka iyo muuqaalka ee dhaadheer.
- **Taageerada Google Drive:** Si toos ah u soo geli ama ka akhri Google Drive; ZIP-ka waxaa lagu kaydin karaa Drive.
- **Wax-soo-saar badan:** TXT, Markdown, JSON, CSV, XLSX, SRT, manifest iyo ZIP.

## Isticmaalka

1. Ka dooro `INPUT_MODE` qaybta **1. Settings** oo hagaaji dejimaha kale haddii loo baahdo.
2. Dooro **Runtime → Run all**.
3. Iyadoo `INPUT_MODE = "upload"`, ka dooro faylasha qaybta **2. File selection / Google Drive mount**.
4. ZIP-ka natiijada si toos ah ayuu u soo degayaa marka hawshu dhammaato.

## Qaabka qoraalka, habka diiradda iyo qaamuuska gaarka ah

- `OUTPUT_STYLE`: `intended` (caadi) wuxuu bixiyaa qoraal nadiif ah; `verbatim` wuxuu u qoraa erey erey.
- `USE_FAST_ENGINE`: marka uu yahay `True` wuxuu daaraa `haas_asr.fast.accelerate(model)` (`False` bilowga).
- `ENABLE_FOCUS_MODE` / `FOCUS_SPEAKER_PATH`: u dhaaf bannaan si aad qaybta 2 uga soo geliso 0.5–60 s ama qor jidka MyDrive (ama jidka buuxa).
- `CUSTOM_VOCABULARY`: geli `Term=reading1,reading2; Term2=reading` (akhrisku badanaa waa kana; `=reading` waa ikhtiyaari).

## Qaababka calaamadda waqtiga

- `none`: wax xog waqti ah ma jiro.
- `subtitle`: SRT leh waqtiyo bilow/dhammaad oo qiyaas ah oo qaybaha maqalka ah (ma aha heer erey).

## Decoder

Haas-ja-v1.5 wuxuu adeegsadaa TDT keliya; CTC ma jiro.

## Faylasha dhaadheer

`CHUNK_SECONDS` wuxuu xakameeyaa muddada qaybaha gudaha ee faylasha dhaadheer. Qiimaha caadiga ah ayaa lagula taliyaa xaaladaha badankooda.

## UI-ga luqadaha badan

Moodalka ASR laftiisu wuxuu u gaar yahay **afka Jabbaanka keliya**. Turjumaadda README iyo Colab UI waxay dabooshaa **dhammaan 183 luqadood ee firfircoon ee ISO 639 Set 1** (marka laga reebo `sh`).

Ingiriiska (`en`) waa isha rasmiga ah ee turjumaadda. Jabbaanka (`ja`) waa turjumaad dib loo eegay waxaana loo koobiyeeyaa `README.md`. 181-ka luqadood ee kale waxaa laga turjumay Ingiriiska.

## Fiiro gaar ah

- Buuggu wuu joogsadaa haddii uusan jirin GPU.
- Socodka koowaad wuxuu soo dejiyaa NeMo iyo moodalka (~1.29 GB).
- Maqalka dheer waxaa loogu shaqeeyaa qaybo gudaha ah, taas oo saamayn karta aqoonsiga xuduudaha.

## Isha rasmiga ah iyo samaynta

Ilaha asalka ah ee la turjumi karo:

```text
source/README.en.md
notebooks/Haas_Japanese_Colab_en.ipynb
```

`locales/en.json` waa koobiga rasmiga ah ee la waafajiyay. Jabbaanka waxaa lagu hayaa `locales/ja.json`.

```bash
python scripts/sync_from_english.py
python scripts/build_languages.py
python scripts/build_notebooks.py
python scripts/build_readmes.py
python scripts/check_repository.py
```

Dayactirka turjumaadda wuxuu ka gooni yahay CI-ga caadiga ah.

## Shatiga

Kaydkan wuxuu hoos yimaadaa Shatiga MIT. Moodalka Third Intelligence halkan dib looguma qaybiyo waxaana xukuma **Apache-2.0**. Ku-tiirsanaanta dhinacyada kale waxay haystaan shatiyadooda gaarka ah.
