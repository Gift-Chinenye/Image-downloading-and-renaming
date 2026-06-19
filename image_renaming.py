import os

folder_path = r"C:\Users\HomePC\Desktop\Assignment\ThirdAssignment\image_renaming\Assignment_images"

images = [f for f in os.listdir(folder_path) if f.lower().endswith(('.jpg', '.jpeg'))]
images.sort()

for index, filename in enumerate(images, start=1):
    new_name = f"Gif{index:02d}.jpg"
    old_file = os.path.join(folder_path, filename)
    new_file = os.path.join(folder_path, new_name)
    os.rename(old_file, new_file)
    print(f"Renamed: {filename} -> {new_name}")

print("Renaming complete!")