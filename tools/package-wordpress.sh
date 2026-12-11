#!/usr/bin/env bash
# Builds "CPAU WordPress Theme.zip" and "CPAU WordPress Plugin.zip" into dist/.
set -euo pipefail
cd "$(dirname "$0")/.."
rm -rf dist/wp && mkdir -p dist/wp/theme dist/wp/plugin
cp -r wordpress/theme/cpau dist/wp/theme/cpau
cp -r site/assets dist/wp/theme/cpau/assets
cp PAGE-URLS.txt dist/wp/theme/cpau/
cp -r wordpress/plugin/cpau-site dist/wp/plugin/cpau-site
mkdir -p dist/wp/plugin/cpau-site/theme
cp -r dist/wp/theme/cpau dist/wp/plugin/cpau-site/theme/cpau
cp PAGE-URLS.txt dist/wp/plugin/cpau-site/
(cd dist/wp/theme && zip -qr "../../CPAU WordPress Theme.zip" cpau)
(cd dist/wp/plugin && zip -qr "../../CPAU WordPress Plugin.zip" cpau-site)
rm -rf dist/wp
ls -la dist
