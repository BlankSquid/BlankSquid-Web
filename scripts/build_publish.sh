#!/usr/bin/env bash
# Arma .netlify-publish/ con SOLO los archivos del sitio (sin README, docs, scripts, data ni capturas).
# Lo usan Netlify (netlify.toml) y scripts/preview.sh. No tiene dependencias.
set -euo pipefail

ROOT="$(cd "$(dirname "$0")/.." && pwd)"
cd "$ROOT"

PUBLISH="$ROOT/.netlify-publish"
rm -rf "$PUBLISH"
mkdir -p "$PUBLISH"
cp -a "$ROOT/index.html" "$ROOT/404.html" "$ROOT/robots.txt" "$ROOT/og-image.png" \
      "$ROOT/favicon-32.png" "$ROOT/apple-touch-icon.png" "$ROOT/icon-512.png" "$PUBLISH/"
cp -a "$ROOT/css" "$ROOT/js" "$ROOT/img" "$ROOT/fonts" "$ROOT/categoria" "$ROOT/producto" "$ROOT/cotizacion" "$ROOT/blink" "$PUBLISH/"
echo "Listo: $PUBLISH"
