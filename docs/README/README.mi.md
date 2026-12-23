# Haas Japanese Colab

Puka tuhipoka Google Colab hei tuhi i te oro me te ataata reo Hapanihi mā te **Haas-ja-v1.5** nā Third Intelligence.

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/piccoripico/haas-ja-colab/blob/main/notebooks/Haas_Japanese_Colab_mi.ipynb)

## Ngā Āhuatanga

- **Kore utu:** Ka rere i runga i te GPU kore utu o Google Colab.
- **ASR Reo Hapanihi:** Ka whakamahi i te [`third-intelligence/Haas-ja-v1.5`](https://huggingface.co/third-intelligence/Haas-ja-v1.5) (~0.63B tawhā) me te pai ake o te ātete haruru me ngā tohu kōrero.
- **Ngā kāhua putanga:** Hurihia i waenga i te `intended` (taunoa) me te `verbatim`.
- **Aratau arotahi:** Homai he topenga tauira 0.5–60 hēkona o te kaikōrero kotahi kia arotahi ai ki a ia ina inaki ngā reo.
- **Kuputaka ritenga:** Whakakaha i ngā ingoa me ngā kupu hangarau mā ngā pānuitanga kōwhiringa.
- **Pūkaha tere kōwhiringa:** He `False` te `USE_FAST_ENGINE` hei taunoa; whakakāngia mō ngā mahi roa, maha rānei (~2 meneti te whakahiato tuatahi i Colab T4).
- **Tohu wā me ngā kupu hauraro:** Ka waihanga a `subtitle` i te SRT me ngā rohe wāhanga tata; ka whakaweto a `none` i te wā.
- **Tukatuka kōnae roa:** Ka tautoko hoki i ngā kōnae oro me te ataata roa.
- **Tautoko Google Drive:** Tukuake tika, pānui rānei mai i Google Drive; ka taea te tiaki i te ZIP ki Drive.
- **Ngā putanga maha:** TXT, Markdown, JSON, CSV, XLSX, SRT, manifest me te ZIP.

## Te Whakamahi

1. Kōwhiria te `INPUT_MODE` i **1. Settings** ka whakatika i ētahi atu tautuhinga mēnā e hiahiatia ana.
2. Kōwhiria **Runtime → Run all**.
3. Me te `INPUT_MODE = "upload"`, kōwhiria ngā kōnae i **2. File selection / Google Drive mount**.
4. Ka tikiake aunoa te ZIP putanga ina oti.

## Kāhua putanga, aratau arotahi me te kuputaka ritenga

- `OUTPUT_STYLE`: Ka homai a `intended` (taunoa) i te tuhinga mā; ka tuhi a `verbatim` i ia kupu pū.
- `USE_FAST_ENGINE`: ka whakakā i te `haas_asr.fast.accelerate(model)` ina `True` (`False` taunoa).
- `ENABLE_FOCUS_MODE` / `FOCUS_SPEAKER_PATH`: waiho kia wātea hei tukuake 0.5–60 hēkona i te wāhanga 2, tohua rānei he ara i MyDrive (he ara katoa rānei).
- `CUSTOM_VOCABULARY`: tāuruhia `Term=reading1,reading2; Term2=reading` (he kana ngā pānuitanga; he kōwhiringa te `=reading`).

## Ngā aratau tohu wā

- `none`: kāore he mōhiohio wā.
- `subtitle`: SRT me ngā wā tīmata/mutu tata o ngā wāhanga (ehara i te taumata kupu).

## Pūwetewaehere

Ka whakamahi a Haas-ja-v1.5 i te TDT anake; kāore te CTC i te wātea.

## Ngā kōnae roa

Ka whakahaere a `CHUNK_SECONDS` i te roa o ngā wāhanga o roto mō ngā kōnae roa. Ko te uara taunoa e tūtohua ana i te nuinga o ngā wā.

## Atanga reo maha

Ko te tauira ASR tonu mō te **reo Hapanihi anake**. Ka kapi i te whakamāoritanga README me Colab UI ngā **reo hoi 183 katoa o ISO 639 Set 1** (hāunga te `sh`).

Ko te reo Ingarihi (`en`) te pūtake whakamāori matua. Ko te reo Hapanihi (`ja`) he whakamāoritanga kua arotakengia, ka tāruatia hei `README.md`. Ko ērā atu reo 181 i whakamāoritia mai i te reo Ingarihi.

## Ngā Tuhipoka

- Ka tū te puka tuhipoka mēnā kāore he GPU.
- Ka tikiake te rerenga tuatahi i a NeMo me te tauira (~1.29 GB).
- Ka tukatukahia te oro roa mā ngā wāhanga o roto.

## Pūtake matua me te hanga

Ngā pūtake matua ka taea te whakamāori:

```text
source/README.en.md
notebooks/Haas_Japanese_Colab_en.ipynb
```

Ko `locales/en.json` te tārua pūtake. Kei `locales/ja.json` te reo Hapanihi.

```bash
python scripts/sync_from_english.py
python scripts/build_languages.py
python scripts/build_notebooks.py
python scripts/build_readmes.py
python scripts/check_repository.py
```

Kua wehea te tiaki whakamāoritanga i te CI noa.

## Raihana

Kei raro tēnei pātaka i te Raihana MIT. Kāore te tauira Third Intelligence e tohatoha anōhia i konei, ā, kei raro i te **Apache-2.0**. Ka pupuri ngā whakawhirinakitanga tuatoru i ō rātou ake raihana.
