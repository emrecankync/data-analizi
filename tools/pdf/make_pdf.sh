#!/usr/bin/env bash
# MAKALE.md -> MAKALE.pdf. Proje kökünden: bash tools/pdf/make_pdf.sh
set -euo pipefail
cd "$(dirname "$0")/../.."
tmp=$(mktemp -d)
pandoc MAKALE.md -f gfm -t html5 -s --embed-resources \
  --metadata pagetitle="Boeing mi, Airbus mu? FAA SDR analizi" \
  --css tools/pdf/style.css -o "$tmp/makale.html"
node tools/pdf/make_pdf.js "$tmp/makale.html" MAKALE.pdf
rm -rf "$tmp"
echo "Yazıldı: MAKALE.pdf"
