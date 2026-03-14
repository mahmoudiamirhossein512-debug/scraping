import os
import shutil


def organize_folder(target_path):

    extensions = {
        "Images": [".jpg", ".jpeg", ".png", ".gif"],
        "PDFs": [".pdf"],
        "Excel_Files": [".xlsx", ".xls", ".csv"],
        "Scripts": [".py", ".js"],
        "Documents": [".docx", ".txt"],
    }

    for filename in os.listdir(target_path):
        filepath = os.path.join(target_path, filename)

        if os.path.isfile(filepath):
            file_ext = os.path.splitext(filename)[1].lower()

            moved = False
            for folder, exts in extensions.items():
                if file_ext in exts:
                    dest_folder = os.path.join(target_path, folder)

                    if not os.path.exists(dest_folder):
                        os.makedirs(dest_folder)

                    shutil.move(filepath, os.path.join(dest_folder, filename))
                    print(f"Moved: {filename} -> {folder}")
                    moved = True
                    break

            if not moved:
                print(f"Skipped: {filename} (No category found)")


if __name__ == "__main__":
    path_to_clean = "./test_folder"

    if os.path.exists(path_to_clean):
        organize_folder(path_to_clean)
        print(" Sorting was successful.✅")
    else:
        print("The requested address was not found. Please check the address.")
