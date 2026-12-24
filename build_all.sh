#!/bin/sh
# Full rebuild of huskron.com into site/
set -e
cd "$(dirname "$0")"
mkdir -p dist
(cd data && python3 compile.py >/dev/null)
for d in $(python3 -c "import json;print(' '.join(json.load(open('products/cats.json'))))") products shop professional; do
  for l in "" es fr ar ru it tr; do rm -rf "site/$l/$d"; done
done
python3 products/shipping.py --xlsx >/dev/null
(cd i18n && python3 build.py site)
python3 tools/ship_home.py site
python3 products/build_catalog.py
python3 pages/build_pages.py
python3 tools/sitemap.py
cp site_404.html site/404.html
python3 tools/tl_pass.py
python3 tools/predeploy_check.py
