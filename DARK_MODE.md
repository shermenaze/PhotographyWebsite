# Dark Mode Feature

Your website now includes a dark mode toggle!

## How to Use

Look for the **moon/sun icon** in the top navigation bar (far right):
- 🌙 **Moon icon** = Light mode is active (click to switch to dark mode)
- ☀️ **Sun icon** = Dark mode is active (click to switch to light mode)

## Features

✅ **Persistent**: Your preference is saved in the browser  
✅ **Smooth transitions**: Elegant color transitions when switching  
✅ **Full coverage**: All pages support dark mode  
✅ **Automatic**: Remembers your preference across sessions  

## Dark Mode Colors

**Light Mode (Default):**
- Background: Off-white (#FAFAFA)
- Text: Charcoal (#2C2C2C)
- Cards: White (#FFFFFF)

**Dark Mode:**
- Background: Dark gray (#1a1a1a)
- Text: Light gray (#E5E5E5)
- Cards: Charcoal (#252525)

## Customization

To adjust dark mode colors, edit `css/main.css` around line 14:

```css
[data-theme="dark"] {
    --bg-primary: #1a1a1a;      /* Main background */
    --bg-secondary: #252525;     /* Card/section background */
    --text-primary: #E5E5E5;     /* Main text */
    --text-secondary: #B0B0B0;   /* Secondary text */
    --border-color: #404040;     /* Borders */
}
```

## How It Works

1. **CSS Variables**: Uses CSS custom properties for easy theme switching
2. **JavaScript**: `js/theme.js` handles the toggle functionality
3. **localStorage**: Saves preference in browser storage
4. **HTML Attribute**: Uses `data-theme` attribute on `<html>` element

## Browser Compatibility

Works on all modern browsers:
- Chrome/Edge (latest)
- Firefox (latest)
- Safari (latest)
- Mobile browsers

## Accessibility

- ✅ Proper ARIA labels on toggle button
- ✅ Keyboard accessible
- ✅ Clear visual indicators (moon/sun icons)
- ✅ Sufficient color contrast in both modes

## Testing

1. Click the moon/sun icon to toggle
2. Refresh the page - your preference should persist
3. Navigate to different pages - theme remains consistent
4. Open in different browser - each browser saves its own preference

Enjoy your new dark mode! 🌙
