# MP4 to MP3 Converter

MP4 영상 파일을 MP3 오디오 파일로 변환하는 Python 스크립트입니다.

## 폴더 구조

```
mp42mp3/
├── mp4_to_mp3.py
├── requirements.txt
├── video/          # 변환할 MP4 파일을 여기에 넣기
└── audio/          # 변환된 MP3 파일이 여기에 저장됨
```

## 설치 방법

### 1. ffmpeg 설치

**Windows (PowerShell)**
```powershell
winget install ffmpeg
```

**Mac**
```bash
brew install ffmpeg
```

**Ubuntu/Debian**
```bash
sudo apt install ffmpeg
```

### 2. 가상환경 생성 및 활성화

```bash
python -m venv venv
```

```bash
# Windows
venv\Scripts\activate

# Mac/Linux
source venv/bin/activate
```

### 3. 라이브러리 설치

```bash
pip install -r requirements.txt
```

## 사용 방법

`video/` 폴더에 변환할 MP4 파일을 넣고 아래 명령어를 실행하세요.

```bash
python mp4_to_mp3.py 파일명.mp4
```

변환된 MP3 파일은 `audio/` 폴더에 저장됩니다.