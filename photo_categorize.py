import os
import exifread
import shutil

def categorize_photos_by_device_model(directory):
    for filename in os.listdir(directory):
        if filename.lower().endswith(('.jpg', '.jpeg', '.png', 'nef')):
            filepath = os.path.join(directory, filename)
            with open(filepath, 'rb') as f:
                tags = exifread.process_file(f, stop_tag="Image Model", details=False)
                device_model = tags.get('Image Model')
                if device_model:
                    model_name = str(device_model).replace('/', '-')
                else:
                    model_name = 'Unknown'
                target_dir = os.path.join(directory, model_name)
                os.makedirs(target_dir, exist_ok=True)
                print(f"Moving {filename} to {target_dir}")
                shutil.move(filepath, os.path.join(target_dir, filename))

if __name__ == "__main__":
    # 修改为你的照片目录路径
    photo_dir = "/use/path/to/your/photo/directory"
    categorize_photos_by_device_model(photo_dir)
