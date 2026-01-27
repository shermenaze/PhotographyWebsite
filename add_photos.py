#!/usr/bin/env python3
"""
Automatically add and optimize new photos to your website.
Just drop photos in the image folders and run this script!
"""

from PIL import Image
import os
import shutil
import re

def get_next_number(folder, prefix):
    """Find the next available number for a photo"""
    pattern = re.compile(f"{prefix}-(\\d+)\\.jpg")
    max_num = 0
    
    for filename in os.listdir(folder):
        match = pattern.match(filename)
        if match:
            num = int(match.group(1))
            max_num = max(max_num, num)
    
    return max_num + 1

def optimize_image(input_path, output_path, max_dimension=2000, quality=85):
    """Optimize an image for web use"""
    try:
        img = Image.open(input_path)
        
        if img.mode == 'RGBA':
            img = img.convert('RGB')
        
        width, height = img.size
        if width > max_dimension or height > max_dimension:
            if width > height:
                new_width = max_dimension
                new_height = int(height * (max_dimension / width))
            else:
                new_height = max_dimension
                new_width = int(width * (max_dimension / height))
            
            img = img.resize((new_width, new_height), Image.Resampling.LANCZOS)
        
        img.save(output_path, 'JPEG', quality=quality, optimize=True)
        
        original_size = os.path.getsize(input_path)
        new_size = os.path.getsize(output_path)
        
        return True, original_size, new_size
    except Exception as e:
        return False, 0, 0

def process_new_photos(base_dir):
    """Process all new photos in the image directories"""
    
    folders = {
        'people': 'people',
        'street': 'street',
        'weddings': 'wedding',
        'featured': 'featured',
        'hero': 'hero'
    }
    
    backup_dir = os.path.join(base_dir, 'originals_backup')
    os.makedirs(backup_dir, exist_ok=True)
    
    total_processed = 0
    
    for folder_name, prefix in folders.items():
        folder_path = os.path.join(base_dir, folder_name)
        if not os.path.exists(folder_path):
            continue
        
        # Find all IMG_*.jpg or IMG_*.JPG files
        new_photos = [f for f in os.listdir(folder_path) 
                     if f.startswith('IMG_') and (f.endswith('.jpg') or f.endswith('.JPG'))]
        
        if not new_photos:
            continue
        
        print(f"\n📁 Processing {folder_name}/ folder...")
        next_num = get_next_number(folder_path, prefix)
        
        for photo in sorted(new_photos):
            input_path = os.path.join(folder_path, photo)
            output_name = f"{prefix}-{next_num}.jpg"
            output_path = os.path.join(folder_path, output_name)
            
            # Skip if already processed
            if os.path.exists(output_path):
                print(f"  ⏭️  {output_name} already exists, skipping...")
                next_num += 1
                continue
            
            print(f"  📸 {photo}")
            
            # Backup original
            backup_path = os.path.join(backup_dir, photo)
            if not os.path.exists(backup_path):
                shutil.copy2(input_path, backup_path)
                print(f"     ✅ Backed up to originals_backup/")
            
            # Optimize
            success, orig_size, new_size = optimize_image(input_path, output_path)
            
            if success:
                savings = (1 - new_size/orig_size) * 100 if orig_size > 0 else 0
                print(f"     ✅ Optimized: {orig_size/1024:.0f}KB → {new_size/1024:.0f}KB (saved {savings:.0f}%)")
                print(f"     ✅ Saved as: {output_name}")
                total_processed += 1
                next_num += 1
            else:
                print(f"     ❌ Error optimizing image")
    
    return total_processed

def main():
    base_dir = '/Users/dean.ba/Projects/PhotographyWebsite/images'
    
    print("🔍 Scanning for new photos...")
    processed = process_new_photos(base_dir)
    
    if processed == 0:
        print("\n✅ No new photos found!")
        print("   Drop IMG_*.JPG files in the image folders to add them.")
    else:
        print(f"\n✨ Successfully processed {processed} photo(s)!")
        print("\n📝 Next steps:")
        print("   1. Refresh your browser to see the new photos")
        print("   2. If you added many photos, update the HTML files to include them")
        print("   3. Check ADD_MORE_PHOTOS.md for HTML update instructions")

if __name__ == "__main__":
    main()
