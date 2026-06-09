from PIL import Image
import os

img_path = r'C:\Users\latus\.gemini\antigravity\brain\417bbc97-43b4-438c-867e-cfa6e853de32\media__1780935101018.jpg'
dest_dir = r'C:\Users\latus\.gemini\antigravity\scratch\rishabh-portfolio\assets'
os.makedirs(dest_dir, exist_ok=True)
dest_path = os.path.join(dest_dir, 'rishabh.png')

img = Image.open(img_path)
# Let's crop: left=55, top=90, right=205, bottom=240
# Size is 150x150 square
cropped = img.crop((54, 90, 204, 240))
cropped.save(dest_path)
print("Profile cropped and saved to:", dest_path)
