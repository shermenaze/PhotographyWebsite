# Photography Portfolio Website

A modern, minimalist photography portfolio website featuring clean design, responsive layout, and elegant image galleries.

## Features

- **Clean Minimalist Design** - Focuses attention on your photography with generous whitespace and monochromatic styling
- **Responsive Layout** - Works seamlessly on desktop, tablet, and mobile devices
- **Image Galleries** - Three separate galleries (People, Street, Weddings) with grid layouts
- **Lightbox Viewer** - Full-screen image viewing with keyboard and touch navigation
- **Featured Work Section** - Showcase your best work on the homepage
- **Contact Page** - Professional contact information display
- **About Page** - Tell your story and share your approach

## Technology Stack

- **HTML5** - Semantic markup for accessibility
- **CSS3** - Modern styling with Grid, Flexbox, and custom properties
- **Vanilla JavaScript** - No frameworks needed, lightweight and fast
- **Google Fonts** - Inter font family for professional typography

## Getting Started

### Prerequisites

- A modern web browser (Chrome, Firefox, Safari, Edge)
- Python 3 (for local development server) - already installed on macOS

### Local Development

1. **Navigate to the project directory:**
   ```bash
   cd /Users/dean.ba/Projects/PhotographyWebsite
   ```

2. **Start a local web server:**
   ```bash
   python3 -m http.server 8000
   ```
   
   Or if you have Python 2:
   ```bash
   python -m SimpleHTTPServer 8000
   ```

3. **Open your browser and visit:**
   ```
   http://localhost:8000
   ```

4. **To stop the server:**
   Press `Ctrl+C` in the terminal

### Adding Your Images

1. **Prepare your images:**
   - Export at recommended sizes (see Image Guidelines below)
   - Optimize for web to reduce file size
   - Use descriptive filenames

2. **Place images in appropriate folders:**
   ```
   images/
   ├── hero/          (Homepage hero image)
   ├── featured/      (6 featured images for homepage)
   ├── people/        (12+ images for People gallery)
   ├── street/        (12+ images for Street gallery)
   ├── weddings/      (12+ images for Weddings gallery)
   └── about-photo.jpg (Your portrait for About page)
   ```

3. **Update filenames in HTML if needed:**
   - Open the HTML files in a text editor
   - Update image paths to match your filenames
   - Or simply name your images to match the existing references

### Image Guidelines

#### Recommended Sizes
- **Hero images**: 1920x1080px or larger (landscape)
- **Featured work**: 800x600px (approximately, maintain aspect ratio)
- **Gallery images**: 800-1200px on longest side
- **Full-resolution**: 2000px on longest side for lightbox

#### Format & Optimization
- **Format**: JPEG or WebP
- **Quality**: 80-85% compression
- **Tools**: Use ImageOptim (Mac), TinyPNG, or Squoosh to optimize

#### Naming Convention
- Use lowercase with hyphens: `hero-1.jpg`, `wedding-ceremony.jpg`
- Be descriptive but concise

### Customizing Content

#### Update Your Name
Replace "YOUR NAME" in all HTML files:
- Header logo
- Page titles
- Footer

#### Update Contact Information
Edit `contact.html`:
- Email address
- Social media links
- Location information

#### Update About Page
Edit `about.html`:
- Replace placeholder text with your story
- Add your photography philosophy
- Update experience section

#### Update Meta Information
In each HTML file's `<head>` section:
- Update `<title>` tags
- Update `<meta name="description">` content

## Project Structure

```
PhotographyWebsite/
├── index.html              # Homepage
├── about.html              # About page
├── contact.html            # Contact page
├── galleries/
│   ├── people.html         # People photography gallery
│   ├── street.html         # Street photography gallery
│   └── weddings.html       # Wedding photography gallery
├── css/
│   ├── main.css            # Main styles
│   └── gallery.css         # Gallery-specific styles
├── js/
│   ├── navigation.js       # Navigation & menu functionality
│   └── lightbox.js         # Image lightbox viewer
├── images/                 # All photography images
│   ├── hero/
│   ├── featured/
│   ├── people/
│   ├── street/
│   └── weddings/
└── README.md               # This file
```

