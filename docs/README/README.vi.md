# Haas Japanese Colab

Sổ tay Google Colab để chuyển đổi âm thanh và video tiếng Nhật sang văn bản bằng **Haas-ja-v1.5** của Third Intelligence.

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/piccoripico/haas-ja-colab/blob/main/notebooks/Haas_Japanese_Colab_vi.ipynb)

## Tính năng

- **Miễn phí:** Chạy trên GPU miễn phí của Google Colab.
- **ASR tiếng Nhật:** Sử dụng [`third-intelligence/Haas-ja-v1.5`](https://huggingface.co/third-intelligence/Haas-ja-v1.5) (~0.63B tham số) với khả năng chống nhiễu và dấu câu được cải thiện.
- **Phong cách đầu ra:** Chuyển đổi giữa `intended` (mặc định) và `verbatim`.
- **Chế độ tập trung:** Cung cấp đoạn mẫu 0.5–60 giây của một người nói để tập trung chép lời họ khi giọng nói chồng chéo.
- **Từ vựng tùy chỉnh:** Tăng cường tên riêng và thuật ngữ kỹ thuật kèm cách đọc tùy chọn.
- **Công cụ nhanh tùy chọn:** `USE_FAST_ENGINE` mặc định là `False`; bật cho các tệp dài hoặc xử lý hàng loạt (~2 phút biên dịch đầu tiên trên Colab T4).
- **Dấu thời gian và phụ đề:** `subtitle` tạo SRT với ranh giới đoạn xấp xỉ; `none` tắt thông tin thời gian.
- **Xử lý tệp dài:** Hỗ trợ cả tệp âm thanh và video thời lượng dài.
- **Hỗ trợ Google Drive:** Tải lên trực tiếp hoặc đọc từ Google Drive; tệp ZIP kết quả có thể lưu vào Drive.
- **Nhiều đầu ra:** TXT, Markdown, JSON, CSV, XLSX, SRT, manifest và ZIP.

## Cách sử dụng

1. Chọn `INPUT_MODE` trong **1. Settings** và điều chỉnh các thiết lập khác nếu cần.
2. Chọn **Runtime → Run all**.
3. Với `INPUT_MODE = "upload"`, chọn tệp trong **2. File selection / Google Drive mount**.
4. Tệp ZIP kết quả sẽ tự động tải xuống sau khi hoàn tất.

## Phong cách đầu ra, chế độ tập trung và từ vựng tùy chỉnh

- `OUTPUT_STYLE`: `intended` (mặc định) cho văn bản sạch không từ đệm; `verbatim` chép nguyên văn từng từ.
- `USE_FAST_ENGINE`: bật `haas_asr.fast.accelerate(model)` khi đặt `True` (`False` mặc định).
- `ENABLE_FOCUS_MODE` / `FOCUS_SPEAKER_PATH`: để trống để tải lên đoạn 0.5–60 giây ở mục 2 hoặc cung cấp đường dẫn trong MyDrive (hoặc đường dẫn tuyệt đối).
- `CUSTOM_VOCABULARY`: nhập `Term=reading1,reading2; Term2=reading` (cách đọc thường bằng kana; `=reading` là tùy chọn).

## Chế độ dấu thời gian

- `none`: không có thông tin thời gian.
- `subtitle`: SRT với thời gian bắt đầu/kết thúc xấp xỉ của từng đoạn âm thanh (không căn chỉnh từng từ).

## Bộ giải mã (Decoder)

Haas-ja-v1.5 chỉ sử dụng TDT; không có CTC.

## Tệp dài

`CHUNK_SECONDS` điều chỉnh độ dài phân đoạn nội bộ cho tệp dài. Giá trị mặc định được khuyến nghị trong hầu hết trường hợp.

## Giao diện đa ngôn ngữ

Bản thân mô hình ASR **chỉ dành cho tiếng Nhật**. Bản địa hóa README và giao diện Colab bao phủ toàn bộ **183 ngôn ngữ hoạt động của ISO 639 Set 1** (không bao gồm `sh` đã lỗi thời).

Tiếng Anh (`en`) là nguồn dịch chuẩn. Tiếng Nhật (`ja`) là bản dịch đã được rà soát và sao chép thành `README.md` chính. 181 ngôn ngữ còn lại được dịch từ tiếng Anh.

## Lưu ý

- Sổ tay sẽ dừng nếu không có GPU.
- Lần chạy đầu tiên tải xuống NeMo và mô hình (~1.29 GB).
- Âm thanh dài được xử lý theo các đoạn nội bộ, điều này có thể ảnh hưởng đến độ chính xác tại ranh giới.

## Nguồn chuẩn và quy trình tạo

Các nguồn chuẩn có thể dịch:

```text
source/README.en.md
notebooks/Haas_Japanese_Colab_en.ipynb
```

`locales/en.json` là bản sao chuẩn đồng bộ. Tiếng Nhật được duy trì trong `locales/ja.json`.

```bash
python scripts/sync_from_english.py
python scripts/build_languages.py
python scripts/build_notebooks.py
python scripts/build_readmes.py
python scripts/check_repository.py
```

Việc bảo trì bản dịch tách biệt khỏi CI thông thường.

## Giấy phép

Kho lưu trữ này được cấp phép theo Giấy phép MIT. Mô hình của Third Intelligence không được phân phối lại tại đây và tuân theo **Apache-2.0**. Các thành phần phụ thuộc bên thứ ba giữ nguyên giấy phép riêng của chúng.
