from pathlib import Path

from docx import Document
from PIL import Image


def get_image_extension(content_type: str) -> str:
    mapping = {
        "image/png": ".png",
        "image/jpeg": ".jpg",
        "image/jpg": ".jpg",
        "image/gif": ".gif",
        "image/bmp": ".bmp",
        "image/tiff": ".tiff",
        "image/x-emf": ".emf",
        "image/x-wmf": ".wmf",
    }
    return mapping.get(content_type, ".bin")


def extract_images(
    docx_path: str | Path,
    output_dir: str | Path,
) -> list[dict]:
    docx_path = Path(docx_path)
    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)

    document = Document(docx_path)

    images = []
    image_index = 0

    for paragraph_index, paragraph in enumerate(document.paragraphs):
        for run in paragraph.runs:
            drawings = run.element.xpath(".//a:blip")

            for drawing in drawings:
                rel_id = drawing.get(
                    "{http://schemas.openxmlformats.org/officeDocument/2006/relationships}embed"
                )

                if not rel_id:
                    continue

                image_part = document.part.related_parts[rel_id]
                content_type = image_part.content_type
                extension = get_image_extension(content_type)

                image_index += 1

                image_id = f"{docx_path.stem}_img_{image_index:04d}"
                image_file_name = f"{image_id}{extension}"
                image_path = output_dir / image_file_name

                with open(image_path, "wb") as f:
                    f.write(image_part.blob)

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

                images.append(
                    {
                        "image_id": image_id,
                        "source_file": docx_path.name,
                        "image_path": str(image_path),
                        "content_type": content_type,
                        "paragraph_index": paragraph_index,
                        "width": width,
                        "height": height,
                        "area": area,
                        "is_large_image": is_large_image,
                    }
                )

    return images