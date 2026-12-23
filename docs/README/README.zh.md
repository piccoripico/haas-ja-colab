# Haas Japanese Colab

使用 Third Intelligence 的 **Haas-ja-v1.5** 转录日语音频与视频的 Google Colab 笔记本。

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/piccoripico/haas-ja-colab/blob/main/notebooks/Haas_Japanese_Colab_zh.ipynb)

## 主要功能

- **免费使用：** 可在 Google Colab 免费 GPU 运行时上运行。
- **日语 ASR：** 采用抗噪和标点性能提升的 [`third-intelligence/Haas-ja-v1.5`](https://huggingface.co/third-intelligence/Haas-ja-v1.5)（约 0.63B 参数）。
- **输出风格：** 支持在 `intended`（默认）与 `verbatim` 之间切换。
- **聚焦模式：** 上传 0.5–60 秒的单一说话人参考音频，在语音重叠时聚焦转录该说话人。
- **自定义词表：** 搭配可选读音强化专有名词和专业术语识别。
- **可选高速引擎：** `USE_FAST_ENGINE` 默认为 `False`，长文件或批量处理时可启用（Colab T4 首次编译约 2 分钟）。
- **时间戳与字幕：** `subtitle` 基于分段大致边界生成 SRT；`none` 关闭时间戳。
- **长文件处理：** 支持较长的音频和视频文件。
- **Google Drive 支持：** 支持直接上传或从 Google Drive 读取，输出的 ZIP 也可保存到 Drive。
- **多种输出格式：** TXT、Markdown、JSON、CSV、XLSX、SRT、manifest 与 ZIP。

## 使用方法

1. 在 **1. Settings** 中选择 `INPUT_MODE`，并按需调整其他设置。
2. 选择 **Runtime → Run all**。
3. 使用 `INPUT_MODE = "upload"` 时，在 **2. File selection / Google Drive mount** 中选择文件。
4. 处理完成后，输出 ZIP 将自动下载。

## 输出风格、聚焦模式与自定义词表

- `OUTPUT_STYLE`：`intended`（默认）生成去除语气词的整洁文本；`verbatim` 逐字原样转录。
- `USE_FAST_ENGINE`：设为 `True` 时启用 `haas_asr.fast.accelerate(model)`（默认 `False`）。
- `ENABLE_FOCUS_MODE` / `FOCUS_SPEAKER_PATH`：启用后留空可在第 2 节上传 0.5–60 秒片段，或提供 MyDrive 下路径（或绝对路径）。
- `CUSTOM_VOCABULARY`：输入 `Term=reading1,reading2; Term2=reading`（读音通常用假名，`=reading` 可选）。

## 时间戳模式

- `none`：不含时间信息。
- `subtitle`：使用音频分段大致起止时间生成 SRT（非词级对齐）。

## 解码器

Haas-ja-v1.5 仅使用 TDT，不支持 CTC。

## 长文件

`CHUNK_SECONDS` 控制长文件的内部分段时长。多数情况下推荐使用默认值。

## 多语言界面

ASR 模型本身**仅支持日语**。README 与 Colab 界面本地化覆盖全部 **183 种 ISO 639 Set 1 现行语言**（不含已废弃的 `sh`）。

英语（`en`）为规范翻译源。日语（`ja`）为经审校的译文并复制为根目录 `README.md`。其余 181 种语言均译自英语。

## 注意事项

- 如无可用 GPU，笔记本将停止运行。
- 首次运行会下载 NeMo 和约 1.29 GB 的模型。
- 长音频按内部分段处理，分段边界处的识别可能受到影响。

## 规范源与构建

可翻译的规范源：

```text
source/README.en.md
notebooks/Haas_Japanese_Colab_en.ipynb
```

`locales/en.json` 为同步后的规范快照，日语维护于 `locales/ja.json`。

```bash
python scripts/sync_from_english.py
python scripts/build_languages.py
python scripts/build_notebooks.py
python scripts/build_readmes.py
python scripts/check_repository.py
```

翻译维护与常规 CI 分离。

## 许可证

本仓库采用 MIT 许可证。Third Intelligence 模型不在此重新分发，适用 **Apache-2.0** 许可证。第三方依赖保留其各自的许可证。
