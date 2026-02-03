# Quick Deploy Guide

## Fastest Way: Netlify (5 minutes)

### Step 1: Sign Up
1. Go to https://www.netlify.com
2. Click "Sign up" (free)
3. Sign up with email or GitHub

### Step 2: Deploy
1. On Netlify dashboard, find the drag-and-drop area
2. Drag your entire `PhotographyWebsite` folder onto it
3. Wait ~30 seconds for deployment
4. Get your live URL (e.g., `random-name-12345.netlify.app`)

### Step 3: Update SEO Files
1. Edit `sitemap.xml` - replace `https://yourdomain.com` with your Netlify URL
2. Edit `robots.txt` - replace `https://yourdomain.com` with your Netlify URL
3. Re-upload the files to Netlify (drag folder again)

### Step 4: Test
- Visit your live URL
- Test all pages
- Check images load
- Test on mobile

**Done! Your site is live.**

---

## Optional: Custom Domain

1. In Netlify dashboard → Site settings → Domain management
2. Click "Add custom domain"
3. Enter your domain (e.g., `deanbaram.com`)
4. Follow DNS instructions:
   - Add CNAME record: `www` → `your-site.netlify.app`
   - Add A record: `@` → Netlify IP (shown in instructions)
5. Wait for DNS propagation (5 minutes to 48 hours)
6. Update sitemap.xml and robots.txt with your custom domain

---

## Alternative: GitHub Pages

```bash
# 1. Initialize Git
cd /Users/dean.ba/Projects/PhotographyWebsite
git init
git add .
git commit -m "Initial commit"
git branch -M main

# 2. Create GitHub repo (on github.com)
# 3. Connect and push
git remote add origin https://github.com/YOUR_USERNAME/YOUR_REPO.git
git push -u origin main

# 4. Enable Pages
# Go to repo Settings → Pages
# Source: Deploy from branch → main → / (root)
# Save

# 5. Your site: https://YOUR_USERNAME.github.io/YOUR_REPO/
```

---

## After Deployment Checklist

- [ ] Visit live site and test all pages
- [ ] Update sitemap.xml with your actual domain
- [ ] Update robots.txt with your actual domain  
- [ ] Submit sitemap to Google Search Console
- [ ] Test on mobile device
- [ ] Share your portfolio URL!
