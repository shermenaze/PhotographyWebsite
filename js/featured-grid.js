document.addEventListener('DOMContentLoaded', function () {
    // Support both featured-grid (homepage) and gallery-grid (gallery pages)
    var grids = document.querySelectorAll('.featured-grid, .gallery-grid');
    if (grids.length === 0) return;

    grids.forEach(function(grid) {
        initializeGrid(grid);
    });

    function initializeGrid(grid) {
        var isFeatured = grid.classList.contains('featured-grid');
        var itemClass = isFeatured ? 'featured-item' : 'gallery-item';
        var rowClass = isFeatured ? 'featured-row' : 'gallery-row';
        
        var items = Array.from(grid.querySelectorAll('.' + itemClass));
        if (items.length === 0) return;

        // Store original aspect ratios
        var aspectRatios = [];
        items.forEach(function (item) {
            var img = item.querySelector('img');
            if (img && img.naturalWidth && img.naturalHeight) {
                aspectRatios.push(img.naturalWidth / img.naturalHeight);
            } else {
                // Default aspect ratios based on class
                if (item.classList.contains('portrait')) {
                    aspectRatios.push(2 / 3);
                } else if (item.classList.contains('wide')) {
                    aspectRatios.push(16 / 9);
                } else if (item.classList.contains('square')) {
                    aspectRatios.push(1);
                } else {
                    aspectRatios.push(3 / 2); // landscape default
                }
            }
        });

        function buildRows() {
            // Clear existing structure
            grid.innerHTML = '';
            
            // Calculate target row height based on viewport
            var containerWidth = grid.offsetWidth;
            var gap = parseFloat(getComputedStyle(document.documentElement).getPropertyValue('--spacing-unit')) * 2 || 16;
            
            // Determine optimal items per row based on container width
            var minRowHeight = 250;
            var maxRowHeight = 600;
            
            var currentRow = null;
            var currentRowItems = [];
            var currentRowRatioSum = 0;
            
            items.forEach(function (item, i) {
                var ratio = aspectRatios[i];
                var isWide = item.classList.contains('wide');
                
                // Wide items always get their own row for cinematic effect
                if (isWide) {
                    currentRow = document.createElement('div');
                    currentRow.className = rowClass;
                    grid.appendChild(currentRow);
                    currentRowItems = [i];
                    currentRowRatioSum = ratio;
                    currentRow.appendChild(item);
                    currentRow = null; // Force next item to start new row
                } else if (!currentRow) {
                    // Start new row
                    currentRow = document.createElement('div');
                    currentRow.className = rowClass;
                    grid.appendChild(currentRow);
                    currentRowItems = [i];
                    currentRowRatioSum = ratio;
                    currentRow.appendChild(item);
                } else {
                    // Calculate what height would be if we add this item
                    var newRatioSum = currentRowRatioSum + ratio;
                    var availableWidth = containerWidth - (gap * currentRowItems.length);
                    var newHeight = availableWidth / newRatioSum;
                    
                    // Check if adding would make row too short (too many items)
                    if (newHeight < minRowHeight && currentRowItems.length >= 2) {
                        // Start new row
                        currentRow = document.createElement('div');
                        currentRow.className = rowClass;
                        grid.appendChild(currentRow);
                        currentRowItems = [i];
                        currentRowRatioSum = ratio;
                        currentRow.appendChild(item);
                    } else {
                        // Add to current row
                        currentRowItems.push(i);
                        currentRowRatioSum = newRatioSum;
                        currentRow.appendChild(item);
                    }
                }
            });
            
            // Now calculate heights for each row
            var rows = grid.querySelectorAll('.' + rowClass);
            rows.forEach(function (row, rowIndex) {
                var rowItems = Array.from(row.querySelectorAll('.' + itemClass));
                if (rowItems.length === 0) return;
                
                // Get indices and aspect ratios for items in this row
                var indices = rowItems.map(function (item) {
                    return items.indexOf(item);
                });
                var ratios = indices.map(function (i) {
                    return aspectRatios[i];
                });
                
                // Calculate optimal height: row width / sum of aspect ratios
                var rowWidth = row.offsetWidth;
                var rowGap = parseFloat(getComputedStyle(row).gap) || gap;
                var availableWidth = rowWidth - (rowGap * (rowItems.length - 1));
                var sumOfRatios = ratios.reduce(function (sum, r) { return sum + r; }, 0);
                var height = availableWidth / sumOfRatios;
                
                // Cap height for last row if it has few items (prevent oversized images)
                // Exception: don't cap items with "wide" class - let them be cinematic
                var isLastRow = rowIndex === rows.length - 1;
                var hasWideItem = rowItems.some(function(item) { return item.classList.contains('wide'); });
                if (isLastRow && rowItems.length === 1 && height > maxRowHeight && !hasWideItem) {
                    height = maxRowHeight;
                }
                
                // Set height on all items in this row
                rowItems.forEach(function (item, idx) {
                    var width = height * ratios[idx];
                    item.style.height = Math.ceil(height) + 'px';
                    item.style.flex = '0 0 ' + Math.ceil(width) + 'px';
                });
            });
        }

        // Wait for all images to load
        var imagesToLoad = items.map(function (item) {
            return item.querySelector('img');
        }).filter(function (img) {
            return img && !img.complete;
        });

        if (imagesToLoad.length > 0) {
            var loadedCount = 0;
            imagesToLoad.forEach(function (img) {
                img.addEventListener('load', function () {
                    loadedCount++;
                    if (loadedCount === imagesToLoad.length) {
                        // Update aspect ratios after load
                        items.forEach(function (item, i) {
                            var imgEl = item.querySelector('img');
                            if (imgEl && imgEl.naturalWidth && imgEl.naturalHeight) {
                                aspectRatios[i] = imgEl.naturalWidth / imgEl.naturalHeight;
                            }
                        });
                        buildRows();
                    }
                });
                // Handle error case
                img.addEventListener('error', function() {
                    loadedCount++;
                    if (loadedCount === imagesToLoad.length) {
                        buildRows();
                    }
                });
            });
            // Also build rows immediately for initial layout, then update after images load
            buildRows();
        } else {
            buildRows();
        }

        // Responsive resize handler - updates during resize
        var resizeTimeout;
        var isResizing = false;
        
        window.addEventListener('resize', function () {
            if (!isResizing) {
                isResizing = true;
                requestAnimationFrame(function() {
                    buildRows();
                    isResizing = false;
                });
            }
            
            // Also debounce for final adjustment
            clearTimeout(resizeTimeout);
            resizeTimeout = setTimeout(function () {
                requestAnimationFrame(buildRows);
            }, 100);
        });
    }
});
