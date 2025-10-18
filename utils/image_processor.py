from PIL import Image
import numpy as np
import io

def extract_color_from_image(image_file, sample_area_size=50):
    try:
        if hasattr(image_file, 'read'):
            image = Image.open(image_file)
        else:
            image = Image.open(io.BytesIO(image_file))
        
        if image.mode != 'RGB':
            image = image.convert('RGB')
        
        width, height = image.size
        center_x, center_y = width // 2, height // 2
        
        half_size = sample_area_size // 2
        left = max(0, center_x - half_size)
        top = max(0, center_y - half_size)
        right = min(width, center_x + half_size)
        bottom = min(height, center_y + half_size)
        
        crop_area = image.crop((left, top, right, bottom))
        pixels = np.array(crop_area)
        
        avg_color = pixels.mean(axis=(0, 1))
        rgb = tuple(int(c) for c in avg_color)
        
        std_dev = pixels.std(axis=(0, 1)).mean()
        confidence = max(0, 100 - std_dev)
        
        hex_color = rgb_to_hex(rgb)
        
        return hex_color, rgb, confidence
    except Exception as e:
        raise Exception(f"Błąd: {str(e)}")

def rgb_to_hex(rgb):
    return '#{:02x}{:02x}{:02x}'.format(rgb[0], rgb[1], rgb[2])
