#!/usr/bin/env bash
# يثبّت خط Cairo (عربي + لاتيني) محلياً. شغّله مرة وحدة داخل مجلد engine.
set -e
npm install --silent
mkdir -p fonts
for w in 300 800; do
  cp node_modules/@fontsource/cairo/files/cairo-arabic-$w-normal.woff2 fonts/
  cp node_modules/@fontsource/cairo/files/cairo-latin-$w-normal.woff2 fonts/
done
echo "fonts ready"
