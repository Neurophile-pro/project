import shutil
from pathlib import Path
import os

# --- Configuration ---
# The main directory where the 'sub1', 'sub2', etc. folders are located
source_base_dir = Path("infinigen/outputs/dataset/") 
# The destination directory where all the image files will be moved
destination_dir = Path("dataset") 
# The pattern to match files within each subdirectory. '**' means recursive search.
# We are looking for files that end with '.png' inside a 'camera0' folder which is inside a 'frames' folder.
file_pattern = "coarse/*.blend" 
# ---------------------

# Create the destination directory if it does not exist
if not destination_dir.exists():
    os.makedirs(destination_dir)
    print(f"Created destination directory: {destination_dir}")

# Find all files matching the pattern recursively within the source_base_dir
# glob() returns a generator of Path objects
found_files = source_base_dir.glob(f"**/{file_pattern}")

x = 0

# Iterate over the found files and move each one
for file_path in found_files:
    print(str(file_path).split('/')[3])
    x+=1
    continue
    if file_path.is_file(): # Ensure it is a file and not a directory
        destination_file_path = destination_dir / file_path.name
        
        # Handle potential filename conflicts (optional: adds a number if file exists)
        if destination_file_path.exists():
            counter = 1
            while destination_file_path.exists():
                name = file_path.stem
                suffix = file_path.suffix
                destination_file_path = destination_dir / f"{name}_{counter}{suffix}"
                counter += 1

        try:
            x+=1
            # Move the file
#            shutil.move(str(file_path), str(destination_file_path))
            print(f"Moved: {file_path.name} to {destination_dir}")
        except shutil.Error as e:
            print(f"Error moving {file_path}: {e}")
        except Exception as e:
            print(f"An unexpected error occurred with file {file_path}: {e}")

print(x, "File moving process complete.")
