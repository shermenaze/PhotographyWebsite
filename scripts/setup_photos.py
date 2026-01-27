#!/usr/bin/env python3
"""Setup and optimize user's actual photos for the website"""

from PIL import Image
import os
import shutil

def optimize_image(input_path, output_path, max_dimension=2000, quality=85):
    """Optimize an image for web use"""
    try:
        img = Image.open(input_path)
        
        # Convert RGBA to RGB if needed
        if img.mode == 'RGBA':
            img = img.convert('RGB')
        
        # Resize if too large
        width, height = img.size
        if width > max_dimension or height > max_dimension:
            if width > height:
                new_width = max_dimension
                new_height = int(height * (max_dimension / width))
            else:
                new_height = max_dimension
                new_width = int(width * (max_dimension / height))
            
            img = img.resize((new_width, new_height), Image.Resampling.LANCZOS)
            print(f"  Resized from {width}x{height} to {new_width}x{new_height}")
        
        # Save optimized version
        img.save(output_path, 'JPEG', quality=quality, optimize=True)
        
        # Get file sizes
        original_size = os.path.getsize(input_path)
        new_size = os.path.getsize(output_path)
        savings = (1 - new_size/original_size) * 100
        
        print(f"  Original: {original_size/1024:.1f}KB → Optimized: {new_size/1024:.1f}KB (saved {savings:.1f}%)")
        return True
    except Exception as e:
        print(f"  Error: {e}")
        return False

# Mapping of current photos to their new names
photo_mapping = {
    'hero/IMG_2984.JPG': 'hero/hero-1.jpg',
    'featured/IMG_2982.JPG': 'featured/featured-1.jpg',
    'people/IMG_2980.JPG': 'people/people-1.jpg',
    'people/IMG_2995.JPG': 'people/people-2.jpg',
    'street/IMG_2981.JPG': 'street/street-1.jpg',
    'street/IMG_2998.JPG': 'street/street-2.jpg',
    'weddings/IMG_3005.JPG': 'weddings/wedding-1.jpg',
}

base_dir = '/Users/dean.ba/Projects/PhotographyWebsite/images'
backup_dir = os.path.join(base_dir, 'originals_backup')

# Create backup directory
os.makedirs(backup_dir, exist_ok=True)

print("Setting up and optimizing your photos...\n")

for original, new_name in photo_mapping.items():
    original_path = os.path.join(base_dir, original)
    new_path = os.path.join(base_dir, new_name)
    backup_path = os.path.join(backup_dir, os.path.basename(original))
    
    if os.path.exists(original_path):
        print(f"Processing: {original}")
        
        # Backup original
        if not os.path.exists(backup_path):
            shutil.copy2(original_path, backup_path)
            print(f"  Backed up to: originals_backup/{os.path.basename(original)}")
        
        # Optimize and save with new name
        if optimize_image(original_path, new_path):
            print(f"  Saved as: {new_name}")
        print()

print("\n✅ Photo setup complete!")
print(f"📁 Original photos backed up to: images/originals_backup/")
print(f"🖼️  Optimized photos ready to use")
print(f"\n🌐 Refresh your browser to see your actual photos!")