## Features Explanation

### Navigation
- Fixed header that stays visible while scrolling
- Mobile-responsive hamburger menu for small screens
- Active page indication
- Smooth scrolling for anchor links

### Lightbox
- Click any image to view full-screen
- Navigate with:
  - Arrow keys (← →)
  - Navigation buttons
  - Swipe gestures on touch devices
  - ESC key to close
- Automatic image preloading for smooth transitions

### Responsive Design
- Mobile-first approach
- Breakpoints at 768px and 1200px
- Touch-friendly buttons and interactions
- Optimized images for different screen sizes

## Browser Support

- Chrome (latest)
- Firefox (latest)
- Safari (latest)
- Edge (latest)
- Mobile browsers (iOS Safari, Chrome Mobile)

## Deployment Options

### Option 1: Netlify (Recommended - Free)
1. Create account at https://www.netlify.com
2. Drag and drop your project folder
3. Get instant HTTPS and custom domain support

### Option 2: GitHub Pages (Free)
1. Create a GitHub repository
2. Push your code
3. Enable GitHub Pages in repository settings

### Option 3: Vercel (Free)
1. Create account at https://vercel.com
2. Import your project
3. Automatic deployments on updates

### Option 4: Traditional Web Hosting
1. Upload files via FTP to your web host
2. Ensure all files maintain their directory structure

## Performance Tips

1. **Optimize Images**: Use tools like ImageOptim or TinyPNG
2. **Use WebP Format**: For better compression with quality
3. **Lazy Loading**: Already implemented for gallery images
4. **Minimize HTTP Requests**: All CSS and JS are concatenated
5. **Enable Caching**: Configure on your web server

## Customization Tips

### Changing Colors
Edit `css/main.css` and modify the CSS variables in `:root`:
```css
:root {
    --white: #FFFFFF;
    --off-white: #FAFAFA;
    --charcoal: #2C2C2C;
    --gray: #555555;
    --light-gray: #E5E5E5;
}
```

### Changing Fonts
Replace the Google Fonts link in HTML `<head>` sections and update `font-family` in `css/main.css`.

### Adding More Galleries
1. Duplicate a gallery HTML file
2. Create new image folder
3. Update navigation in all HTML files
4. Update homepage categories section

### Changing Layout
- Modify grid columns in `.gallery-grid` (CSS)
- Adjust spacing using `--spacing-unit` multiples
- Change aspect ratios in `.gallery-item` or `.featured-item`

## Troubleshooting

### Images Not Showing
- Check file paths are correct
- Ensure image files are in the right folders
- Verify file extensions match (case-sensitive on some servers)

### Local Server Not Starting
- Ensure Python is installed: `python3 --version`
- Try a different port: `python3 -m http.server 8080`
- Check if port 8000 is already in use

### Mobile Menu Not Working
- Clear browser cache
- Check JavaScript console for errors
- Ensure JavaScript files are loading correctly

### Lightbox Not Opening
- Ensure `data-image` attributes are set correctly
- Check JavaScript console for errors
- Verify image paths are correct

## Security Notes

This is a static website with no backend, which makes it inherently secure. However:
- Never commit sensitive information to version control
- If adding forms later, use proper validation and sanitization
- Use HTTPS when deploying (most modern hosts provide this free)

## License

This project template is free to use for your personal or commercial photography portfolio.

## Support

For questions or issues with the code structure, review the inline comments in the HTML, CSS, and JavaScript files.

## Next Steps

1. Add your images to the image folders
2. Customize the text content (name, about, contact)
3. Test locally to ensure everything works
4. Deploy to your chosen hosting platform
5. Share your portfolio with the world!

Enjoy showcasing your photography!
