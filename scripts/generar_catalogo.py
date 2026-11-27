#!/usr/bin/env python3
"""Regenera en index.html el bloque de tarjetas de categorías a partir de
data/catalogo.json. HTML estático (mejor SEO y LCP), sin JS en el navegador y
sin paso de build en Netlify: se corre a mano y se hace commit del resultado.

Uso:  python3 scripts/generar_catalogo.py          # reescribe index.html
      python3 scripts/generar_catalogo.py --check  # falla si index.html está desfasado
Rechaza cualquier categoría con campos de precio."""
import html
import json
import re
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
INICIO = "<!-- catalogo:inicio (generado por scripts/generar_catalogo.py; edita data/catalogo.json) -->"
FIN = "<!-- catalogo:fin -->"
PROHIBIDOS = {"precio", "price", "precio_mxn", "costo", "sku"}


def bloque(datos):
    cats = [c for c in datos["categorias"] if c.get("visible", True)]
    cats.sort(key=lambda c: c.get("orden", 0))
    lineas = ['      <ul class="cats">']
    for i, c in enumerate(cats, 1):
        malos = PROHIBIDOS & {k.lower() for k in c}
        if malos:
            sys.exit(f"ERROR: la categoría {c.get('id')} tiene campos no permitidos: {sorted(malos)}")
        n, t, d = f"{i:02d}", html.escape(c["nombre"], quote=False), html.escape(c.get("descripcion", ""), quote=False)
        lineas.append(
            f'        <li class="cat"><span class="cat__n" aria-hidden="true">{n}</span>'
            f'<h3 class="cat__t">{t}</h3><p class="cat__d">{d}</p></li>'
        )
    lineas.append("      </ul>")
    return "\n".join(lineas)


def main():
    datos = json.loads((RAIZ / "data" / "catalogo.json").read_text(encoding="utf-8"))
    ruta = RAIZ / "index.html"
    texto = ruta.read_text(encoding="utf-8")
    patron = re.compile(re.escape(INICIO) + r".*?" + re.escape(FIN), re.S)
    if not patron.search(texto):
        sys.exit("ERROR: no encontré los marcadores catalogo:inicio / catalogo:fin en index.html")
    nuevo = patron.sub(lambda _: f"{INICIO}\n{bloque(datos)}\n      {FIN}", texto)
    if "--check" in sys.argv:
        if nuevo != texto:
            sys.exit("index.html está desfasado respecto a data/catalogo.json: corre scripts/generar_catalogo.py")
        print("OK: index.html coincide con data/catalogo.json")
        return
    if nuevo != texto:
        ruta.write_text(nuevo, encoding="utf-8")
        print("index.html actualizado")
    else:
        print("sin cambios")


if __name__ == "__main__":
    main()
