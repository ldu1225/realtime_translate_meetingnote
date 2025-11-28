# Real-time Translation & Meeting Summarization Demo

Google Cloud Platform (GCP) 기반의 실시간 통번역 및 회의 요약 데모 프로젝트입니다.

## 주요 기능

1.  **실시간 통번역 (Streaming Translation)**
    *   마이크 입력을 통해 한국어 음성을 실시간으로 인식 (Speech-to-Text)
    *   인식된 텍스트를 즉시 영어로 번역하여 화면에 표시
    *   트랜스크립트를 `meeting_note_YYYYMMDD_HHMMSS.txt` 파일로 자동 저장
2.  **회의 요약 (Meeting Summarization)**
    *   저장된 트랜스크립트 파일을 선택하여 요약
    *   Gemini 2.5 Flash 모델을 사용하여 요약, 주요 결정 사항, 조치 사항 추출

## 기술 스택

*   **Language**: Python 3.12
*   **GCP Services**:
    *   **Cloud Speech-to-Text API**: Chirp 3 모델 (Speech-to-Text V2)
    *   **Cloud Translation API**: Text Translation V2
    *   **Vertex AI API**: Gemini 2.5 Flash
*   **Libraries**:
    *   `google-cloud-speech`
    *   `google-cloud-translate`
    *   `google-cloud-aiplatform`
    *   `pyaudio` (Microphone input)

## 프로젝트 구조

```text
.
├── streaming_translate.py  # 실시간 통번역 및 파일 저장
├── summarize_meeting.py    # 회의 요약 (Gemini 2.5 Flash)
├── translate_text.py       # 텍스트 번역 모듈
├── speech_to_text.py       # 음성 인식 모듈 (Chirp 3)
├── demo.py                 # 전체 기능 데모
├── requirements.txt        # 의존성 패키지
├── .env.example            # 환경 변수 예시
└── README.md               # 프로젝트 설명서
```

## 설치 및 설정

### 1. 필수 조건
*   Python 3.8 이상
*   Google Cloud Platform 프로젝트 및 결제 계정
*   GCP API 활성화:
    *   Cloud Translation API
    *   Cloud Speech-to-Text API
    *   Vertex AI API
*   PortAudio (Mac: `brew install portaudio`)

### 2. 설치
```bash
# 가상 환경 생성 및 활성화
python3 -m venv .venv
source .venv/bin/activate

# 패키지 설치
pip install -r requirements.txt
```

### 3. 인증 설정
```bash
# Google Cloud SDK 설치 후 실행
gcloud auth application-default login
```

## 사용 방법

### 실시간 통번역 실행
```bash
python streaming_translate.py
```
*   실행 후 마이크에 대고 말씀하세요.
*   종료하려면 `Ctrl+C`를 누르세요.
*   트랜스크립트는 자동으로 파일로 저장됩니다.

### 회의 요약 실행
```bash
python summarize_meeting.py
```
*   목록에서 요약할 트랜스크립트 파일 번호를 입력하세요.
*   Gemini 2.5 Flash 모델이 요약 결과를 제공합니다.
