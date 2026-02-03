#!/usr/bin/env python3
"""
Automatically update gallery HTML files with all images in their folders.
Just add photos to the folders and run this script!
"""

import os
import re
import shutil
from PIL import Image

def get_images_in_folder(folder_path):
    """Get all image files in a folder"""
    if not os.path.exists(folder_path):
        return []
    
    # Get all image files (jpg, jpeg, png, etc.)
    valid_extensions = {'.jpg', '.jpeg', '.png', '.JPG', '.JPEG', '.PNG'}
    images = []
    
    for filename in sorted(os.listdir(folder_path)):
        if any(filename.endswith(ext) for ext in valid_extensions):
            # Skip hidden files and .gitkeep
            if not filename.startswith('.'):
                images.append(filename)
    
    return images

def get_image_orientation(image_path):
    """Determine image orientation based on aspect ratio"""
    try:
        img = Image.open(image_path)
        width, height = img.size
        ratio = width / height
        
        if ratio > 1.6:
            return "wide"  # Cinematic/ultra-wide
        elif ratio > 1.2:
            return "landscape"  # 16:9 style
        elif ratio > 0.9:
            return "square"  # Square-ish
        elif ratio > 0.6:
            return "portrait"  # 9:16 style
        else:
            return "portrait"  # Tall portrait
    except Exception:
        return "landscape"  # Default fallback

def needs_optimization(filepath, max_dimension=2000, max_size_kb=500):
    """Return True if image should be optimized (too large or dimensions too big)."""
    try:
        if not os.path.exists(filepath):
            return False
        size_kb = os.path.getsize(filepath) / 1024
        if size_kb <= max_size_kb:
            img = Image.open(filepath)
            w, h = img.size
            img.close()
            if w <= max_dimension and h <= max_dimension:
                return False
        return True
    except Exception:
        return False

def optimize_image_in_place(filepath, max_dimension=2000, quality=85):
    """Optimize image for web; overwrites file. Keeps same filename. Returns True if optimized."""
    try:
        img = Image.open(filepath)
        if img.mode == 'RGBA':
            img = img.convert('RGB')
        w, h = img.size
        if w > max_dimension or h > max_dimension:
            if w > h:
                new_w, new_h = max_dimension, int(h * max_dimension / w)
            else:
                new_h, new_w = max_dimension, int(w * max_dimension / h)
            img = img.resize((new_w, new_h), Image.Resampling.LANCZOS)
        lower = filepath.lower()
        if lower.endswith('.png'):
            img.save(filepath, 'PNG', optimize=True)
        else:
            img.save(filepath, 'JPEG', quality=quality, optimize=True)
        return True
    except Exception as e:
        print(f"     ❌ Error optimizing {os.path.basename(filepath)}: {e}")
        return False

def optimize_folder(folder_path, backup_dir):
    """Optimize all images in folder that need it. Returns count optimized."""
    optimized = 0
    for filename in get_images_in_folder(folder_path):
        filepath = os.path.join(folder_path, filename)
        if not needs_optimization(filepath):
            continue
        backup_path = os.path.join(backup_dir, filename)
        if not os.path.exists(backup_path):
            shutil.copy2(filepath, backup_path)
            print(f"     📦 Backed up {filename}")
        orig_size = os.path.getsize(filepath)
        if optimize_image_in_place(filepath):
            new_size = os.path.getsize(filepath)
            saved = (1 - new_size / orig_size) * 100 if orig_size > 0 else 0
            print(f"     ✅ Optimized {filename}: {orig_size/1024:.0f}KB → {new_size/1024:.0f}KB ({saved:.0f}% smaller)")
            optimized += 1
    return optimized

