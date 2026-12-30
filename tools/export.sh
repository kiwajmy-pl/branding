#!/bin/bash
# Renders every page listed in build/export.tsv to PNG with headless Chrome (own profile dir). Run from the repo root.
CH="/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
while IFS=$'\t' read -r page out w h; do
  [ -z "$page" ] && continue
  mkdir -p "$(dirname "$PWD/$out")"
  "$CH" --headless=new --disable-gpu --hide-scrollbars --force-device-scale-factor=1 --user-data-dir=/tmp/kiwajmy-brand-chrome \
    --default-background-color=00000000 --virtual-time-budget=3000 --run-all-compositor-stages-before-draw --window-size="$w,$h" --screenshot="$PWD/$out" "file://$PWD/$page" >/dev/null 2>&1
  [ -s "$PWD/$out" ] && echo "ok  $out ${w}x${h}" || echo "FAILED $out"
done < build/export.tsv
