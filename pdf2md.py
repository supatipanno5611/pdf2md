from pdf2image import convert_from_path
import pytesseract
import re
from tqdm import tqdm
from pathlib import Path
import fitz


def unwrap(text):
    paragraphs = re.split(r'\n{2,}', text)
    unwrapped = []
    for para in paragraphs:
        line = para.replace('\n', ' ').strip()
        if line:
            unwrapped.append(line)
    return '\n\n'.join(unwrapped)


def parse_pages(input_str, total_pages):
    if input_str.strip().lower() == 'all':
        return list(range(1, total_pages + 1))
    pages = set()
    parts = input_str.replace(' ', '').split(',')
    for part in parts:
        if '-' in part:
            start, end = part.split('-')
            pages.update(range(int(start), int(end) + 1))
        else:
            pages.add(int(part))
    return sorted(pages)


# PDF 폴더 지정
folder = Path("C:/PDF")
pdfs = list(folder.glob("*.pdf"))

if not pdfs:
    print("PDF 파일이 없습니다.")
    exit()

print("PDF 목록:")
for i, p in enumerate(pdfs):
    print(f"  {i+1}. {p.name}")

choice = int(input("\n번호 선택: ")) - 1
selected = pdfs[choice]
print(f"선택됨: {selected.name}")

# 전체 페이지 수 확인
total_pages = len(fitz.open(selected))
print(f"전체 페이지 수: {total_pages}")

# 페이지 선택
print("\n페이지 입력 예시:")
print("  전체 페이지 : all")
print("  단일 페이지 : 13")
print("  여러 페이지 : 13,27,36")
print("  범위        : 13-27")
print("  혼합        : 1,5,10-15")
page_input = input("\n페이지 입력: ")
page_list = parse_pages(page_input, total_pages)
print(f"처리할 페이지: {page_list}")

# 페이지별 OCR
output_path = folder / (selected.stem + ".md")
with open(output_path, "w", encoding="utf-8") as f:
    for page_num in tqdm(page_list, desc="OCR 진행중"):
        images = convert_from_path(selected, dpi=300, first_page=page_num, last_page=page_num)
        text = pytesseract.image_to_string(images[0], lang="sin")
        f.write(f"## Page {page_num}\n\n")
        f.write(unwrap(text))
        f.write("\n\n---\n\n")

print(f"완료: {output_path}")