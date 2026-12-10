#!/bin/sh
set -eu

# API deploys upload this directory directly, including Netlify's _headers file.
mkdir dist
cp index.html _headers dist/
cp -R assets training strategic-reviews reports proposals dist/
find dist -type f -name .gitkeep -delete
