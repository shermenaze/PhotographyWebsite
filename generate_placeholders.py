#!/usr/bin/env python3
"""Generate placeholder images for the photography website"""

from PIL import Image, ImageDraw, ImageFont
import os

def create_placeholder(width, height, text, color, output_path):
    """Create a placeholder image with text"""
    img = Image.new('RGB', (width, height), color=color)
    draw = ImageDraw.Draw(img)
    
    # Try to use a system font, fallback to default
    try:
        font = ImageFont.truetype("/System/Library/Fonts/Helvetica.ttc", 40)
    except:
        font = ImageFont.load_default()
    
    # Get text bounding box
    bbox = draw.textbbox((0, 0), text, font=font)
    text_width = bbox[2] - bbox[0]
    text_height = bbox[3] - bbox[1]
    
    # Center the text
    x = (width - text_width) / 2
    y = (height - text_height) / 2
    
    # Draw text with shadow for better visibility
    shadow_color = (0, 0, 0) if sum(color) > 384 else (255, 255, 255)
    draw.text((x+2, y+2), text, font=font, fill=shadow_color)
    draw.text((x, y), text, font=font, fill=(200, 200, 200))
    
    # Save the image
    img.save(output_path, 'JPEG', quality=85)
    print(f"Created: {output_path}")

# Create directories
base_dir = "/Users/dean.ba/Projects/PhotographyWebsite/images"

# Hero image
create_placeholder(1920, 1080, "Hero Image - Replace with your photo", 
                   (85, 85, 85), os.path.join(base_dir, "hero/hero-1.jpg"))

# Featured images
for i in range(1, 7):
    create_placeholder(800, 600, f"Featured Image {i}", 
                       (119, 119, 119), os.path.join(base_dir, f"featured/featured-{i}.jpg"))

# People gallery
for i in range(1, 13):
    create_placeholder(800, 600, f"People Photo {i}", 
                       (102, 102, 102), os.path.join(base_dir, f"people/people-{i}.jpg"))

# Street gallery
for i in range(1, 13):
    create_placeholder(800, 600, f"Street Photo {i}", 
                       (136, 136, 136), os.path.join(base_dir, f"street/street-{i}.jpg"))

# Wedding gallery
for i in range(1, 13):
    create_placeholder(800, 600, f"Wedding Photo {i}", 
                       (85, 85, 85), os.path.join(base_dir, f"weddings/wedding-{i}.jpg"))

# About photo
create_placeholder(600, 800, "Your Portrait Photo", 
                   (119, 119, 119), os.path.join(base_dir, "about-photo.jpg"))

print("\nAll placeholder images created successfully!")
print("Replace these with your actual photos.")
