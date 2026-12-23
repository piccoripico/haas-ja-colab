# Haas Japanese Colab

Google Colab -muistikirja japaninkielisen äänen ja videon litterointiin Third Intelligencen **Haas-ja-v1.5**-mallilla.

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/piccoripico/haas-ja-colab/blob/main/notebooks/Haas_Japanese_Colab_fi.ipynb)

## Ominaisuudet

- **Ilmainen:** Toimii Google Colabin ilmaisessa GPU-ajoajassa.
- **Japaninkielinen ASR:** Käyttää [`third-intelligence/Haas-ja-v1.5`](https://huggingface.co/third-intelligence/Haas-ja-v1.5) (~0.63B parametria) parannetulla melunsiedolla ja välimerkityksellä.
- **Tulostustyylit:** Vaihda `intended` (oletus) ja `verbatim` välillä.
- **Fokustila:** Anna 0.5–60 s viiteäänite yhdestä puhujasta keskittyäksesi häneen äänten mennessä päällekkäin.
- **Mukautettu sanasto:** Vahvista nimien ja termien tunnistusta valinnaisilla lukutavoilla.
- **Valinnainen nopea moottori:** `USE_FAST_ENGINE` on oletuksena `False`; ota käyttöön pitkille tai eräajoille (~2 minuuttia ensimmäiseen kääntämiseen Colab T4:llä).
- **Aikaleimat ja tekstitykset:** `subtitle` luo SRT:n arvioiduilla osien rajoilla; `none` poistaa aikaleimat.
- **Pitkien tiedostojen käsittely:** Tukee myös pitkiä ääni- ja videotiedostoja.
- **Google Drive -tuki:** Lataa suoraan tai lue Google Drivesta; tuloste-ZIP voidaan tallentaa Driveen.
- **Useita tulosteita:** TXT, Markdown, JSON, CSV, XLSX, SRT, manifest ja ZIP.

## Käyttö

1. Valitse `INPUT_MODE` kohdassa **1. Settings** ja säädä muita asetuksia tarvittaessa.
2. Valitse **Runtime → Run all**.
3. Kun `INPUT_MODE = "upload"`, valitse tiedostot kohdassa **2. File selection / Google Drive mount**.
4. Tuloste-ZIP latautuu automaattisesti käsittelyn jälkeen.

## Tulostustyyli, fokustila ja mukautettu sanasto

- `OUTPUT_STYLE`: `intended` (oletus) tuottaa siistin tekstin ilman täytesanoja; `verbatim` litteroi sanatarkasti.
- `USE_FAST_ENGINE`: ottaa käyttöön `haas_asr.fast.accelerate(model)` arvolla `True` (`False` oletuksena).
- `ENABLE_FOCUS_MODE` / `FOCUS_SPEAKER_PATH`: jätä tyhjäksi ladataksesi 0.5–60 s klipin kohdassa 2 tai anna polku MyDrivessa (tai absoluuttinen polku).
- `CUSTOM_VOCABULARY`: syötä `Term=reading1,reading2; Term2=reading` (lukutavat yleensä kanalla; `=reading` on valinnainen).

## Aikaleimatilat

- `none`: ei aikatietoja.
- `subtitle`: SRT arvioiduilla ääniosien alku-/loppuajoilla (ei sanatasoista kohdistusta).

## Dekooderi

Haas-ja-v1.5 käyttää vain TDT:tä; CTC ei ole käytettävissä.

## Pitkät tiedostot

`CHUNK_SECONDS` säätää sisäisten osien pituutta pitkille tiedostoille. Oletusarvoa suositellaan useimmissa tapauksissa.

## Lokalisoitu käyttöliittymä

Itse ASR-malli on **vain japanille**. README:n ja Colab-käyttöliittymän lokalisointi kattaa kaikki **183 aktiivista ISO 639 Set 1 -kieltä** (vanhentunut `sh` poisluettuna).

Englanti (`en`) on kanoninen käännöslähde. Japani (`ja`) on tarkistettu käännös ja kopioidaan juuren `README.md`-tiedostoksi. Muut 181 kieltä on käännetty englannista.

## Huomioitavaa

- Muistikirja pysähtyy, jos GPU ei ole käytettävissä.
- Ensimmäinen ajo lataa NeMon ja mallin (~1.29 GB).
- Pitkä ääni käsitellään osina, mikä voi vaikuttaa tunnistukseen rajoilla.

## Kanoninen lähde ja generointi

Kanoniset käännettävät lähteet:

```text
source/README.en.md
notebooks/Haas_Japanese_Colab_en.ipynb
```

`locales/en.json` on synkronoitu kanoninen vedos. Japani ylläpidetään tiedostossa `locales/ja.json`.

```bash
python scripts/sync_from_english.py
python scripts/build_languages.py
python scripts/build_notebooks.py
python scripts/build_readmes.py
python scripts/check_repository.py
```

Käännösten ylläpito on erotettu tavanomaisesta CI:stä.

## Lisenssi

Tämä arkisto on lisensoitu MIT-lisenssillä. Third Intelligence -mallia ei jaeta täällä edelleen, ja sitä koskee **Apache-2.0**. Kolmannen osapuolen riippuvuudet säilyttävät omat lisenssinsä.
