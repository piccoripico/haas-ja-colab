# Haas Japanese Colab

Third Intelligence의 **Haas-ja-v1.5**로 일본어 오디오 및 비디오를 전사하기 위한 Google Colab 노트북입니다.

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/piccoripico/haas-ja-colab/blob/main/notebooks/Haas_Japanese_Colab_ko.ipynb)

## 주요 기능

- **무료:** Google Colab의 무료 GPU 런타임에서 실행됩니다.
- **일본어 ASR:** 잡음 내성과 문장부호 성능이 향상된 [`third-intelligence/Haas-ja-v1.5`](https://huggingface.co/third-intelligence/Haas-ja-v1.5)(약 0.63B 파라미터)를 사용합니다.
- **출력 스타일:** `intended`(기본값)와 `verbatim` 중 전환할 수 있습니다.
- **포커스 모드:** 한 화자의 0.5–60초 참조 클립을 제공해 음성이 겹칠 때 해당 화자에 집중할 수 있습니다.
- **사용자 지정 어휘:** 고유명사와 전문 용어를 선택적 읽기와 함께 강화합니다.
- **고속 추론 엔진(선택):** `USE_FAST_ENGINE`의 기본값은 `False`이며, 장시간·대량 처리 시 활성화할 수 있습니다(Colab T4 첫 컴파일 약 2분).
- **타임스탬프 및 자막:** `subtitle`은 대략적인 청크 경계 타임스탬프로 SRT를 생성하며, `none`은 시간 정보를 끕니다.
- **긴 파일 처리:** 장시간 오디오 및 비디오 파일도 처리할 수 있습니다.
- **Google Drive 지원:** 직접 업로드하거나 Google Drive에서 읽을 수 있으며, 출력 ZIP을 Drive에 저장할 수 있습니다.
- **다양한 출력:** TXT, Markdown, JSON, CSV, XLSX, SRT, manifest 및 ZIP.

## 사용 방법

1. **1. Settings**에서 `INPUT_MODE`를 선택하고 필요에 따라 다른 설정을 조정합니다.
2. **Runtime → Run all**을 선택합니다.
3. `INPUT_MODE = "upload"`일 때 **2. File selection / Google Drive mount**에서 파일을 선택합니다.
4. 처리가 끝나면 출력 ZIP이 자동으로 다운로드됩니다.

## 출력 스타일, 포커스 모드, 사용자 지정 어휘

- `OUTPUT_STYLE`: `intended`(기본값)는 필러 없는 깔끔한 문장을, `verbatim`은 발화 그대로의 전사를 출력합니다.
- `USE_FAST_ENGINE`: `True`일 때 `haas_asr.fast.accelerate(model)`을 활성화합니다(기본값 `False`).
- `ENABLE_FOCUS_MODE` / `FOCUS_SPEAKER_PATH`: 활성화 시 섹션 2에서 0.5–60초 클립을 업로드하려면 비워 두고, MyDrive 경로(또는 절대 경로)를 지정할 수 있습니다.
- `CUSTOM_VOCABULARY`: `Term=reading1,reading2; Term2=reading` 형식으로 입력합니다(읽기는 보통 가나이며 `=reading`은 생략 가능).

## 타임스탬프 모드

- `none`: 시간 정보 없음.
- `subtitle`: 오디오 청크의 대략적인 시작/종료 시간으로 SRT 생성(단어 단위 정렬 아님).

## 디코더

Haas-ja-v1.5는 TDT만 사용하며 CTC는 지원하지 않습니다.

## 긴 파일

`CHUNK_SECONDS`는 긴 파일의 내부 청크 길이를 제어합니다. 대부분의 경우 기본값을 권장합니다.

## 다국어 UI

ASR 모델 자체는 **일본어 전용**입니다. README 및 Colab UI 현지화는 폐지된 `sh`를 제외한 **ISO 639 Set 1 활성 183개 언어** 전체를 지원합니다.

영어(`en`)가 정규 번역 원본입니다. 일본어(`ja`)는 검토된 번역으로 루트 `README.md`로 복사됩니다. 나머지 181개 언어는 영어에서 번역됩니다.

## 참고 사항

- GPU를 사용할 수 없으면 전사 전에 중단됩니다.
- 최초 실행 시 NeMo와 약 1.29 GB 모델을 다운로드합니다.
- 긴 오디오는 내부 청크로 분할 처리되므로 경계 부근에서 인식에 영향을 줄 수 있습니다.

## 정규 원본 및 생성

번역 가능한 정식 원본:

```text
source/README.en.md
notebooks/Haas_Japanese_Colab_en.ipynb
```

`locales/en.json`은 동기화된 정규 스냅샷이며, 일본어는 `locales/ja.json`에서 관리됩니다.

```bash
python scripts/sync_from_english.py
python scripts/build_languages.py
python scripts/build_notebooks.py
python scripts/build_readmes.py
python scripts/check_repository.py
```

번역 유지 관리는 일반 CI와 분리되어 있습니다.

## 라이선스

이 리포지토리는 MIT 라이선스를 따릅니다. Third Intelligence 모델은 여기서 재배포되지 않으며 **Apache-2.0** 라이선스가 적용됩니다. 서드파티 종속성에는 각각의 라이선스가 적용됩니다.
