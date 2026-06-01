from pathlib import Path
from PIL import Image

images_dir = Path("storage/images")

for image_path in list(images_dir.glob("*"))[:50]:

    try:
        img = Image.open(image_path)

        print(
            image_path.name,
            img.width,
            img.height,
        )

    except Exception:
        pass