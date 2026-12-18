#!/usr/bin/env bash
# Usage: ./set-domain.sh https://www.districtgym.ae
# Replaces the placeholder domain in index.html, sitemap.xml and robots.txt.
set -e
[ -z "$1" ] && { echo "Usage: ./set-domain.sh https://your-domain.com"; exit 1; }
NEW="${1%/}"
for f in index.html sitemap.xml robots.txt; do
  sed -i.bak "s#https://YOUR-DOMAIN.com#$NEW#g" "$f" && rm -f "$f.bak"
done
echo "Done. Domain set to $NEW"
