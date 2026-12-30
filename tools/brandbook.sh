#!/bin/bash
# Buduje identyfikacja.html i identyfikacja.png. Uruchamiać z katalogu repo.
set -e
CH="${CHROME:-/Applications/Google Chrome.app/Contents/MacOS/Google Chrome}"
uv run tools/brandbook.py
f="file://$PWD/identyfikacja.html"
h=$("$CH" --headless=new --disable-gpu --user-data-dir=/tmp/kiwajmy-brand-chrome --window-size=1800,1200 --virtual-time-budget=4000 --dump-dom "$f" 2>/dev/null | grep -oE 'data-h="[0-9]+"' | grep -oE '[0-9]+' | head -1)
"$CH" --headless=new --disable-gpu --hide-scrollbars --force-device-scale-factor=1 --user-data-dir=/tmp/kiwajmy-brand-chrome \
  --virtual-time-budget=4000 --run-all-compositor-stages-before-draw --window-size="1800,$h" --screenshot="$PWD/identyfikacja.png" "$f" >/dev/null 2>&1
echo "identyfikacja.png 1800x$h"
