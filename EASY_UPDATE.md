# Easy Photo Updates

## How to Add Photos to Your Website

No more renaming! No more manual HTML editing! Just drop and run.

### Step 1: Add Your Photos

Drop your photos (with ANY filename) into:
- `images/people/` - for people photography
- `images/street/` - for street photography  
- `images/weddings/` - for wedding photography

**Any image format works:** `.jpg`, `.JPG`, `.jpeg`, `.png`, etc.

### Step 2: Run the Script

```bash
cd /Users/dean.ba/Projects/PhotographyWebsite
python3 update_galleries.py
```

### Step 3: Done!

That's it! Your website now shows all images from those folders.

## What Gets Updated

The script automatically updates:

✅ **People Gallery** - shows ALL images in `images/people/`  
✅ **Street Gallery** - shows ALL images in `images/street/`  
✅ **Weddings Gallery** - shows ALL images in `images/weddings/`  
✅ **Homepage Featured** - shows 6 images (mix from all galleries)

## Examples

```bash
# Add 5 new street photos
cp ~/Desktop/street_photos/*.jpg images/street/
python3 update_galleries.py

# Add wedding photos with original camera names
cp ~/Desktop/wedding_shoot/IMG_*.JPG images/weddings/
python3 update_galleries.py

# Remove a photo you don't like
rm images/people/IMG_2980.JPG
python3 update_galleries.py
```

## Tips

- **No renaming needed** - Keep your original filenames
- **Quality control** - Only put your best photos in the folders
- **Run anytime** - The script is safe to run multiple times
- **Remove photos** - Just delete from folder and rerun script

## Current Photo Count

Last run:
- People: 14 photos
- Street: 18 photos
- Weddings: 13 photos
- Homepage: 6 featured photos

---

**That's it!** Your website automatically shows whatever photos are in the folders.
