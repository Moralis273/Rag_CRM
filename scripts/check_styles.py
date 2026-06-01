# scripts/check_styles.py

from docx import Document

doc = Document("docs/Rubbles_Customer_Insight_Use_Cases.docx")

for i, paragraph in enumerate(doc.paragraphs[:100]):

    text = paragraph.text.strip()

    if not text:
        continue

    print(
        i,
        "|",
        paragraph.style.name,
        "|",
        text[:100]
    )