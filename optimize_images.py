#!/usr/bin/env python3
"""
Optimize all images for Netlify deployment.
Compresses images while maintaining quality, resizes if needed, and prepares for web.
"""

import os
import sys
from PIL import Image
from PIL.ExifTags import TAGS
import shutil

# EXIF orientation tag value
ORIENTATION = 274

def get_image_folders(base_dir):
    """Get list of image folders to optimize (excluding backups)"""
    images_base = os.path.join(base_dir, 'images')
    folders = []
    
    # Active folders that will be deployed
    active_folders = ['hero', 'featured', 'people', 'street', 'events']
    
    for folder in active_folders:
        folder_path = os.path.join(images_base, folder)
        if os.path.exists(folder_path):
            folders.append(folder_path)
    
    return folders

def fix_image_orientation(img):
    """Fix image orientation based on EXIF data"""
    try:
        # Check for EXIF orientation tag
        exif = img._getexif()
        if exif is not None:
            orientation = exif.get(ORIENTATION)
            if orientation == 3:
                img = img.rotate(180, expand=True)
            elif orientation == 6:
                img = img.rotate(270, expand=True)
            elif orientation == 8:
                img = img.rotate(90, expand=True)
    except (AttributeError, KeyError, TypeError):
        pass
    return img

def optimize_image(filepath, max_dimension=2400, quality=82, max_file_size_kb=None):
    """
    Optimize an image for web deployment.
    
    Args:
        filepath: Path to image file
        max_dimension: Maximum width or height (default 2400px for high-res displays)
        quality: JPEG quality (82 is a good balance)
        max_file_size_kb: Target max file size in KB (optional)
    
    Returns:
        tuple: (success, original_size, new_size, savings_percent)
    """
    try:
        if not os.path.exists(filepath):
            return False, 0, 0, 0
        
        original_size = os.path.getsize(filepath)
        
        # Open and process image
        img = Image.open(filepath)
        
        # Fix orientation
        img = fix_image_orientation(img)
        
        # Convert RGBA to RGB if needed (removes alpha channel)
        if img.mode == 'RGBA':
            # Create white background
            background = Image.new('RGB', img.size, (255, 255, 255))
            background.paste(img, mask=img.split()[3])  # Use alpha channel as mask
            img = background
        elif img.mode not in ('RGB', 'L'):
            img = img.convert('RGB')
        
        # Resize if too large
        width, height = img.size
        resized = False
        
        if width > max_dimension or height > max_dimension:
            if width > height:
                new_width = max_dimension
                new_height = int(height * (max_dimension / width))
            else:
                new_height = max_dimension
                new_width = int(width * (max_dimension / height))
            
            img = img.resize((new_width, new_height), Image.Resampling.LANCZOS)
            resized = True
        
        # Determine output format
        ext = os.path.splitext(filepath)[1].lower()
        
        # Save optimized version
        if ext in ('.jpg', '.jpeg', '.JPG', '.JPEG'):
            # Progressive JPEG for better perceived loading
            img.save(filepath, 'JPEG', quality=quality, optimize=True, progressive=True)
        elif ext in ('.png', '.PNG'):
            # PNG optimization
            img.save(filepath, 'PNG', optimize=True)
        else:
            # Convert to JPEG
            new_path = os.path.splitext(filepath)[0] + '.jpg'
            img.save(new_path, 'JPEG', quality=quality, optimize=True, progressive=True)
            if new_path != filepath:
                os.remove(filepath)
                filepath = new_path
        
        new_size = os.path.getsize(filepath)
        
        # If still too large, reduce quality further
        if max_file_size_kb and new_size > max_file_size_kb * 1024:
            quality_reduction = 5
            current_quality = quality
            
            while new_size > max_file_size_kb * 1024 and current_quality > 60:
                current_quality -= quality_reduction
                img.save(filepath, 'JPEG', quality=current_quality, optimize=True, progressive=True)
                new_size = os.path.getsize(filepath)
        
        savings = ((original_size - new_size) / original_size * 100) if original_size > 0 else 0
        
        return True, original_size, new_size, savings
        
    except Exception as e:
        print(f"  ❌ Error optimizing {os.path.basename(filepath)}: {e}")
        return False, 0, 0, 0

