// Dark mode toggle functionality

document.addEventListener('DOMContentLoaded', function() {
    // Check for saved theme preference or default to light mode
    const currentTheme = localStorage.getItem('theme') || 'light';
    document.documentElement.setAttribute('data-theme', currentTheme);
    
    // Get the theme toggle button
    const themeToggle = document.getElementById('theme-toggle');
    
    if (themeToggle) {
        themeToggle.addEventListener('click', function() {
            // Get current theme
            let theme = document.documentElement.getAttribute('data-theme');
            
            // Toggle theme
            if (theme === 'light') {
                theme = 'dark';
            } else {
                theme = 'light';
            }
            
            // Set new theme
            document.documentElement.setAttribute('data-theme', theme);
            
            // Save to localStorage
            localStorage.setItem('theme', theme);
        });
    }
});
