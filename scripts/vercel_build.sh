#!/bin/bash
# Vercel build step: bundle the one system library the rasterio wheel expects
# but the function runtime lacks, then build the front end.
set -euo pipefail
mkdir -p vendor-libs
expat="$(find /usr/lib64 /lib64 /usr/lib /lib -name 'libexpat.so.1' 2>/dev/null | head -1)"
if [ -n "$expat" ]; then
  cp -L "$expat" vendor-libs/libexpat.so.1
  echo "Bundled $expat"
else
  echo "warning: libexpat.so.1 not found on the build image" >&2
fi
cd frontend
npm ci
npm run build
