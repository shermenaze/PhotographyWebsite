# How to Add More Photos

Your website is now displaying your 7 actual photos! Here's how to add more:

## Current Setup

✅ **Hero**: 1 photo (hero-1.jpg)  
✅ **Featured**: 6 photos on homepage (all 7 of your photos)  
✅ **People Gallery**: 2 photos  
✅ **Street Gallery**: 2 photos  
✅ **Weddings Gallery**: 1 photo  

## Quick Method: Use the Python Script

### Step 1: Add your new photos to the correct folder

Copy your new photos to:
- `images/people/` for people photography
- `images/street/` for street photography
- `images/weddings/` for wedding photography
- `images/featured/` for featured homepage images
- `images/hero/` for hero images

### Step 2: Run the add photos script

I'll create a script that automatically:
1. Finds all your new photos
2. Optimizes them for web
3. Renames them properly
4. Updates the HTML files

```bash
cd /Users/dean.ba/Projects/PhotographyWebsite
python3 add_photos.py
```

## Manual Method

### Adding Photos to People Gallery

1. **Export your photo** at 2000px max dimension, save as `people-3.jpg`
2. **Copy to folder**: `images/people/people-3.jpg`
3. **Edit** `galleries/people.html`
4. **Add this code** before the closing `</div>` of gallery-grid:

```html
<div class="gallery-item" data-image="../images/people/people-3.jpg" data-caption="Portrait 3">
    <img src="../images/people/people-3.jpg" alt="Portrait 3" loading="lazy">
    <div class="gallery-overlay">
        <span class="view-icon">+</span>
    </div>
</div>
```

### Same Process for Other Galleries

- **Street**: Edit `galleries/street.html`, use `street-3.jpg`, `street-4.jpg`, etc.
- **Weddings**: Edit `galleries/weddings.html`, use `wedding-2.jpg`, `wedding-3.jpg`, etc.

## Image Optimization Tips

Your photos were originally 2-3MB each and 6000x4000px. After optimization:
- Size: ~200-400KB (90% smaller!)
- Dimensions: 2000x1333px
- Quality: Still excellent for web

### Optimize New Photos

Use the optimization script:

```bash
cd /Users/dean.ba/Projects/PhotographyWebsite
python3 setup_photos.py
```

Or manually:
1. **Resize** to max 2000px on longest side
2. **Export as JPEG** at 85% quality
3. **Use tools**:
   - Preview (Mac): Export > Adjust size
   - ImageOptim (free Mac app)
   - Photoshop: Save for Web

## Photo Backups

Your original high-resolution photos are backed up in:
```
images/originals_backup/
```

Never delete this folder! Keep your originals safe.

## Naming Convention

Follow this pattern:
- `people-1.jpg`, `people-2.jpg`, `people-3.jpg`...
- `street-1.jpg`, `street-2.jpg`, `street-3.jpg`...
- `wedding-1.jpg`, `wedding-2.jpg`, `wedding-3.jpg`...
- `featured-1.jpg`, `featured-2.jpg`...
- `hero-1.jpg`, `hero-2.jpg`...

## Updating Homepage Featured Section

The homepage shows 6 featured images. Currently it shows all 7 of your photos.

To update, edit `index.html` and modify the featured-grid section.

## Category Preview Images

The three category cards on the homepage use:
- People: `images/people/people-1.jpg`
- Street: `images/street/street-1.jpg`
- Weddings: `images/weddings/wedding-1.jpg`

These are automatically the first photo in each gallery.

## Quick Tips

1. **Quality over quantity** - Show only your best 15-20 photos per gallery
2. **Consistent editing** - Maintain similar color grading across galleries
3. **File size** - Keep images under 500KB for fast loading
4. **Aspect ratios** - Mix of orientations (landscape/portrait) looks best
5. **Storytelling** - Arrange photos in a compelling order

## Need Help?

Run the automated script (coming next) or follow the manual HTML editing steps above.
