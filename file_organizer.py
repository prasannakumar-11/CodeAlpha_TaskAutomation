
import os
import shutil

# Get current project folder
base_folder = os.path.dirname(os.path.abspath(__file__))

# Create source and destination folders
source_folder = os.path.join(base_folder, "input_images")
destination_folder = os.path.join(base_folder, "organized_images")

os.makedirs(source_folder, exist_ok=True)
os.makedirs(destination_folder, exist_ok=True)

print("===== JPG FILE ORGANIZER =====")

# Find JPG files
files = os.listdir(source_folder)

count = 0

for file in files:

    if file.lower().endswith((".jpg", ".jpeg")):

        source_path = os.path.join(source_folder, file)
        destination_path = os.path.join(destination_folder, file)

        # Avoid overwriting existing files
        if os.path.exists(destination_path):
            print("Already exists:", file)
            continue

        shutil.move(source_path, destination_path)

        print("Moved:", file)
        count += 1

print("\nTotal files moved:", count)
print("Automation completed!")
