from pathlib import Path
import json

from app.ingestion.docx_loader import load_docx_paragraphs
from app.ingestion.chunker import chunk_paragraphs

DOCS_DIR = Path("docs")

all_chunks = []

def detect_doc_type(file_name: str) -> str:
    name = file_name.lower()
    if "use_cases" in name:
        return "use_case"
    if "user_guide" in name:
        return "user_guide"
    return "unknown"


for file_path in DOCS_DIR.glob("*.docx"):
    print(f"Processing: {file_path.name}")
    paragraphs = load_docx_paragraphs(file_path)
    chunks = chunk_paragraphs(
        paragraphs,
        chunk_size_words=250,
        overlap_words=30,)
    doc_type = detect_doc_type(file_path.name)
    for chunk in chunks:
        chunk["doc_type"] = doc_type
    all_chunks.extend(chunks)
    
print(f"\nTotal chunks: {len(all_chunks)}")
output_path = Path("storage/chunks.json")

with open(output_path, "w", encoding="utf-8") as f:
    json.dump(
        all_chunks,
        f,
        ensure_ascii=False,
        indent=2,
    )


print(f"Saved to: {output_path}")