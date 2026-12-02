
import os
import shutil


# Main folder name
MAIN_FOLDER = "Organized_Files"


# Display the application menu
def show_menu():
    print("\n===== PYTHON FILE ORGANIZER =====")
    print("1. Scan Files")
    print("2. Preview Organization")
    print("3. Organize Files")
    print("4. Exit")


# Identify the category of each file
def get_category(extension):

    if extension in [".pdf", ".docx", ".txt", ".doc"]:
        return "Documents"

    elif extension in [".jpg", ".jpeg", ".png", ".gif"]:
        return "Images"

    elif extension in [".mp3", ".wav"]:
        return "Music"

    elif extension in [".mp4", ".mkv", ".avi"]:
        return "Videos"

    elif extension == ".py":
        return "Python"

    else:
        return "Others"


# Get files and folders from the selected directory
def get_items(path):

    if not os.path.isdir(path):
        print("Invalid folder path!")
        return []

    items = []

    for name in os.listdir(path):

        source = os.path.join(path, name)

        # Skip the organizer's own output folder
        if name == MAIN_FOLDER:
            continue

        if os.path.isfile(source):

            filename, extension = os.path.splitext(name)

            category = get_category(extension.lower())

            items.append({
                "name": name,
                "type": "file",
                "category": category
            })

        elif os.path.isdir(source):

            items.append({
                "name": name,
                "type": "folder",
                "category": "Folders"
            })

    return items


# Scan files and folders
def scan_files():

    path = input("\nEnter folder path: ").strip()

    items = get_items(path)

    if not items:
        print("\nNo files or folders found, or invalid folder.")
        return

    print("\n===== FILE AND FOLDER SCANNER =====")

    for item in items:

        print("\nName:", item["name"])
        print("Type:", item["type"])
        print("Category:", item["category"])

    print("\nScanning completed!")


# Preview organization
def preview_organization():

    path = input("\nEnter folder path: ").strip()

    items = get_items(path)

    if not items:
        print("\nNo files or folders found, or invalid folder.")
        return

    print("\n===== ORGANIZATION PREVIEW =====")

    for item in items:

        print(
            item["name"],
            "->",
            MAIN_FOLDER + "/" + item["category"] + "/"
        )

    print("\nTotal items:", len(items))
    print("No files or folders have been moved.")


# Organize files and folders
def organize_files():

    path = input("\nEnter folder path: ").strip()

    items = get_items(path)

    if not items:
        print("\nNo files or folders found, or invalid folder.")
        return

    print("\n===== ORGANIZATION PREVIEW =====")

    for item in items:
        print(
            item["name"],
            "->",
            MAIN_FOLDER + "/" + item["category"] + "/"
        )

    print("\nTotal items:", len(items))

    confirm = input(
        "\nDo you want to organize these items? (yes/no): "
    ).strip().lower()

    if confirm != "yes":
        print("\nOrganization cancelled.")
        return

    moved_count = 0
    skipped_count = 0

    print("\n===== ORGANIZING =====")

    for item in items:

        source = os.path.join(path, item["name"])

        category_folder = os.path.join(
            path,
            MAIN_FOLDER,
            item["category"]
        )

        os.makedirs(category_folder, exist_ok=True)

        destination = os.path.join(
            category_folder,
            item["name"]
        )

        # Prevent overwriting existing files or folders
        if os.path.exists(destination):
            print("Skipped:", item["name"], "(already exists)")
            skipped_count += 1
            continue

        try:

            if item["type"] == "file":
                shutil.move(source, destination)

            elif item["type"] == "folder":
                shutil.move(source, destination)

            print("Moved:", item["name"], "->", item["category"])
            moved_count += 1

        except OSError as error:

            print("Could not move:", item["name"], "-", error)
            skipped_count += 1

    print("\n===== ORGANIZATION SUMMARY =====")
    print("Successfully moved:", moved_count)
    print("Skipped:", skipped_count)
    print("Organization completed!")


# Main application
def main():

    while True:

        show_menu()

        choice = input("\nEnter your choice: ")

        if choice == "1":
            scan_files()

        elif choice == "2":
            preview_organization()

        elif choice == "3":
            organize_files()

        elif choice == "4":
            print("\nThank you for using File Organizer!")
            break

        else:
            print("\nInvalid choice. Please try again.")


# Run the application
if __name__ == "__main__":
    main()