def optimize_folder(folder_path, max_dimension=2400, quality=82):
    """Optimize all images in a folder"""
    if not os.path.exists(folder_path):
        return 0, 0, 0
    
    optimized_count = 0
    total_original_size = 0
    total_new_size = 0
    
    # Get all image files
    image_extensions = {'.jpg', '.jpeg', '.png', '.JPG', '.JPEG', '.PNG'}
    image_files = [
        f for f in os.listdir(folder_path)
        if any(f.lower().endswith(ext) for ext in image_extensions)
        and not f.startswith('.')
    ]
    
    if not image_files:
        return 0, 0, 0
    
    folder_name = os.path.basename(folder_path)
    print(f"\n📁 {folder_name}/ ({len(image_files)} images)")
    
    for filename in sorted(image_files):
        filepath = os.path.join(folder_path, filename)
        success, orig_size, new_size, savings = optimize_image(
            filepath, 
            max_dimension=max_dimension, 
            quality=quality
        )
        
        if success:
            optimized_count += 1
            total_original_size += orig_size
            total_new_size += new_size
            
            if savings > 1:  # Only show if significant savings
                print(f"  ✅ {filename}: {orig_size/1024:.0f}KB → {new_size/1024:.0f}KB ({savings:.0f}% smaller)")
            elif orig_size != new_size:
                print(f"  ✅ {filename}: {orig_size/1024:.0f}KB → {new_size/1024:.0f}KB")
            else:
                print(f"  ✓ {filename}: Already optimized")
    
    return optimized_count, total_original_size, total_new_size

def main():
    base_dir = '/Users/dean.ba/Projects/PhotographyWebsite'
    
    print("🖼️  Image Optimization for Netlify Deployment")
    print("=" * 50)
    
    # Get folders to optimize
    folders = get_image_folders(base_dir)
    
    if not folders:
        print("❌ No image folders found to optimize")
        return
    
    print(f"\nFound {len(folders)} folder(s) to optimize:")
    for folder in folders:
        print(f"  - {os.path.basename(folder)}")
    
    # Optimization settings
    # max_dimension: 2400px is good for high-res displays while keeping file sizes reasonable
    # quality: 82 is a good balance between quality and file size
    max_dimension = 2400
    quality = 82
    
    print(f"\n⚙️  Settings:")
    print(f"  Max dimension: {max_dimension}px")
    print(f"  JPEG quality: {quality}")
    print(f"  Progressive JPEG: Enabled")
    
    # Optimize each folder
    total_optimized = 0
    total_original_size = 0
    total_new_size = 0
    
    for folder_path in folders:
        count, orig_size, new_size = optimize_folder(folder_path, max_dimension, quality)
        total_optimized += count
        total_original_size += orig_size
        total_new_size += new_size
    
    # Summary
    print("\n" + "=" * 50)
    print("📊 Summary")
    print("=" * 50)
    
    if total_optimized > 0:
        total_savings = ((total_original_size - total_new_size) / total_original_size * 100) if total_original_size > 0 else 0
        total_savings_mb = (total_original_size - total_new_size) / (1024 * 1024)
        
        print(f"✅ Optimized: {total_optimized} image(s)")
        print(f"📦 Original size: {total_original_size / (1024*1024):.1f} MB")
        print(f"📦 Optimized size: {total_new_size / (1024*1024):.1f} MB")
        print(f"💾 Space saved: {total_savings_mb:.1f} MB ({total_savings:.1f}%)")
    else:
        print("ℹ️  All images are already optimized!")
    
    print("\n✨ Images are now optimized for Netlify deployment!")
    print("🚀 Ready to deploy!")

if __name__ == "__main__":
    main()
