#!/usr/bin/env bash
# Publish the generated site and its shared assets only.
set -euo pipefail
cd "$(dirname "$0")/.."
mkdir dist
mkdir -p dist/{assets/cards,assets/glyphs,oxide}
cp index.html design-system.html favicon.svg dist/
cp assets/*.svg dist/assets/
cp assets/cards/*.svg dist/assets/cards/
cp assets/glyphs/*.svg dist/assets/glyphs/
cp oxide/*.css oxide/products.json dist/oxide/
printf '/ /index.html 200\n' > dist/_redirects
