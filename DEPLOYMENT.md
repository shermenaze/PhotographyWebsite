# Deployment Guide

## Quick Deployment Steps

### Option 1: Netlify (Recommended - Easiest)

1. **Sign up** at https://www.netlify.com (free account)

2. **Deploy your site:**
   - Drag and drop your entire `PhotographyWebsite` folder onto the Netlify dashboard
   - OR connect to Git repository for automatic deployments

3. **Get your live URL:**
   - Netlify will provide a URL like `your-site-name.netlify.app`
   - Your site is live immediately!

4. **Optional - Add custom domain:**
   - Go to Site settings → Domain management
   - Add your custom domain
   - Follow DNS configuration instructions

### Option 2: Vercel

1. **Sign up** at https://vercel.com
2. Click "Add New Project"
3. Import from Git OR drag-and-drop your folder
4. Configure:
   - Framework Preset: "Other"
   - Build Command: (leave empty)
   - Output Directory: `.` (root)
5. Deploy

### Option 3: GitHub Pages

1. Create a GitHub repository
2. Push your code:
   ```bash
   git init
   git add .
   git commit -m "Initial commit"
   git branch -M main
   git remote add origin https://github.com/YOUR_USERNAME/YOUR_REPO.git
   git push -u origin main
   ```
3. Go to repository Settings → Pages
4. Source: Deploy from branch `main`
5. Folder: `/ (root)`
6. Your site will be at `https://YOUR_USERNAME.github.io/YOUR_REPO/`

## After Deployment

### 1. Update Sitemap
Edit `sitemap.xml` and replace `https://yourdomain.com` with your actual domain URL.

### 2. Update robots.txt
Edit `robots.txt` and replace `https://yourdomain.com` with your actual domain URL.

### 3. Test Your Site
- Visit your live URL
- Test all pages and navigation
- Check images load correctly
- Test on mobile devices
- Verify HTTPS is working

### 4. Submit to Search Engines
- Google Search Console: https://search.google.com/search-console
- Submit your sitemap.xml URL
- Verify site ownership

### 5. Performance Check
- Test with PageSpeed Insights: https://pagespeed.web.dev/
- Optimize images if needed
- Check Core Web Vitals

## Image Optimization

✅ **Images have been optimized for deployment!**

All images have been automatically optimized:
- **68 images optimized** across hero, featured, people, street, and events folders
- **Compressed** with quality settings optimized for web (82% JPEG quality)
- **Resized** to max 2400px for high-res displays while keeping file sizes reasonable
- **Progressive JPEG** enabled for better perceived loading performance
- **Total size**: ~21 MB (saved 1.5 MB / 7% reduction)

To re-optimize images after adding new ones, run:
```bash
python3 optimize_images.py
```

## Important Notes

- **Image Optimization**: ✅ Already optimized! Run `optimize_images.py` if you add new images
- **Backup Folder Excluded**: The `images/originals_backup/` folder (717MB) is automatically excluded from deployment via `.netlifyignore` - only optimized images are deployed
- **File Paths**: All paths are relative, so they should work on any hosting platform
- **HTTPS**: Most modern hosting platforms provide HTTPS automatically
- **Updates**: After making changes locally, redeploy to update your live site

## Troubleshooting

**Images not loading:**
- Check file paths are relative (not absolute)
- Verify case sensitivity matches
- Ensure images are uploaded

**Styles not applying:**
- Check CSS files are in correct location
- Verify file paths in HTML are correct

**JavaScript not working:**
- Check browser console for errors
- Verify JS files are uploaded
