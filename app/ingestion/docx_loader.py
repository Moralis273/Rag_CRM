from pathlib import Path
from docx import Document


def get_heading_level(paragraph) -> int | None:
    if paragraph.style is None:
        return None

    style_name = paragraph.style.name.lower()

    if "heading 1" in style_name or "заголовок 1" in style_name:
        return 1

    if "heading 2" in style_name or "заголовок 2" in style_name:
        return 2

    if "heading 3" in style_name or "заголовок 3" in style_name:
        return 3

    return None


def load_docx_paragraphs(file_path: str | Path) -> list[dict]:
    file_path = Path(file_path)
    document = Document(file_path)

    blocks = []

    current_h1 = None
    current_h2 = None
    current_h3 = None

    for idx, paragraph in enumerate(document.paragraphs):
        text = paragraph.text.strip()

        if not text:
            continue

        heading_level = get_heading_level(paragraph)

        if heading_level == 1:
            current_h1 = text
            current_h2 = None
            current_h3 = None

        elif heading_level == 2:
            current_h2 = text
            current_h3 = None

        elif heading_level == 3:
            current_h3 = text

        section_title = current_h3 or current_h2 or current_h1

        blocks.append(
            {
                "text": text,
                "source_file": file_path.name,
                "paragraph_index": idx,
                "section_title": section_title,
                "section_h1": current_h1,
                "section_h2": current_h2,
                "section_h3": current_h3,
                "heading_level": heading_level,
            }
        )

    return blocks