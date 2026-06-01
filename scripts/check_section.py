from pathlib import Path
import json


CHUNKS_PATH = Path("storage/chunks_with_images.json")


with open(CHUNKS_PATH, encoding="utf-8") as f:
    chunks = json.load(f)


total = len(chunks)
with_sections = [
    chunk
    for chunk in chunks
    if chunk.get("section_title")
]

print(f"Total chunks: {total}")
print(f"Chunks with section_title: {len(with_sections)}")

print("\nExamples:")
for chunk in with_sections[:10]:
    print("=" * 80)
    print("source_file:", chunk.get("source_file"))
    print("chunk_id:", chunk.get("chunk_id"))
    print("section_title:", chunk.get("section_title"))
    print("text_start:", chunk.get("text", "")[:200])