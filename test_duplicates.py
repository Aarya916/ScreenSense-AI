from duplicate_detector import find_duplicates

from scanner import scan_folder


folder = input("Enter screenshot folder path: ")

images = scan_folder(folder)

print(f"\nTotal images scanned: {len(images)}")

duplicates = find_duplicates(images)

if not duplicates:
    print("\nNo exact duplicates found.")

else:
    print(f"\nDuplicate groups found: {len(duplicates)}")

    for number, (file_hash, paths) in enumerate(
        duplicates.items(), start=1
    ):
        print(f"\nDuplicate Group {number}")

        for path in paths:
            print(f"  - {path}")