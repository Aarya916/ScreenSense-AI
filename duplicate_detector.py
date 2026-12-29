import hashlib
from collections import defaultdict
from pathlib import Path


def calculate_hash(file_path):
    """
    Calculate the SHA-256 hash of a file.
    Reads the file in chunks to avoid using too much RAM.
    """

    sha256 = hashlib.sha256()

    try:
        with open(file_path, "rb") as file:
            while True:
                chunk = file.read(1024 * 1024)

                if not chunk:
                    break

                sha256.update(chunk)

        return sha256.hexdigest()

    except (OSError, PermissionError):
        return None


def find_duplicates(image_paths):
    """
    Group files with identical SHA-256 hashes.

    Returns:
        Dictionary containing hashes and duplicate file paths.
    """

    hash_groups = defaultdict(list)

    for image_path in image_paths:
        file_hash = calculate_hash(image_path)

        if file_hash:
            hash_groups[file_hash].append(Path(image_path))

    duplicates = {
        file_hash: paths
        for file_hash, paths in hash_groups.items()
        if len(paths) > 1
    }

    return duplicates