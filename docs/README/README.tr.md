# Haas Japanese Colab

Third Intelligence'ın **Haas-ja-v1.5** modeli ile Japonca ses ve videoları metne dönüştürmek için Google Colab not defteri.

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/piccoripico/haas-ja-colab/blob/main/notebooks/Haas_Japanese_Colab_tr.ipynb)

## Özellikler

- **Ücretsiz:** Google Colab'ın ücretsiz GPU çalışma zamanında çalışır.
- **Japonca ASR:** Geliştirilmiş gürültü direnci ve noktalama işaretleriyle [`third-intelligence/Haas-ja-v1.5`](https://huggingface.co/third-intelligence/Haas-ja-v1.5) (~0.63B parametre) kullanır.
- **Çıktı stilleri:** `intended` (varsayılan) ve `verbatim` arasında geçiş yapın.
- **Odak modu:** Sesler üst üste bindiğinde tek bir konuşmacıya odaklanmak için 0.5–60 sn referans klip sağlayın.
- **Özel sözlük:** İsteğe bağlı okunuşlarla isimleri ve teknik terimleri güçlendirin.
- **İsteğe bağlı hızlı motor:** `USE_FAST_ENGINE` varsayılan olarak `False`'tur; uzun veya toplu çalıştırmalar için etkinleştirin (Colab T4'te ilk derleme ~2 dakika).
- **Zaman damgaları ve altyazılar:** `subtitle` yaklaşık parça sınırlarıyla SRT üretir; `none` zamanlamayı kapatır.
- **Uzun dosya işleme:** Uzun ses ve video dosyalarını da destekler.
- **Google Drive desteği:** Doğrudan yükleyin veya Google Drive'dan okuyun; çıktı ZIP dosyası Drive'a kaydedilebilir.
- **Çoklu çıktılar:** TXT, Markdown, JSON, CSV, XLSX, SRT, manifest ve ZIP.

## Kullanım

1. **1. Settings** bölümünde `INPUT_MODE` seçimini yapın ve gerekirse diğer ayarları düzenleyin.
2. **Runtime → Run all** seçeneğini seçin.
3. `INPUT_MODE = "upload"` ile **2. File selection / Google Drive mount** bölümünde dosyaları seçin.
4. İşlem bitince çıktı ZIP dosyası otomatik olarak indirilir.

## Çıktı stili, odak modu ve özel sözlük

- `OUTPUT_STYLE`: `intended` (varsayılan) dolgu sözcükleri olmadan temiz metin verir; `verbatim` kelimesi kelimesine yazar.
- `USE_FAST_ENGINE`: `True` olduğunda `haas_asr.fast.accelerate(model)` etkinleşir (varsayılan `False`).
- `ENABLE_FOCUS_MODE` / `FOCUS_SPEAKER_PATH`: 2. bölümde 0.5–60 sn klip yüklemek için boş bırakın veya MyDrive yolu (ya da tam yol) belirtin.
- `CUSTOM_VOCABULARY`: `Term=reading1,reading2; Term2=reading` girin (okunuşlar genellikle kana ile; `=reading` isteğe bağlıdır).

## Zaman damgası modları

- `none`: zaman bilgisi yok.
- `subtitle`: ses parçalarının yaklaşık başlangıç/bitiş zamanlarıyla SRT (kelime düzeyinde hizalama değil).

## Kod çözücü (Decoder)

Haas-ja-v1.5 yalnızca TDT kullanır; CTC mevcut değildir.

## Uzun dosyalar

`CHUNK_SECONDS` uzun dosyalar için dahili parça süresini kontrol eder. Çoğu durumda varsayılan değer önerilir.

## Yerelleştirilmiş arayüz

ASR modelinin kendisi **yalnızca Japonca içindir**. README ve Colab arayüzü yerelleştirmesi **ISO 639 Set 1'deki tüm 183 aktif dili** (eski `sh` hariç) kapsar.

İngilizce (`en`) kanonik çeviri kaynağıdır. Japonca (`ja`) gözden geçirilmiş çeviridir ve kök `README.md` olarak kopyalanır. Diğer 181 dil İngilizceden çevrilmiştir.

## Notlar

- GPU mevcut değilse not defteri durur.
- İlk çalıştırma NeMo ve modeli (~1.29 GB) indirir.
- Uzun sesler dahili parçalar hâlinde işlenir, bu da sınırlarda tanımayı etkileyebilir.

## Kanonik kaynak ve üretim

Çevrilebilir kanonik kaynaklar:

```text
source/README.en.md
notebooks/Haas_Japanese_Colab_en.ipynb
```

`locales/en.json` senkronize kanonik kopyadır. Japonca `locales/ja.json` içinde tutulur.

```bash
python scripts/sync_from_english.py
python scripts/build_languages.py
python scripts/build_notebooks.py
python scripts/build_readmes.py
python scripts/check_repository.py
```

Çeviri bakımı normal CI'dan ayrıdır.

## Lisans

Bu depo MIT Lisansı altındadır. Third Intelligence modeli burada yeniden dağıtılmaz ve **Apache-2.0** kapsamındadır. Üçüncü taraf bağımlılıklar kendi lisanslarını korur.
