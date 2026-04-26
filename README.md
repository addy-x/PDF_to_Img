# PDF-Picasso (PDF to Image Converter) 🎨

**PDF-Picasso**는 사용자가 지정한 폴더 내의 PDF 파일(또는 단일 PDF)을 읽어들여, 원하는 이미지 포맷으로 일괄 변환해 주는 경량 데스크톱 GUI 애플리케이션입니다.

![Python](https://img.shields.io/badge/Python-3.10+-3776AB?style=flat&logo=python&logoColor=white)
![CustomTkinter](https://img.shields.io/badge/GUI-CustomTkinter-blue?style=flat)
![PyMuPDF](https://img.shields.io/badge/Engine-PyMuPDF-FF6600?style=flat)

## ✨ 핵심 기능
- **일괄 변환:** 단일 파일 선택 또는 폴더 내 모든 PDF 일괄 처리 지원
- **다양한 포맷:** JPG, PNG, GIF, BMP 포맷 지원
- **DPI 설정:** 사용자 정의 해상도 설정 (기본 300 DPI)
- **비동기 처리:** 변환 중에도 UI가 멈추지 않는 멀티스레딩 구현
- **설정 저장:** 마지막 사용 경로 및 옵션을 `config.json`에 자동 저장 및 로드
- **모던 UI:** `customtkinter`를 활용한 세련된 다크/라이트 모드 지원

## 🚀 시작하기

### 설치 방법

애플리케이션 정책으로 인해 `pip` 직접 실행이 차단된 경우 `python -m pip`를 사용하세요.

```powershell
# 저장소 복제
git clone https://github.com/사용자계정/03_PDF_to_IMG.git
cd 03_PDF_to_IMG

# 의존성 설치
python -m pip install -r requirements.txt
```

### 실행 방법

```powershell
python main.py
```

## 📂 파일 구성
- `main.py`: 프로그램 진입점
- `gui.py`: UI 레이아웃 및 제어 로직
- `converter.py`: PyMuPDF 기반 변환 엔진
- `requirements.txt`: 필요 라이브러리 목록

## 🛠 기술 스택
- **Language:** Python 3.10+
- **GUI Framework:** `customtkinter`
- **PDF Engine:** `PyMuPDF` (`fitz`)

## 📄 라이선스
이 프로젝트는 MIT 라이선스에 따라 자유롭게 사용할 수 있습니다.
