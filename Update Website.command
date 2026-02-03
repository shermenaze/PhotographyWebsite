#!/bin/bash
# Double-click this file to update your website photos!

cd "$(dirname "$0")"
echo "🔄 Updating your photography website..."
echo ""
python3 update_galleries.py
echo ""
echo "✅ Done! Press any key to close..."
read -n 1 -s
