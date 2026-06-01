from pathlib import Path
import json


CHUNKS_PATH = Path("storage/chunks.json")
IMAGES_PATH = Path("storage/images_metadata.json")
OUTPUT_PATH = Path("storage/chunks_with_images.json")


with open(CHUNKS_PATH, encoding="utf-8") as f:
    chunks = json.load(f)

with open(IMAGES_PATH, encoding="utf-8") as f:
    images = json.load(f)


for chunk in chunks:
    chunk["images"] = []


for image in images:
    if not image.get("is_large_image"):
        continue

    image_source = image["source_file"]
    image_paragraph = image["paragraph_index"]

    for chunk in chunks:
        same_file = chunk["source_file"] == image_source

        inside_chunk = (
            chunk["paragraph_start"]
            <= image_paragraph
            <= chunk["paragraph_end"]
        )

        if same_file and inside_chunk:
            chunk["images"].append(
                {
                    "image_id": image["image_id"],
                    "image_path": image["image_path"],
                    "width": image["width"],
                    "height": image["height"],
                }
            )
            break


with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
    json.dump(
        chunks,
        f,
        ensure_ascii=False,
        indent=2,
    )


chunks_with_images = [
    chunk
    for chunk in chunks
    if chunk["images"]
]

print(f"Total chunks: {len(chunks)}")
print(f"Chunks with images: {len(chunks_with_images)}")
print(f"Saved to: {OUTPUT_PATH}")