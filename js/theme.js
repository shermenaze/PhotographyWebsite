// Dark mode toggle functionality with time-based automatic switching

document.addEventListener('DOMContentLoaded', function() {
    // Function to determine theme based on local time
    function getThemeFromTime() {
        const hour = new Date().getHours();
        // Dark mode from 6 PM (18:00) to 6 AM (06:00)
        return (hour >= 18 || hour < 6) ? 'dark' : 'light';
    }
    
    // Check if user has manually set a preference
    const savedTheme = localStorage.getItem('theme');
    const hasManualPreference = localStorage.getItem('themePreference') === 'manual';
    
    let currentTheme;
    
    if (hasManualPreference && savedTheme) {
        // Use saved manual preference
        currentTheme = savedTheme;
    } else {
        // Use time-based theme
        currentTheme = getThemeFromTime();
        // Save the time-based preference (but mark it as auto, not manual)
        localStorage.setItem('theme', currentTheme);
        localStorage.setItem('themePreference', 'auto');
    }
    
    // Apply theme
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
            
            // Save to localStorage and mark as manual preference
            localStorage.setItem('theme', theme);
            localStorage.setItem('themePreference', 'manual');
        });
    }
    
    // Check theme periodically (every hour) if using auto mode
    if (!hasManualPreference) {
        setInterval(function() {
            const autoTheme = getThemeFromTime();
            const currentAutoTheme = document.documentElement.getAttribute('data-theme');
            
            // Only update if theme changed and still in auto mode
            if (autoTheme !== currentAutoTheme && localStorage.getItem('themePreference') === 'auto') {
                document.documentElement.setAttribute('data-theme', autoTheme);
                localStorage.setItem('theme', autoTheme);
            }
        }, 3600000); // Check every hour (3600000 ms)
    }
});
