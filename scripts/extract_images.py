from pathlib import Path
import json

from app.ingestion.image_extractor import extract_images


DOCS_DIR = Path("docs")
OUTPUT_DIR = Path("storage/images")
METADATA_PATH = Path("storage/images_metadata.json")


all_images = []

for docx_path in DOCS_DIR.glob("*.docx"):
    print(f"Processing: {docx_path.name}")

    images = extract_images(
        docx_path=docx_path,
        output_dir=OUTPUT_DIR,
    )

    print(f"Extracted images: {len(images)}")

    all_images.extend(images)


with open(METADATA_PATH, "w", encoding="utf-8") as f:
    json.dump(
        all_images,
        f,
        ensure_ascii=False,
        indent=2,
    )
try:
    with Image.open(image_path) as img:
        width, height = img.size
except Exception:
    width, height = None, None

area = width * height if width and height else None

is_large_image = (
    width is not None
    and height is not None
    and width >= 400
    and height >= 200
)

print(f"\nTotal images: {len(all_images)}")
print(f"Saved metadata to: {METADATA_PATH}")