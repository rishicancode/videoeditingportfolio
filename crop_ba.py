from PIL import Image
import os

img_path = r'C:\Users\latus\.gemini\antigravity\brain\417bbc97-43b4-438c-867e-cfa6e853de32\media__1780935688381.jpg'
dest_dir = r'C:\Users\latus\.gemini\antigravity\scratch\rishabh-portfolio\assets'
os.makedirs(dest_dir, exist_ok=True)

img = Image.open(img_path)
w, h = img.size # w=1024, h=576

# Crop left half (Before)
before_img = img.crop((0, 0, w//2, h))
before_img.save(os.path.join(dest_dir, 'before.jpg'))

# Crop right half (After)
after_img = img.crop((w//2, 0, w, h))
after_img.save(os.path.join(dest_dir, 'after.jpg'))

print("Before and After images successfully cropped and saved.")
