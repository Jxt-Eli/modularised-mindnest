from PIL import Image as PILImage

def check_gif(file_path):
    try:
        img = PILImage.open(file_path)
        print(f"GIF info for {file_path}:")
        print(f"Format: {img.format}")
        print(f"Size: {img.size}")
        print(f"Mode: {img.mode}")
        print(f"Number of frames: {getattr(img, 'n_frames', 1)}")
        return True
    except Exception as e:
        print(f"Error loading {file_path}: {str(e)}")
        return False
