# Haas Japanese Colab

Google Colab jegyzetfüzet japán hang- és videófájlok átírásához a Third Intelligence **Haas-ja-v1.5** modelljével.

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/piccoripico/haas-ja-colab/blob/main/notebooks/Haas_Japanese_Colab_hu.ipynb)

## Funkciók

- **Ingyenes:** A Google Colab ingyenes GPU-futtatókörnyezetén fut.
- **Japán ASR:** A [`third-intelligence/Haas-ja-v1.5`](https://huggingface.co/third-intelligence/Haas-ja-v1.5) (~0.63B paraméteres) modellt használja, javított zajtűréssel és központozással.
- **Kimeneti stílusok:** Váltson `intended` (alapértelmezett) és `verbatim` között.
- **Fókuszmód:** Adjon meg 0.5–60 mp-es referenciahangot egy beszélőről, hogy hangok átfedésekor rá összpontosítson az átírás.
- **Egyéni szótár:** Erősítse a nevek és szakkifejezések felismerését opcionális olvasatokkal.
- **Opcionális gyors motor:** A `USE_FAST_ENGINE` alapértelmezett értéke `False`; hosszú vagy kötegelt futtatáshoz kapcsolja be (kb. 2 perc első fordítás Colab T4-en).
- **Időbélyegek és feliratok:** A `subtitle` közelítő szakaszhatárokkal generál SRT-t; a `none` kikapcsolja az időzítést.
- **Hosszú fájlok feldolgozása:** Hosszú hang- és videófájlokat is támogat.
- **Google Drive támogatás:** Közvetlen feltöltés vagy olvasás Google Drive-ról; a kimeneti ZIP Drive-ra menthető.
- **Több kimenet:** TXT, Markdown, JSON, CSV, XLSX, SRT, manifest és ZIP.

## Használat

1. Válassza ki az `INPUT_MODE` értékét az **1. Settings** részben, és szükség esetén módosítsa a többi beállítást.
2. Válassza a **Runtime → Run all** opciót.
3. Ha `INPUT_MODE = "upload"`, válassza ki a fájlokat a **2. File selection / Google Drive mount** részben.
4. A kimeneti ZIP feldolgozás után automatikusan letöltődik.

## Kimeneti stílus, fókuszmód és egyéni szótár

- `OUTPUT_STYLE`: az `intended` (alapértelmezett) tiszta szöveget ad töltelékszavak nélkül; a `verbatim` szó szerint ír át.
- `USE_FAST_ENGINE`: `True` esetén engedélyezi a `haas_asr.fast.accelerate(model)` motort (alapértelmezett `False`).
- `ENABLE_FOCUS_MODE` / `FOCUS_SPEAKER_PATH`: hagyja üresen a 2. részben való feltöltéshez (0.5–60 mp), vagy adjon meg MyDrive alatti (vagy abszolút) elérési utat.
- `CUSTOM_VOCABULARY`: adja meg `Term=reading1,reading2; Term2=reading` formátumban (az olvasatok általában kanával; a `=reading` elhagyható).

## Időbélyeg-módok

- `none`: nincs időzítési információ.
- `subtitle`: SRT a hangszakaszok közelítő kezdő-/záróidejével (nem szószintű igazítás).

## Dekóder

A Haas-ja-v1.5 csak TDT-t használ; a CTC nem érhető el.

## Hosszú fájlok

A `CHUNK_SECONDS` szabályozza a hosszú fájlok belső szakaszainak hosszát. A legtöbb esetben az alapértelmezett érték ajánlott.

## Lokalizált felhasználói felület

Maga az ASR-modell **csak japán nyelvű**. A README és a Colab felület lokalizációja lefedi mind a **183 aktív ISO 639 Set 1 nyelvet** (az elavult `sh` kivételével).

Az angol (`en`) a kanonikus fordítási forrás. A japán (`ja`) lektorált fordítás, és ez másolódik a gyökérkönyvtár `README.md` fájljába. A többi 181 nyelv angolból készült.

## Megjegyzések

- A jegyzetfüzet leáll, ha nem érhető el GPU.
- Az első futtatás letölti a NeMo-t és a modellt (~1.29 GB).
- A hosszú hanganyag belső szakaszokban kerül feldolgozásra, ami befolyásolhatja a felismerést a határokon.

## Kanonikus forrás és generálás

Kanonikus fordítható források:

```text
source/README.en.md
notebooks/Haas_Japanese_Colab_en.ipynb
```

A `locales/en.json` a szinkronizált kanonikus pillanatkép. A japán fordítás a `locales/ja.json` fájlban szerepel.

```bash
python scripts/sync_from_english.py
python scripts/build_languages.py
python scripts/build_notebooks.py
python scripts/build_readmes.py
python scripts/check_repository.py
```

A fordítások karbantartása elkülönül a normál CI-től.

## Licenc

Ez a tároló az MIT licenc alatt áll. A Third Intelligence modell nem kerül itt továbbterjesztésre, és **Apache-2.0** licenc vonatkozik rá. A külső függőségek megtartják saját licencüket.
