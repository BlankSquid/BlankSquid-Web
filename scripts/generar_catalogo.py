#!/usr/bin/env python3
"""Regenera en index.html el bloque de tarjetas de categorías a partir de
data/catalogo.json. HTML estático (mejor SEO y LCP), sin JS en el navegador y
sin paso de build en Netlify: se corre a mano y se hace commit del resultado.

Uso:  python3 scripts/generar_catalogo.py          # reescribe index.html
      python3 scripts/generar_catalogo.py --check  # falla si index.html está desfasado
Rechaza cualquier categoría con campos de precio o SKU.
Los íconos se leen de img/iconos/ (campo «icono») y se incrustan inline,
con aria-hidden="true" y focusable="false" (el nombre ya va en el <h3>)."""
import html
import json
import re
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
ICONOS = RAIZ / "img" / "iconos"
INICIO = "<!-- catalogo:inicio (generado por scripts/generar_catalogo.py; edita data/catalogo.json) -->"
FIN = "<!-- catalogo:fin -->"
PROHIBIDOS = {"precio", "price", "precio_mxn", "costo", "sku"}
SVG_PELIGROSO = re.compile(
    r"<script|javascript:|xlink:href|<foreignObject|\bon[a-z]+\s*=",
    re.I,
)
NOMBRE_ICONO = re.compile(r"^[a-z0-9][a-z0-9-]*\.svg$")


def svg_inline(nombre: str, cat_id: str) -> str:
    if not NOMBRE_ICONO.fullmatch(nombre):
        sys.exit(f"ERROR: la categoría {cat_id} tiene un 'icono' inválido: {nombre!r}")
    ruta = (ICONOS / nombre).resolve()
    if not ruta.is_relative_to(ICONOS.resolve()) or not ruta.is_file():
        sys.exit(f"ERROR: no encuentro el SVG de {cat_id}: img/iconos/{nombre}")
    bruto = ruta.read_text(encoding="utf-8").strip()
    if SVG_PELIGROSO.search(bruto):
        sys.exit(f"ERROR: el SVG img/iconos/{nombre} tiene contenido no permitido")
    if not bruto.startswith("<svg") or "</svg>" not in bruto:
        sys.exit(f"ERROR: img/iconos/{nombre} no parece un SVG")
    # Evita duplicar atributos si el archivo ya los trae.
    bruto = re.sub(r'\s(class|aria-hidden|focusable)="[^"]*"', "", bruto, count=3)
    sustituido, n = re.subn(
        r"<svg\b",
        '<svg class="cat__svg" aria-hidden="true" focusable="false"',
        bruto,
        count=1,
    )
    if n != 1:
        sys.exit(f"ERROR: no pude etiquetar el SVG de {cat_id}")
    return sustituido


def bloque(datos):
    cats = [c for c in datos["categorias"] if c.get("visible", True)]
    cats.sort(key=lambda c: c.get("orden", 0))
    lineas = ['      <ul class="cats">']
    for c in cats:
        malos = PROHIBIDOS & {k.lower() for k in c}
        if malos:
            sys.exit(f"ERROR: la categoría {c.get('id')} tiene campos no permitidos: {sorted(malos)}")
        cid = c.get("id") or ""
        if not c.get("icono"):
            sys.exit(f"ERROR: la categoría {cid} no tiene campo 'icono'")
        svg = svg_inline(c["icono"], cid)
        t = html.escape(c["nombre"], quote=False)
        d = html.escape(c.get("descripcion", ""), quote=False)
        eid = html.escape(cid, quote=True)
        lineas.append(
            f'        <li class="cat" data-id="{eid}"><div class="cat__head">'
            f'<span class="cat__icon">{svg}</span>'
            f'<h3 class="cat__t">{t}</h3></div>'
            f'<p class="cat__d">{d}</p></li>'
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
