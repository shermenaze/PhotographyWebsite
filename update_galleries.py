#!/usr/bin/env python3
"""
Automatically update gallery HTML files with all images in their folders.
Just add photos to the folders and run this script!
"""

import os
import re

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

def update_gallery_html(html_path, images, image_folder_relative):
    """Update a gallery HTML file with the list of images"""
    
    if not os.path.exists(html_path):
        print(f"❌ {html_path} not found")
        return False
    
    # Read the current HTML
    with open(html_path, 'r', encoding='utf-8') as f:
        lines = f.readlines()
    
    # Generate the gallery items HTML
    gallery_items = []
    for i, image in enumerate(images, 1):
        gallery_items.append(f'                <div class="gallery-item" data-image="{image_folder_relative}/{image}" data-caption="Image {i}">\n')
        gallery_items.append(f'                    <img src="{image_folder_relative}/{image}" alt="Image {i}" loading="lazy">\n')
        gallery_items.append(f'                    <div class="gallery-overlay">\n')
        gallery_items.append(f'                        <span class="view-icon">+</span>\n')
        gallery_items.append(f'                    </div>\n')
        gallery_items.append(f'                </div>\n')
    
    # Find the gallery-grid section and replace its contents
    new_lines = []
    inside_gallery_grid = False
    grid_indent = ''
    
    for line in lines:
        if '<div class="gallery-grid">' in line:
            # Found the start - add the line and start replacing
            new_lines.append(line)
            inside_gallery_grid = True
            # Add all gallery items
            new_lines.extend(gallery_items)
        elif inside_gallery_grid:
            # Skip lines until we find the closing </div> for gallery-grid
            if line.strip() == '</div>' and not grid_indent:
                # This is the closing tag for gallery-grid
                new_lines.append(line)
                inside_gallery_grid = False
            # Skip all other lines inside gallery-grid
        else:
            # Normal line outside gallery-grid
            new_lines.append(line)
    
    # Write the updated HTML
    with open(html_path, 'w', encoding='utf-8') as f:
        f.writelines(new_lines)
    
    return True

def update_homepage_featured(html_path, all_images):
    """Update the homepage featured section with a mix of photos"""
    
    if not os.path.exists(html_path):
        print(f"❌ {html_path} not found")
        return False
    
    # Read the current HTML
    with open(html_path, 'r', encoding='utf-8') as f:
        lines = f.readlines()
    
    # Generate featured items - take up to 6 images (mix from all galleries)
    featured_items = []
    for i, (folder, image) in enumerate(all_images[:6], 1):
        featured_items.append(f'                <div class="featured-item" data-image="images/{folder}/{image}" data-caption="{folder.title()} photography">\n')
        featured_items.append(f'                    <img src="images/{folder}/{image}" alt="{folder.title()} photography" loading="lazy">\n')
        featured_items.append(f'                    <div class="featured-overlay">\n')
        featured_items.append(f'                        <span class="view-icon">+</span>\n')
        featured_items.append(f'                    </div>\n')
        featured_items.append(f'                </div>\n')
    
    # Find the featured-grid section and replace its contents
    new_lines = []
    inside_featured_grid = False
    
    for line in lines:
        if '<div class="featured-grid">' in line:
            # Found the start - add the line and start replacing
            new_lines.append(line)
            inside_featured_grid = True
            # Add all featured items
            new_lines.extend(featured_items)
        elif inside_featured_grid:
            # Skip lines until we find the closing </div> for featured-grid
            if line.strip() == '</div>' and '</div>' in line:
                # This is the closing tag for featured-grid
                new_lines.append(line)
                inside_featured_grid = False
            # Skip all other lines inside featured-grid
        else:
            # Normal line outside featured-grid
            new_lines.append(line)
    
    # Write the updated HTML
    with open(html_path, 'w', encoding='utf-8') as f:
        f.writelines(new_lines)
    
    return True

def main():
    base_dir = '/Users/dean.ba/Projects/PhotographyWebsite'
    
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
        'Weddings': {
            'html': os.path.join(base_dir, 'galleries', 'weddings.html'),
            'folder': os.path.join(base_dir, 'images', 'weddings'),
            'relative': '../images/weddings'
        }
    }
    
    print("🔍 Scanning galleries for images...\n")
    
    all_images = []  # Store all images for homepage featured section
    
    for gallery_name, paths in galleries.items():
        print(f"📁 {gallery_name} Gallery")
        
        # Get all images in the folder
        images = get_images_in_folder(paths['folder'])
        
        if not images:
            print(f"   ⚠️  No images found in {paths['folder']}")
            print()
            continue
        
        print(f"   Found {len(images)} image(s)")
        
        # Store first few images for homepage
        folder_name = gallery_name.lower()
        for img in images[:3]:  # Take first 3 from each gallery
            all_images.append((folder_name, img))
        
        # Update the HTML
        if update_gallery_html(paths['html'], images, paths['relative']):
            print(f"   ✅ Updated {gallery_name.lower()}.html with {len(images)} images")
        else:
            print(f"   ❌ Failed to update HTML")
        
        print()
    
    # Update homepage featured section
    print("🏠 Homepage")
    homepage_path = os.path.join(base_dir, 'index.html')
    if update_homepage_featured(homepage_path, all_images):
        print(f"   ✅ Updated featured section with {min(6, len(all_images))} images")
    else:
        print(f"   ❌ Failed to update homepage")
    print()
    
    print("✨ Done! Your galleries and homepage are now synced with your image folders.")
    print("💡 Just add photos to images/people/, images/street/, or images/weddings/")
    print("   and run this script again to update the website!")

if __name__ == "__main__":
    main()
