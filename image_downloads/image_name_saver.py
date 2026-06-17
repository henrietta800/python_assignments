import os

# folder_name = "image_downloads"

files = [f for f in os.listdir() if f.lower().endswith(".jpg")]

files.sort()

for i, file in enumerate(files, start=1):
    new_name = f"img{i:02}.jpg"

    old_path = os.path.join(file)
    new_path = os.path.join(new_name)

    os.rename(old_path, new_path)

print("Images renamed successfully.")