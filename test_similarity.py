from scanner import scan_folder
from similarity_detector import find_similar_images


folder = input("Enter screenshot folder path: ")

images = scan_folder(folder)

print(f"\nTotal images scanned: {len(images)}")

similar_images = find_similar_images(
    images,
    threshold=5
)

if not similar_images:

    print("\nNo similar images found.")

else:

    print(
        f"\nSimilar image pairs found: "
        f"{len(similar_images)}"
    )

    for number, pair in enumerate(
        similar_images, start=1
    ):

        print(f"\nPair {number}")

        print("Image 1:", pair["image1"])
        print("Image 2:", pair["image2"])

        print(
            "Similarity distance:",
            pair["distance"]
        )