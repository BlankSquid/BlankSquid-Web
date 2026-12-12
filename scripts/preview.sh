#!/usr/bin/env bash
# Sube un BORRADOR a Netlify (0 créditos). Nunca producción.
# No ejecutar este script sin el sí explícito de Diego.
set -euo pipefail

ROOT="$(cd "$(dirname "$0")/.." && pwd)"
cd "$ROOT"

for arg in "$@"; do
  case "$arg" in
    --prod|-p|--prod-if-unlocked)
      echo "ERROR: scripts/preview.sh no permite --prod, -p ni --prod-if-unlocked." >&2
      echo "Solo se suben borradores (draft). La producción necesita un sí aparte de Diego." >&2
      exit 1
      ;;
  esac
done

if ! command -v netlify >/dev/null 2>&1; then
  echo "ERROR: no está instalada la CLI de Netlify." >&2
  exit 1
fi

if [[ ! -f "$ROOT/.netlify/state.json" ]]; then
  echo "ERROR: no hay un sitio de Netlify ligado a esta carpeta." >&2
  echo "Crear o ligar el sitio (netlify init / sites:create / link) necesita el sí explícito de Diego." >&2
  echo "No se ejecutó ningún deploy." >&2
  exit 1
fi

# El HTML de categorías debe coincidir con data/catalogo.json.
python3 "$ROOT/scripts/generar_catalogo.py" --check

PUBLISH="$ROOT/.netlify-publish"
rm -rf "$PUBLISH"
mkdir -p "$PUBLISH"
# Solo lo que debe verse en el preview (incluye categoria/, producto/ y blink/); nada de docs, scripts, capturas ni .git.
cp -a "$ROOT/index.html" "$ROOT/404.html" "$ROOT/robots.txt" "$ROOT/og-image.png" \
      "$ROOT/favicon-32.png" "$ROOT/apple-touch-icon.png" "$ROOT/icon-512.png" "$PUBLISH/"
cp -a "$ROOT/css" "$ROOT/js" "$ROOT/img" "$ROOT/fonts" "$ROOT/categoria" "$ROOT/producto" "$ROOT/blink" "$PUBLISH/"

echo "Subiendo borrador (sin --prod) desde $PUBLISH"
# shellcheck disable=SC2068
netlify deploy --dir="$PUBLISH" "$@"
