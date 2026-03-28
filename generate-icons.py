from PIL import Image, ImageDraw, ImageFont
import os

def make_icon(size, path):
    img = Image.new("RGBA", (size, size), (10, 10, 15, 255))
    draw = ImageDraw.Draw(img)
    
    # Background circle
    margin = size * 0.08
    draw.ellipse([margin, margin, size-margin, size-margin], fill=(30, 30, 50, 255))
    
    # Coin symbol circle
    cx, cy = size/2, size/2
    r = size * 0.28
    draw.ellipse([cx-r, cy-r, cx+r, cy+r], fill=(255, 200, 60, 255))
    
    # GH₵ text
    font_size = int(size * 0.28)
    try:
        font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", font_size)
    except:
        font = ImageFont.load_default()
    
    text = "GH"
    bbox = draw.textbbox((0,0), text, font=font)
    tw = bbox[2] - bbox[0]
    th = bbox[3] - bbox[1]
    draw.text((cx - tw/2, cy - th/2 - size*0.02), text, fill=(10, 10, 15, 255), font=font)
    
    img.save(path, "PNG")
    print(f"Saved {path}")

make_icon(192, "/home/claude/savings-app/icon-192.png")
make_icon(512, "/home/claude/savings-app/icon-512.png")
