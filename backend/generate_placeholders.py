import os
from PIL import Image, ImageDraw, ImageFont

GLASSES_DIR = "static/glasses"
os.makedirs(GLASSES_DIR, exist_ok=True)

glasses_types = [
    "rectangular", "square", "wayfarer", "geometric", "oversized",
    "round", "oval", "aviator", "rimless", "curved",
    "wrap", "lightframes", "bottomheavy", "cateye", "topheavy", "semirimless"
]

for g_type in glasses_types:
    img = Image.new('RGB', (400, 200), color=(240, 240, 240))
    d = ImageDraw.Draw(img)
    # Just draw text identifying the placeholder
    text = g_type.replace('.jpg', '').title()
    d.text((50, 90), text, fill=(50,50,50))
    img.save(os.path.join(GLASSES_DIR, f"{g_type}.jpg"))

print("Dummy glasses images generated.")
