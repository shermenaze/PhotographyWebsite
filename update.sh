#!/bin/bash
# Quick update script for your photography website
# Just run: ./update.sh

cd "$(dirname "$0")"
python3 update_galleries.py
