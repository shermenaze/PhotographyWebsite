# Easy Photo Updates

## How to Add Photos to Your Website

No more renaming! No more manual HTML editing! Just drop and run.

### Step 1: Add Your Photos

Drop your photos (with ANY filename) into:
- `images/hero/` - for the main hero image at the top (first image used)
- `images/featured/` - for homepage Featured Work section
- `images/people/` - for people photography gallery
- `images/street/` - for street photography gallery
- `images/weddings/` - for wedding photography gallery

**Any image format works:** `.jpg`, `.JPG`, `.jpeg`, `.png`, etc.

### Step 2: Run the Script

The script will **automatically optimize** any image that needs it (over 500KB or over 2000px). Originals are backed up to `images/originals_backup/`.

**Option A: Double-Click (Easiest!)**
1. Open Finder
2. Navigate to your PhotographyWebsite folder
3. Double-click `Update Website.command`
4. Done!

**Option B: Terminal Shortcut**
```bash
cd /Users/dean.ba/Projects/PhotographyWebsite
./update.sh
```

**Option C: Full Command**
```bash
cd /Users/dean.ba/Projects/PhotographyWebsite
python3 update_galleries.py
```

### Step 3: Done!

That's it! Your website now shows all images from those folders.

## What Gets Updated

The script automatically updates:

✅ **Hero Image** - uses first image in `images/hero/`
✅ **Homepage Featured Work** - shows ALL images in `images/featured/`
✅ **People Gallery** - shows ALL images in `images/people/`  
✅ **Street Gallery** - shows ALL images in `images/street/`  
✅ **EVENTS Gallery** - shows ALL images in `images/weddings/`

## Quick Tips

### Fastest Workflow
1. Drag photos from Desktop → `images/street/` folder
2. Double-click `Update Website.command`
3. Done in 2 seconds!

### Examples

```bash
# Add 5 new street photos
cp ~/Desktop/street_photos/*.jpg images/street/
./update.sh

# Add wedding photos with original camera names
cp ~/Desktop/wedding_shoot/IMG_*.JPG images/weddings/
./update.sh

# Remove a photo you don't like
rm images/people/IMG_2980.JPG
./update.sh
```

## Tips

- **No renaming needed** - Keep your original filenames
- **Quality control** - Only put your best photos in the folders
- **Run anytime** - The script is safe to run multiple times
- **Remove photos** - Just delete from folder and rerun script

## Current Photo Count

Last run:
- Hero: 1 image
- Featured: 10 photos (homepage Featured Work section)
- People: 14 photos
- Street: 18 photos
- EVENTS: 13 photos

---

**That's it!** Your website automatically shows whatever photos are in the folders.
