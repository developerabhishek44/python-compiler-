from PIL import Image, ImageDraw, ImageFont
import os

def create_app_icon(size):
    """Create app icon with Python logo"""
    # Create image with transparent background
    img = Image.new('RGBA', (size, size), (0, 122, 204, 255))  # Blue background
    draw = ImageDraw.Draw(img)

    # Try to use a better font, fallback to default if not available
    try:
        # Use a system font or default
        font = ImageFont.truetype("arial.ttf", size//2)
    except:
        font = ImageFont.load_default()

    # Draw Python emoji/snake symbol
    # Since emoji might not work well, let's draw a simple Python-inspired design
    # Draw a snake-like curve
    draw.ellipse([size//4, size//4, 3*size//4, 3*size//4], fill=(255, 255, 255, 255))

    # Draw "PY" text
    bbox = draw.textbbox((0, 0), "PY", font=font)
    text_width = bbox[2] - bbox[0]
    text_height = bbox[3] - bbox[1]
    x = (size - text_width) // 2
    y = (size - text_height) // 2
    draw.text((x, y), "PY", fill=(0, 122, 204, 255), font=font)

    return img

def create_icons():
    """Create all required icon sizes"""
    sizes = [192, 512]
    icons_dir = "icons"

    if not os.path.exists(icons_dir):
        os.makedirs(icons_dir)

    for size in sizes:
        icon = create_app_icon(size)
        filename = f"icon-{size}x{size}.png"
        filepath = os.path.join(icons_dir, filename)
        icon.save(filepath, "PNG")
        print(f"Created {filename}")

    print("All icons created successfully!")

if __name__ == "__main__":
    create_icons()