def update_gallery_html(html_path, images, image_folder_relative):
    """Update a gallery HTML file with the list of images"""
    
    if not os.path.exists(html_path):
        print(f"❌ {html_path} not found")
        return False
    
    # Read the current HTML
    with open(html_path, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Generate the gallery items HTML
    gallery_items = []
    for i, image in enumerate(images, 1):
        gallery_items.append(f'                <div class="gallery-item" data-image="{image_folder_relative}/{image}" data-caption="Image {i}">')
        gallery_items.append(f'                    <img src="{image_folder_relative}/{image}" alt="Image {i}" loading="lazy">')
        gallery_items.append(f'                    <div class="gallery-overlay">')
        gallery_items.append(f'                        <span class="view-icon">+</span>')
        gallery_items.append(f'                    </div>')
        gallery_items.append(f'                </div>')
    
    gallery_html = '\n'.join(gallery_items)
    
    # Use regex to replace the entire gallery-grid contents
    pattern = r'(<div class="gallery-grid">)[\s\S]*?(</div>\s*</div>\s*</section>)'
    replacement = f'\\1\n{gallery_html}\n            \\2'
    
    new_content = re.sub(pattern, replacement, content)
    
    # Write the updated HTML
    with open(html_path, 'w', encoding='utf-8') as f:
        f.write(new_content)
    
    return True

def update_homepage_featured(html_path, all_images, base_dir):
    """Update the homepage featured section with a mix of photos"""
    
    if not os.path.exists(html_path):
        print(f"❌ {html_path} not found")
        return False
    
    # Read the current HTML
    with open(html_path, 'r', encoding='utf-8') as f:
        lines = f.readlines()
    
    # Generate featured items - show ALL images with orientation classes
    featured_items = []
    for i, (folder, image) in enumerate(all_images, 1):
        # Get image orientation
        image_path = os.path.join(base_dir, 'images', folder, image)
        orientation = get_image_orientation(image_path)
        
        featured_items.append(f'                <div class="featured-item {orientation}" data-image="images/{folder}/{image}" data-caption="Featured work">\n')
        featured_items.append(f'                    <img src="images/{folder}/{image}" alt="Featured work" loading="lazy">\n')
        featured_items.append(f'                    <div class="featured-overlay">\n')
        featured_items.append(f'                        <span class="view-icon">+</span>\n')
        featured_items.append(f'                    </div>\n')
        featured_items.append(f'                </div>\n')
    
    # Find the featured-grid section and replace its contents
    new_lines = []
    inside_featured_grid = False
    skip_depth = 0
    
    for line in lines:
        if '<div class="featured-grid">' in line:
            # Found the start - add the line and start skipping content
            new_lines.append(line)
            inside_featured_grid = True
            skip_depth = 0
            # Add all featured items
            new_lines.extend(featured_items)
        elif inside_featured_grid:
            # Count div depth to find the matching closing tag
            if '<div' in line:
                skip_depth += 1
            if '</div>' in line:
                if skip_depth == 0:
                    # This is the closing tag for featured-grid
                    new_lines.append(line)
                    inside_featured_grid = False
                else:
                    skip_depth -= 1
            # Skip all lines inside featured-grid
        else:
            # Normal line outside featured-grid
            new_lines.append(line)
    
    # Write the updated HTML
    with open(html_path, 'w', encoding='utf-8') as f:
        f.writelines(new_lines)
    
    return True

def update_category_cards(html_path, galleries_dict, base_dir):
    """Update category card images in homepage"""
    
    if not os.path.exists(html_path):
        print(f"❌ {html_path} not found")
        return False
    
    # Read the current HTML
    with open(html_path, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Map gallery names to their folder names and category titles
    category_mapping = {
        'People': ('people', 'People'),
        'Street': ('street', 'Street'),
        'EVENTS': ('events', 'EVENTS')
    }
    
    updated = False
    for gallery_name, (folder_name, category_title) in category_mapping.items():
        if gallery_name not in galleries_dict:
            continue
        
        folder_path = galleries_dict[gallery_name]['folder']
        images = get_images_in_folder(folder_path)
        
        if not images:
            continue
        
        # Use the first image for the category card
        category_image = images[0]
        
        # Update the category card image
        # Pattern matches: <img src="images/{folder}/..." within the category card for this gallery
        pattern = rf'(<a href="galleries/{folder_name}\.html" class="category-card">[\s\S]*?<div class="category-image">\s*<img src=")(images/{folder_name}/)([^"]+)(")'
        replacement = f'\\1\\2{category_image}\\4'
        new_content = re.sub(pattern, replacement, content)
        
        if new_content != content:
            content = new_content
            updated = True
    
    if updated:
        with open(html_path, 'w', encoding='utf-8') as f:
            f.write(content)
        return True
    
    return False

def main():
    base_dir = '/Users/dean.ba/Projects/PhotographyWebsite'
    images_base = os.path.join(base_dir, 'images')
    backup_dir = os.path.join(images_base, 'originals_backup')
    os.makedirs(backup_dir, exist_ok=True)
    
    # Step 1: Optimize images that need it (before updating HTML)
    print("🖼️  Checking images for optimization...\n")
    folders_to_optimize = ['hero', 'featured', 'people', 'street', 'events']
    total_optimized = 0
    for folder_name in folders_to_optimize:
        folder_path = os.path.join(images_base, folder_name)
        if not os.path.exists(folder_path):
            continue
        count = optimize_folder(folder_path, backup_dir)
        if count > 0:
            print(f"   📁 {folder_name}/: {count} image(s) optimized\n")
            total_optimized += count
    if total_optimized == 0:
        print("   ✅ All images already optimized (or under threshold).\n")
    else:
        print(f"   ✨ Total: {total_optimized} image(s) optimized.\n")
    
    galleries = {
        'People': {
            'html': os.path.join(base_dir, 'galleries', 'people.html'),
            'folder': os.path.join(base_dir, 'images', 'people'),
            'relative': '../images/people'
        },
        'Street': {
            'html': os.path.join(base_dir, 'galleries', 'street.html'),
            'folder': os.path.join(base_dir, 'images', 'street'),
            'relative': '../images/street'
        },
        'EVENTS': {
            'html': os.path.join(base_dir, 'galleries', 'events.html'),
            'folder': os.path.join(base_dir, 'images', 'events'),
            'relative': '../images/events'
        }
    }
    
    print("🔍 Scanning galleries for images...\n")
    
    for gallery_name, paths in galleries.items():
        print(f"📁 {gallery_name} Gallery")
        
        # Get all images in the folder
        images = get_images_in_folder(paths['folder'])
        
        if not images:
            print(f"   ⚠️  No images found in {paths['folder']}")
            print()
            continue
        
        print(f"   Found {len(images)} image(s)")
        
        # Update the HTML
        if update_gallery_html(paths['html'], images, paths['relative']):
            print(f"   ✅ Updated {gallery_name.lower()}.html with {len(images)} images")
        else:
            print(f"   ❌ Failed to update HTML")
        
        print()
    
    # Update homepage featured section with images from featured folder
    print("🏠 Homepage Featured Section")
    featured_folder = os.path.join(base_dir, 'images', 'featured')
    featured_images = get_images_in_folder(featured_folder)
    
    if featured_images:
        # Convert to (folder, image) format for the function - show ALL images
        all_images = [('featured', img) for img in featured_images]
        homepage_path = os.path.join(base_dir, 'index.html')
        if update_homepage_featured(homepage_path, all_images, base_dir):
            print(f"   ✅ Updated with {len(all_images)} images from featured folder (responsive layout)")
        else:
            print(f"   ❌ Failed to update homepage")
    else:
        print(f"   ⚠️  No images found in featured folder")
    print()
    
    # Update category cards
    print("🖼️  Category Cards")
    homepage_path = os.path.join(base_dir, 'index.html')
    if update_category_cards(homepage_path, galleries, base_dir):
        print(f"   ✅ Updated category card images")
    else:
        print(f"   ℹ️  Category cards already up to date")
    print()
    
    # Update hero image
    print("🎯 Hero Image")
    hero_folder = os.path.join(base_dir, 'images', 'hero')
    hero_images = get_images_in_folder(hero_folder)
    
    if hero_images:
        # Use the first image as hero
        hero_image = hero_images[0]
        homepage_path = os.path.join(base_dir, 'index.html')
        
        # Read and update hero image path
        with open(homepage_path, 'r', encoding='utf-8') as f:
            content = f.read()
        
        # Update hero image src
        import re
        pattern = r'(<div class="hero-image">\s*<img src=")([^"]+)(")'
        replacement = f'\\1images/hero/{hero_image}\\3'
        new_content = re.sub(pattern, replacement, content)
        
        if new_content != content:
            with open(homepage_path, 'w', encoding='utf-8') as f:
                f.write(new_content)
            print(f"   ✅ Updated hero image to {hero_image}")
        else:
            print(f"   ℹ️  Hero image already set to {hero_image}")
    else:
        print(f"   ⚠️  No images found in hero folder")
    print()
    
    print("✨ Done! Your galleries and homepage are now synced with your image folders.")
    print("💡 Add photos to:")
    print("   - images/hero/ for the main hero image (first image used)")
    print("   - images/featured/ for homepage Featured Work section")
    print("   - images/people/, images/street/, images/events/ for galleries")
    print("   Then run this script again to update the website!")

if __name__ == "__main__":
    main()
