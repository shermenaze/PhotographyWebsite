# Quick Start Guide

## View Your Website Locally

Your website is currently running! Open your browser and visit:

**http://localhost:8000**

## Stop the Server

When you're done viewing, press `Ctrl+C` in the terminal to stop the server.

## Start the Server Again

```bash
cd /Users/dean.ba/Projects/PhotographyWebsite
python3 -m http.server 8000
```

## Customize Your Website

### 1. Update Your Name
Search and replace "YOUR NAME" in all HTML files with your actual name.

**Files to update:**
- `index.html`
- `about.html`
- `contact.html`
- `galleries/people.html`
- `galleries/street.html`
- `galleries/weddings.html`

### 2. Add Your Contact Information
Edit `contact.html`:
- Line with `your.email@example.com` → Replace with your email
- Lines with social media links → Update with your profiles
- Location section → Add your city/country

### 3. Write Your About Page
Edit `about.html`:
- Replace "[Your Name]" with your name
- Update all placeholder text with your story
- Describe your photography style and approach
- Add your experience and background

### 4. Replace Placeholder Images

I've created placeholder SVG images to get you started. I can see you've already added some photos (IMG_*.JPG files).

**To use your photos:**
1. Export your best images at 800-1200px on the longest side
2. Name them descriptively (e.g., `portrait-sunset.jpg`, `wedding-ceremony.jpg`)
3. Replace the placeholder images in each folder
4. Or keep the naming scheme (featured-1.jpg, people-1.jpg, etc.)

**Your current photos:**
- `images/featured/IMG_2982.JPG`
- `images/hero/IMG_2984.JPG`
- `images/people/IMG_2980.JPG`, `IMG_2995.JPG`
- `images/street/IMG_2981.JPG`, `IMG_2998.JPG`
- `images/weddings/IMG_3005.JPG`

### 5. Optimize Your Images

Before adding more photos:
1. Resize to web-friendly dimensions (max 2000px)
2. Compress to 80-85% quality
3. Use tools like:
   - **ImageOptim** (Mac app - free)
   - **TinyPNG** (website)
   - **Squoosh** (Google's web tool)

## Project Structure

```
Your Website/
├── index.html          ← Homepage
├── about.html          ← About page (edit your story here)
├── contact.html        ← Contact info (edit your details here)
├── galleries/
│   ├── people.html     ← People photography
│   ├── street.html     ← Street photography
│   └── weddings.html   ← Wedding photography
├── css/                ← Styling (colors, fonts, layout)
├── js/                 ← Interactive features
└── images/             ← Your photography goes here
    ├── hero/           ← Homepage hero image
    ├── featured/       ← 6 featured images on homepage
    ├── people/         ← People gallery (12+ images)
    ├── street/         ← Street gallery (12+ images)
    └── weddings/       ← Weddings gallery (12+ images)
```

## Key Features

- **Responsive Design**: Works on phones, tablets, and desktops
- **Lightbox Viewer**: Click any image to view full-screen
  - Use arrow keys (← →) to navigate
  - Press ESC to close
  - Swipe on mobile devices
- **Mobile Menu**: Hamburger menu appears on small screens
- **Clean Design**: Minimalist style keeps focus on your photos

## Customization Tips

### Change Colors
Edit `css/main.css` around line 19:
```css
:root {
    --white: #FFFFFF;
    --off-white: #FAFAFA;
    --charcoal: #2C2C2C;
    --gray: #555555;
}
```

### Change Number of Featured Images
Edit `index.html` - add or remove featured-item divs in the featured-grid section.

### Add More Gallery Pages
1. Duplicate a gallery HTML file (e.g., `galleries/people.html`)
2. Rename it (e.g., `galleries/events.html`)
3. Create new folder: `images/events/`
4. Update navigation in all HTML files
5. Add category card on homepage

## Browser Testing

Test your site in:
- Chrome/Safari/Firefox on desktop
- Mobile Safari (iPhone)
- Chrome Mobile (Android)

## Deploy Your Website

When ready to go live, you have several free options:

### Netlify (Easiest - Recommended)
1. Go to https://www.netlify.com
2. Sign up for free account
3. Drag and drop your entire project folder
4. Get instant HTTPS and custom domain support

### Vercel
1. Go to https://vercel.com
2. Import your project
3. Automatic deployments

### GitHub Pages
1. Create GitHub account
2. Create new repository
3. Upload your files
4. Enable Pages in settings

## Need Help?

- Check the detailed `README.md` for more information
- Review inline comments in HTML, CSS, and JS files
- All code is vanilla HTML/CSS/JavaScript (no frameworks)
- Similar to C# syntax, should be easy to understand!

## Next Steps

1. ✅ Server is running - view at http://localhost:8000
2. Replace "YOUR NAME" with your actual name
3. Update contact information
4. Write your about page
5. Replace placeholder images with your photos
6. Test on different devices
7. Deploy to the web!

Enjoy showcasing your photography!
