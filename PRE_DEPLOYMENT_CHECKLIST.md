# Pre-Deployment Checklist

Use this checklist before deploying your website to ensure everything is ready.

## Content Review

- [x] Updated all "YOUR NAME" placeholders to "Dean Baram"
- [x] Updated footer copyright text
- [ ] Review About page content - customize with your personal story
- [ ] Update Contact page with your actual:
  - [ ] Email address
  - [ ] Social media links (Instagram, Twitter, Facebook)
  - [ ] Location information
- [x] Updated meta descriptions for SEO
- [x] Updated page titles

## Image Optimization

- [ ] Optimize all images for web (reduce file size while maintaining quality)
  - Use tools: ImageOptim (Mac), TinyPNG, or Squoosh
  - Target: 80-85% quality for JPEGs
  - Consider converting to WebP format for better compression
- [ ] Verify all images load correctly
- [ ] Check image alt text for accessibility

## Testing

- [ ] Test locally using `python3 -m http.server 8000`
- [ ] Test on multiple browsers:
  - [ ] Chrome
  - [ ] Firefox
  - [ ] Safari
  - [ ] Edge
- [ ] Test responsive design on mobile devices
- [ ] Verify all navigation links work
- [ ] Test lightbox functionality (click images, keyboard navigation)
- [ ] Check dark mode toggle
- [ ] Verify all gallery pages display correctly
- [ ] Test mobile menu functionality

## Code Cleanup

- [ ] Remove any test/placeholder content
- [ ] Check browser console for errors (F12 → Console tab)
- [ ] Verify no broken image paths (check Network tab)
- [ ] Ensure all external resources load correctly (fonts, etc.)

## SEO Files

- [x] Created sitemap.xml (remember to update domain after deployment)
- [x] Created robots.txt (remember to update domain after deployment)

## Deployment Files

- [x] Created netlify.toml for Netlify deployment
- [x] Created DEPLOYMENT.md guide

## Final Steps Before Deploying

1. **Update sitemap.xml**: Replace `https://yourdomain.com` with your actual domain
2. **Update robots.txt**: Replace `https://yourdomain.com` with your actual domain
3. **Review contact.html**: Add your actual contact information
4. **Optimize images**: Reduce file sizes for faster loading
5. **Test everything**: Make sure site works perfectly locally

## Quick Local Test Command

```bash
cd /Users/dean.ba/Projects/PhotographyWebsite
python3 -m http.server 8000
```

Then visit: http://localhost:8000
