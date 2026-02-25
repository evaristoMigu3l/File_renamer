import os

# 1️⃣ Set the folder where your files are
folder_path = "/path/to/your/files"

# 2️⃣ List all files in the folder
files = [f for f in os.listdir(folder_path) if os.path.isfile(os.path.join(folder_path, f))]

# 3️⃣ Sort files by modification time (oldest first)
files.sort(key=lambda x: os.path.getmtime(os.path.join(folder_path, x)))

# 4️⃣ Rename files in order
for i, filename in enumerate(files, start=1):
    ext = os.path.splitext(filename)[1]  # keep original file extension
    new_name = f"file{i}{ext}"
    old_path = os.path.join(folder_path, filename)
    
    # 🔥 YOUR ADDITION - Check if it's a video
    if ext == ".mp4":
        # Create Videos folder if it doesn't exist
        videos_folder = os.path.join(folder_path, "Videos")
        os.makedirs(videos_folder, exist_ok=True)
        # Put the file in Videos folder
        new_path = os.path.join(videos_folder, new_name)
    else:
        # Keep other files in the main folder
        new_path = os.path.join(folder_path, new_name)
    
    os.rename(old_path, new_path)
    print(f"Renamed {filename} -> {new_name}")

print("All done! 🔥")
