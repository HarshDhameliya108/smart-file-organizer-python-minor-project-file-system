from pathlib import Path
import shutil

BASE_DIR = Path(__file__).resolve().parent

INPUT_FOLDER = BASE_DIR / "files_to_organize"

FILE_CATEGORIES = {
    ".pdf": "Documents",
    ".docx": "Documents",
    ".txt": "Documents",

    ".png": "Images",
    ".jpg": "Images",
    ".jpeg": "Images",

    ".mp4": "Videos",
    ".mkv": "Videos",

    ".csv": "Spreadsheets",
    ".xlsx": "Spreadsheets",

    ".py": "Code",
    ".js": "Code",

    ".mp3": "Audio",
    ".wav": "Audio"
}

def get_category(file_path: Path) -> str:

    extension = file_path.suffix.lower()

    return FILE_CATEGORIES.get(extension, "Others")

def create_category_folder(category: str) -> Path:

    destination_folder = INPUT_FOLDER / category

    destination_folder.mkdir(
        parents=True,
        exist_ok=True
    )

    return destination_folder

def get_unique_destination(destination: Path) -> Path:

    if not destination.exists():
        return destination

    counter = 1

    while True:

        new_name = (
            f"{destination.stem}_{counter}"
            f"{destination.suffix}"
        )

        new_destination = destination.with_name(new_name)

        if not new_destination.exists():
            return new_destination

        counter += 1

def organize_files():

    if not INPUT_FOLDER.exists():
        print("Input folder does not exist!")
        return

    files = [
        file for file in INPUT_FOLDER.iterdir()
        if file.is_file()
    ]

    for file_path in files:

        category = get_category(file_path)

        destination_folder = create_category_folder(category)

        destination = destination_folder / file_path.name

        destination = get_unique_destination(destination)

        try:

            shutil.move(
                str(file_path),
                str(destination)
            )

            print(f"Moved: {file_path.name} -> {category}")

        except OSError as error:

            print(f"Failed to move {file_path.name}: {error}")

    print("File organization completed!")


if __name__ == "__main__":
    organize_files() 