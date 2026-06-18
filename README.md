# PDF to Markdown OCR 사용법

`pdf2md.py`는 `C:\PDF` 폴더에 있는 PDF 파일을 선택해 페이지별로 OCR하고, 결과를 Markdown 파일로 저장하는 대화형 스크립트입니다.

현재 OCR 언어는 Sinhala(`sin`)로 고정되어 있습니다.

## 준비 사항

Python 패키지를 설치합니다.

```powershell
pip install pdf2image pytesseract tqdm pymupdf
```

다음 외부 프로그램도 설치되어 있어야 합니다.

- **Tesseract OCR**: `pytesseract`가 OCR을 실행하는 데 필요합니다.
- **Sinhala 언어 데이터**: Tesseract의 `sin.traineddata`가 필요합니다.
- **Poppler**: `pdf2image`가 PDF 페이지를 이미지로 변환하는 데 필요합니다.

Tesseract와 Poppler 실행 파일을 PowerShell에서 찾을 수 있도록 `PATH`에 등록합니다.

## PDF 준비

처리할 PDF 파일을 `C:\PDF` 폴더에 넣습니다.

```text
C:\PDF\
  example.pdf
```

스크립트는 이 폴더 바로 아래의 `.pdf` 파일만 목록에 표시합니다.

## 실행

`C:\coding\scripts`에서 다음 명령을 실행합니다.

```powershell
python .\pdf2md\pdf2md.py
```

PDF 목록이 표시되면 처리할 파일의 번호를 입력합니다.

```text
PDF 목록:
  1. example.pdf

번호 선택: 1
```

이후 OCR할 페이지를 입력합니다.

| 입력 | 의미 |
| --- | --- |
| `all` | 전체 페이지 |
| `13` | 13페이지만 처리 |
| `13,27,36` | 여러 개의 개별 페이지 처리 |
| `13-27` | 13페이지부터 27페이지까지 처리 |
| `1,5,10-15` | 개별 페이지와 범위를 함께 처리 |

예:

```text
페이지 입력: 1,5,10-15
```

## 출력 파일

결과는 선택한 PDF와 같은 `C:\PDF` 폴더에 같은 파일명으로 저장됩니다.

```text
C:\PDF\example.pdf
C:\PDF\example.md
```

각 페이지의 OCR 결과는 다음 형식으로 기록됩니다.

```markdown
## Page 1

OCR로 추출된 텍스트

---
```

줄 단위 OCR 결과는 문단 안에서 하나의 줄로 합쳐집니다. 빈 줄로 구분된 문단은 유지됩니다.

## 주의 사항

- 동일한 이름의 `.md` 파일이 이미 있으면 실행 시 덮어씁니다.
- OCR은 선택한 각 페이지를 300 DPI 이미지로 변환해 수행하므로, 페이지 수가 많으면 시간이 오래 걸릴 수 있습니다.
- 현재 스크립트는 Sinhala OCR만 수행합니다. 다른 언어가 필요하면 `pdf2md.py`의 `lang="sin"` 값을 해당 Tesseract 언어 코드로 변경해야 합니다.
- 페이지 번호나 PDF 선택 번호가 잘못된 경우를 별도로 처리하지 않으므로, 표시된 범위 안에서 입력해야 합니다.
