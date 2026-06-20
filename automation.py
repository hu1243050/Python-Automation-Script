import os
import shutil
import logging

# Configure logging
logging.basicConfig(
    filename="automation_log.txt",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)


# Organize files by extension
def organize_files(folder_path):
    try:
        if not os.path.exists(folder_path):
            print("Folder does not exist.")
            return

        files = os.listdir(folder_path)

        for file in files:
            file_path = os.path.join(folder_path, file)

            if os.path.isfile(file_path):

                ext = file.split(".")[-1]

                target_folder = os.path.join(folder_path, ext)

                if not os.path.exists(target_folder):
                    os.makedirs(target_folder)

                new_path = os.path.join(target_folder, file)

                shutil.move(file_path, new_path)

                logging.info(f"Moved {file} → {target_folder}")

        print("Files organized successfully!")

    except Exception as e:
        logging.error(str(e))
        print("Error:", e)


# Rename files with prefix "saad"
def rename_files(folder_path):
    try:
        files = os.listdir(folder_path)

        count = 1

        for file in files:

            old_path = os.path.join(folder_path, file)

            if os.path.isfile(old_path):

                extension = os.path.splitext(file)[1]

                new_name = f"saad_{count}{extension}"

                new_path = os.path.join(folder_path, new_name)

                os.rename(old_path, new_path)

                logging.info(f"Renamed {file} → {new_name}")

                count += 1

        print("Files renamed successfully!")

    except Exception as e:
        logging.error(str(e))
        print("Error:", e)


# Main Menu
while True:

    print("\n--- FILE AUTOMATION TOOL ---")
    print("1. Organize files by extension")
    print("2. Rename files (saad)")
    print("3. Exit")

    choice = input("Enter choice: ")

    if choice == "1":

        folder = input("Enter folder path: ")
        organize_files(folder)

    elif choice == "2":

        folder = input("Enter folder path: ")
        rename_files(folder)

    elif choice == "3":

        print("Program exited.")
        break

    else:

        print("Invalid choice")