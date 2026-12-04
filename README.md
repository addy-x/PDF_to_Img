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
- **설정 저장:** 마지막 사용 경로 및 옵션을 `config/settings.json`에 자동 저장 및 로드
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

## 📖 사용법

### 실행 명령

```powershell
python main.py
```

현재 버전은 별도의 CLI 인자/플래그를 받지 않는 GUI 전용 애플리케이션입니다. 모든 옵션은 실행 후 열리는 창에서 설정합니다.

1. **Target PDF/Dir**에서 `파일` 버튼으로 PDF 하나를 고르거나, `폴더` 버튼으로 PDF가 들어 있는 폴더를 고릅니다.
2. **Output Dir**에서 `찾아보기` 버튼으로 이미지를 저장할 폴더를 고릅니다.
3. **Format**과 **DPI**를 원하는 값으로 정합니다.
4. `변환 시작` 버튼을 누르면 진행률 막대와 로그 창에 진행 상황이 표시됩니다.

### 옵션

| 옵션 | 입력 방법 | 지원 값 / 동작 | 기본값 |
| --- | --- | --- | --- |
| Target PDF/Dir | `파일` 버튼 / `폴더` 버튼 / 직접 입력 | `파일`: 단일 `.pdf` 선택<br>`폴더`: 해당 폴더 바로 아래의 `.pdf`를 일괄 변환 (하위 폴더는 탐색하지 않음) | 없음 (마지막 사용값 자동 복원) |
| Output Dir | `찾아보기` 버튼 / 직접 입력 | 변환된 이미지 저장 폴더. 폴더가 없으면 자동 생성 | 없음 (마지막 사용값 자동 복원) |
| Format | 드롭다운 선택 | `JPG`, `PNG`, `GIF`, `BMP` | `JPG` |
| DPI | 정수 입력 | 출력 해상도. 숫자가 아니면 오류 메시지 표시 | `300` |

- **설정 자동 저장:** 선택한 설정(`target_path`, `output_path`, `format`, `dpi`)은 `config/settings.json`에 자동 저장되며, 다시 실행하면 자동으로 복원됩니다. (경로는 프로그램을 실행한 위치 기준)
- **출력 파일명:** 변환된 이미지는 Output Dir에 `{원본파일명}_{페이지번호}.{확장자}` 형식으로 저장됩니다. 페이지 번호는 2자리로 0을 채웁니다. (예: `sample_01.jpg`)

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
