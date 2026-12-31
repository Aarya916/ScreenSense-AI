import imagehash

from PIL import Image


def calculate_phash(image_path):
    """
    Generate a perceptual hash for an image.
    """

    try:
        with Image.open(image_path) as image:
            return imagehash.phash(image.convert("RGB"))

    except Exception:
        return None


def find_similar_images(image_paths, threshold=5):
    """
    Find visually similar images using perceptual hashing.

    Lower threshold = stricter similarity.
    Higher threshold = more relaxed similarity.

    Returns a list of similar image pairs.
    """

    image_hashes = {}

    for image_path in image_paths:
        image_hash = calculate_phash(image_path)

        if image_hash is not None:
            image_hashes[image_path] = image_hash

    paths = list(image_hashes.keys())

    similar_pairs = []

    for i in range(len(paths)):

        for j in range(i + 1, len(paths)):

            path1 = paths[i]
            path2 = paths[j]

            distance = (
                image_hashes[path1] - image_hashes[path2]
            )

            if distance <= threshold:

                similar_pairs.append({
                    "image1": path1,
                    "image2": path2,
                    "distance": distance
                })

    return similar_pairs