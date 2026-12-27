from pathlib import Path
from PIL import Image


IMAGE_EXTENSIONS = {
    ".png",
    ".jpg",
    ".jpeg",
    ".webp",
    ".bmp",
    ".gif",
    ".tiff"
}


def scan_folder(folder_path):

    folder = Path(folder_path)

    images = []

    for file_path in folder.rglob("*"):

        if not file_path.is_file():
            continue

        if file_path.suffix.lower() not in IMAGE_EXTENSIONS:
            continue

        try:
            with Image.open(file_path) as image:
                image.verify()

            images.append(file_path)

        except Exception:
            continue

    return images