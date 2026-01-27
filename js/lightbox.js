// Lightbox functionality for image viewing

document.addEventListener('DOMContentLoaded', function() {
    const lightbox = document.getElementById('lightbox');
    const lightboxImage = document.getElementById('lightbox-image');
    const lightboxCaption = document.getElementById('lightbox-caption');
    const closeBtn = document.querySelector('.lightbox-close');
    const prevBtn = document.querySelector('.lightbox-prev');
    const nextBtn = document.querySelector('.lightbox-next');
    
    let currentImages = [];
    let currentIndex = 0;
    
    // Gather all gallery and featured items
    const galleryItems = Array.from(document.querySelectorAll('.gallery-item, .featured-item'));
    
    // Build images array from gallery items
    galleryItems.forEach((item, index) => {
        const imageUrl = item.dataset.image;
        const caption = item.dataset.caption || '';
        
        if (imageUrl) {
            currentImages.push({
                url: imageUrl,
                caption: caption
            });
            
            // Add click event to open lightbox
            item.addEventListener('click', function() {
                openLightbox(index);
            });
        }
    });
    
    // Open lightbox
    function openLightbox(index) {
        currentIndex = index;
        updateLightboxImage();
        lightbox.classList.add('active');
        document.body.style.overflow = 'hidden'; // Prevent scrolling
    }
    
    // Close lightbox
    function closeLightbox() {
        lightbox.classList.remove('active');
        document.body.style.overflow = ''; // Re-enable scrolling
    }
    
    // Update lightbox image
    function updateLightboxImage() {
        if (currentImages.length === 0) return;
        
        const currentImage = currentImages[currentIndex];
        lightboxImage.src = currentImage.url;
        lightboxImage.alt = currentImage.caption;
        lightboxCaption.textContent = currentImage.caption;
        
        // Update button visibility
        if (currentImages.length <= 1) {
            prevBtn.style.display = 'none';
            nextBtn.style.display = 'none';
        } else {
            prevBtn.style.display = 'block';
            nextBtn.style.display = 'block';
        }
    }
    
    // Show previous image
    function showPrevImage() {
        currentIndex = (currentIndex - 1 + currentImages.length) % currentImages.length;
        updateLightboxImage();
    }
    
    // Show next image
    function showNextImage() {
        currentIndex = (currentIndex + 1) % currentImages.length;
        updateLightboxImage();
    }
    
    // Event listeners
    if (closeBtn) {
        closeBtn.addEventListener('click', closeLightbox);
    }
    
    if (prevBtn) {
        prevBtn.addEventListener('click', function(e) {
            e.stopPropagation();
            showPrevImage();
        });
    }
    
    if (nextBtn) {
        nextBtn.addEventListener('click', function(e) {
            e.stopPropagation();
            showNextImage();
        });
    }
    
    // Close lightbox when clicking outside the image
    if (lightbox) {
        lightbox.addEventListener('click', function(e) {
            if (e.target === lightbox) {
                closeLightbox();
            }
        });
    }
    
    // Keyboard navigation
    document.addEventListener('keydown', function(e) {
        if (!lightbox.classList.contains('active')) return;
        
        switch(e.key) {
            case 'Escape':
                closeLightbox();
                break;
            case 'ArrowLeft':
                showPrevImage();
                break;
            case 'ArrowRight':
                showNextImage();
                break;
        }
    });
    
    // Touch support for mobile swipe
    let touchStartX = 0;
    let touchEndX = 0;
    
    if (lightbox) {
        lightbox.addEventListener('touchstart', function(e) {
            touchStartX = e.changedTouches[0].screenX;
        }, { passive: true });
        
        lightbox.addEventListener('touchend', function(e) {
            touchEndX = e.changedTouches[0].screenX;
            handleSwipe();
        }, { passive: true });
    }
    
    function handleSwipe() {
        const swipeThreshold = 50;
        const diff = touchStartX - touchEndX;
        
        if (Math.abs(diff) > swipeThreshold) {
            if (diff > 0) {
                // Swiped left - show next
                showNextImage();
            } else {
                // Swiped right - show previous
                showPrevImage();
            }
        }
    }
    
    // Preload adjacent images for better performance
    function preloadAdjacentImages() {
        if (currentImages.length <= 1) return;
        
        const prevIndex = (currentIndex - 1 + currentImages.length) % currentImages.length;
        const nextIndex = (currentIndex + 1) % currentImages.length;
        
        const preloadPrev = new Image();
        preloadPrev.src = currentImages[prevIndex].url;
        
        const preloadNext = new Image();
        preloadNext.src = currentImages[nextIndex].url;
    }
    
    // Preload when lightbox is opened
    lightbox.addEventListener('transitionend', function() {
        if (lightbox.classList.contains('active')) {
            preloadAdjacentImages();
        }
    });
});
