#!/usr/bin/env python3
"""Regenera en index.html el bloque de tarjetas de categorías a partir de
data/catalogo.json. HTML estático (mejor SEO y LCP), sin JS en el navegador y
sin paso de build en Netlify: se corre a mano y se hace commit del resultado.

Uso:  python3 scripts/generar_catalogo.py          # reescribe index.html
      python3 scripts/generar_catalogo.py --check  # falla si index.html está desfasado
      --con-marcas / --sin-marcas: sobreescriben "mostrar_marcas" del JSON solo en esa corrida
                                (--check también las acepta)
Rechaza cualquier categoría o producto con campos de precio o SKU, y textos con
precio ($ , «MXN» o «USD»). Las marcas sí se permiten desde el 11-dic-2026
(Diego, vía Sumi), solo como texto: rechaza «World Famous» y logos en los datos.

Campos por categoría:
  icono     SVG principal (id.svg). Se busca en img/iconos/nuevos/ y luego en img/iconos/.
            Se incrusta inline, aria-hidden="true" y focusable="false" (el nombre va en el <h3>).
  iconos    (opcional) lista de nombres SIN .svg: fila de íconos pequeños como <img alt="…">.
  productos (opcional) lista de productos tentativos (<ul>). Cada elemento es un texto
            o {"nombre": texto, "marcas": [textos]} → «Nombre — Marca, Marca».
  marcas    (opcional) lista de textos: marcas tentativas de toda la tarjeta.
Si un ícono no existe en ninguna carpeta (ni su respaldo provisional), no rompe:
la tarjeta sale sin ícono o el ícono se omite de la fila, y se imprime la lista de faltantes."""
import html
import json
import re
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
ICONOS = RAIZ / "img" / "iconos"
NUEVOS = ICONOS / "nuevos"
INICIO = "<!-- catalogo:inicio (generado por scripts/generar_catalogo.py; edita data/catalogo.json) -->"
FIN = "<!-- catalogo:fin -->"
PROHIBIDOS = {"precio", "price", "precio_mxn", "costo", "sku"}
EXCLUIDAS = ("world famous",)  # Sumi la dejó fuera a propósito (retiros recientes en Francia).
PRECIO_EN_TEXTO = re.compile(r"\$|\bMXN\b|\bUSD\b", re.I)
LOGO_EN_TEXTO = re.compile(r"<\s*(img|svg|picture)\b", re.I)
SVG_PELIGROSO = re.compile(
    r"<script|javascript:|xlink:href|<foreignObject|\bon[a-z]+\s*=",
    re.I,
)
NOMBRE_ICONO = re.compile(r"^[a-z0-9][a-z0-9-]*\.svg$")
ID_ICONO = re.compile(r"^[a-z0-9][a-z0-9-]*$")

# Respaldo provisional si falta un ícono nuevo de Skin (solo si encaja).
RESPALDO = {
    "limpieza": "alcohol.svg",   # dispensador con bomba
    "fuentes": "pedales.svg",    # pedal con cable
    "aftercare": "vendas.svg",   # rollo de venda / apósito
}

# Texto alternativo en español de la fila de íconos pequeños.
ALT = {
    "guantes": "Guantes",
    "cubrebocas": "Cubrebocas",
    "ink-caps": "Ink caps",
    "stencil": "Stencil",
    "barreras": "Barreras y film",
    "grips": "Grips",
    "limpieza": "Limpieza",
    "aftercare": "Aftercare",
    "piel-sintetica": "Piel sintética",
}

faltantes = []      # íconos que no existen con su propio nombre
provisionales = []  # íconos resueltos con un respaldo provisional


def buscar(nombre: str):
    """Devuelve (ruta, ruta_relativa) del SVG, o None. Primero img/iconos/nuevos/."""
    for carpeta, rel in ((NUEVOS, "img/iconos/nuevos"), (ICONOS, "img/iconos")):
        ruta = (carpeta / nombre).resolve()
        if ruta.is_relative_to(carpeta.resolve()) and ruta.is_file():
            return ruta, f"{rel}/{nombre}"
    return None


def resolver(nombre: str, quien: str):
    """nombre termina en .svg. Devuelve (ruta, rel) o None si no hay ícono."""
    if not NOMBRE_ICONO.fullmatch(nombre):
        sys.exit(f"ERROR: {quien} tiene un ícono inválido: {nombre!r}")
    hallado = buscar(nombre)
    if hallado:
        return hallado
    faltantes.append(f"{nombre[:-4]} ({quien})")
    respaldo = RESPALDO.get(nombre[:-4])
    if respaldo:
        hallado = buscar(respaldo)
        if hallado:
            provisionales.append(f"{nombre[:-4]} ← {hallado[1]}")
            return hallado
    return None


def leer_svg(ruta: Path, rel: str) -> str:
    bruto = ruta.read_text(encoding="utf-8").strip()
    if SVG_PELIGROSO.search(bruto):
        sys.exit(f"ERROR: el SVG {rel} tiene contenido no permitido")
    if not bruto.startswith("<svg") or "</svg>" not in bruto:
        sys.exit(f"ERROR: {rel} no parece un SVG")
    return bruto


def svg_inline(nombre: str, cat_id: str):
    hallado = resolver(nombre, f"categoría {cat_id}")
    if not hallado:
        return None
    ruta, rel = hallado
    bruto = leer_svg(ruta, rel)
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


def img_fila(nombre_id: str, cat_id: str):
    if not isinstance(nombre_id, str) or not ID_ICONO.fullmatch(nombre_id):
        sys.exit(f"ERROR: la categoría {cat_id} tiene un elemento inválido en 'iconos': {nombre_id!r}")
    hallado = resolver(f"{nombre_id}.svg", f"fila de {cat_id}")
    if not hallado:
        return None
    ruta, rel = hallado
    leer_svg(ruta, rel)  # valida que sea un SVG seguro
    alt = html.escape(ALT.get(nombre_id, nombre_id.replace("-", " ").capitalize()), quote=True)
    return f'<li><img src="{rel}" alt="{alt}" width="24" height="24" loading="lazy" decoding="async"></li>'


def revisar_texto(x, donde):
    if PRECIO_EN_TEXTO.search(x):
        sys.exit(f"ERROR: {donde} parece traer un precio: {x!r}")
    if any(e in x.lower() for e in EXCLUIDAS):
        sys.exit(f"ERROR: {donde} menciona una marca excluida: {x!r}")
    if LOGO_EN_TEXTO.search(x):
        sys.exit(f"ERROR: {donde} trae una imagen; las marcas van solo como texto")


def lista_marcas(v, donde):
    if not isinstance(v, list) or not all(isinstance(x, str) and x.strip() for x in v):
        sys.exit(f"ERROR: 'marcas' de {donde} debe ser una lista de textos no vacíos")
    for x in v:
        revisar_texto(x, f"una marca de {donde}")
    return v


def lista_iconos(c, cid):
    if "iconos" not in c:
        return []
    v = c["iconos"]
    if not isinstance(v, list) or not all(isinstance(x, str) and x.strip() for x in v):
        sys.exit(f"ERROR: 'iconos' de la categoría {cid} debe ser una lista de textos no vacíos")
    return v


def lista_productos(c, cid):
    """Devuelve [(nombre, [marcas])]. Acepta textos u objetos {nombre, marcas}."""
    if "productos" not in c:
        return []
    v = c["productos"]
    if not isinstance(v, list):
        sys.exit(f"ERROR: 'productos' de la categoría {cid} debe ser una lista")
    salida = []
    for x in v:
        if isinstance(x, str) and x.strip():
            nombre, marcas = x, []
        elif isinstance(x, dict):
            malos = PROHIBIDOS & {k.lower() for k in x}
            if malos:
                sys.exit(f"ERROR: un producto de {cid} tiene campos no permitidos: {sorted(malos)}")
            extra = set(x) - {"nombre", "marcas"}
            if extra:
                sys.exit(f"ERROR: un producto de {cid} tiene campos desconocidos: {sorted(extra)}")
            nombre = x.get("nombre")
            if not isinstance(nombre, str) or not nombre.strip():
                sys.exit(f"ERROR: un producto de {cid} no tiene 'nombre' de texto")
            marcas = lista_marcas(x["marcas"], f"el producto {nombre!r} de {cid}") if "marcas" in x else []
        else:
            sys.exit(f"ERROR: 'productos' de la categoría {cid} solo acepta textos u objetos {{nombre, marcas}}")
        revisar_texto(nombre, f"el producto de {cid}")
        salida.append((nombre, marcas))
    return salida


def marcas_html(marcas):
    if not marcas:
        return ""
    texto = html.escape(", ".join(marcas), quote=False)
    return f' <span class="cat__marcas"><span aria-hidden="true">— </span>{texto}</span>'


def bloque(datos, mostrar_marcas=False):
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
        for campo in ("nombre", "descripcion"):
            revisar_texto(str(c.get(campo, "")), f"'{campo}' de la categoría {cid}")
        svg = svg_inline(c["icono"], cid)
        fila = lista_iconos(c, cid)
        productos = lista_productos(c, cid)
        marcas_tarjeta = lista_marcas(c["marcas"], f"la categoría {cid}") if "marcas" in c else []
        t = html.escape(c["nombre"], quote=False)
        d = html.escape(c.get("descripcion", ""), quote=False)
        eid = html.escape(cid, quote=True)
        clase = "cat cat--ancha" if len(productos) > 8 else "cat"
        icono_html = f'<span class="cat__icon">{svg}</span>' if svg else ""
        partes = [
            f'        <li class="{clase}" data-id="{eid}"><div class="cat__head">'
            f'{icono_html}<h3 class="cat__t">{t}</h3></div>'
            f'<p class="cat__d">{d}</p>'
        ]
        if fila:
            items = [i for i in (img_fila(n, cid) for n in fila) if i]
            if items:
                partes.append('<ul class="cat__icons">' + "".join(items) + "</ul>")
        if productos:
            lis = "".join(
                f"<li>{html.escape(n, quote=False)}{marcas_html(m) if mostrar_marcas else ""}</li>" for n, m in productos
            )
            partes.append(
                f'<p class="cat__lbl" id="prod-{eid}">Productos tentativos</p>'
                f'<ul class="cat__prods" aria-labelledby="prod-{eid}">{lis}</ul>'
            )
        if marcas_tarjeta and mostrar_marcas:
            partes.append(
                f'<p class="cat__lbl" id="marcas-{eid}">Marcas tentativas</p>'
                f'<p class="cat__marcas cat__marcas--tarjeta" aria-labelledby="marcas-{eid}">'
                f'{html.escape(", ".join(marcas_tarjeta), quote=False)}</p>'
            )
        partes.append("</li>")
        lineas.append("".join(partes))
    lineas.append("      </ul>")
    return "\n".join(lineas)


def reportar():
    if faltantes:
        print("Íconos faltantes (aún no están en img/iconos/nuevos/ ni en img/iconos/): " + ", ".join(faltantes))
    else:
        print("Íconos faltantes: ninguno")
    if provisionales:
        print("Respaldo provisional usado: " + ", ".join(provisionales))


NOTA_SIN = ('      <p class="cat-nota"><strong>Lista tentativa:</strong> puede cambiar. '
            'Cotiza por DM lo que buscas.</p>')
NOTA_CON = ('      <p class="cat-nota"><strong>Lista y marcas tentativas:</strong> pueden cambiar. '
            'Cotiza por DM lo que buscas.</p>')
NOTA_RE = re.compile(r'\n      <p class="cat-nota">.*?</p>', re.S)


def decidir_marcas(datos):
    """Interruptor: campo "mostrar_marcas" del JSON (por defecto false).
    --con-marcas / --sin-marcas lo sobreescriben solo para esa corrida."""
    valor = datos.get("mostrar_marcas", False)
    if not isinstance(valor, bool):
        sys.exit("ERROR: 'mostrar_marcas' debe ser true o false")
    if "--con-marcas" in sys.argv and "--sin-marcas" in sys.argv:
        sys.exit("ERROR: usa solo una de --con-marcas / --sin-marcas")
    if "--con-marcas" in sys.argv:
        return True
    if "--sin-marcas" in sys.argv:
        return False
    return valor


def main():
    datos = json.loads((RAIZ / "data" / "catalogo.json").read_text(encoding="utf-8"))
    mostrar = decidir_marcas(datos)
    ruta = RAIZ / "index.html"
    texto = ruta.read_text(encoding="utf-8")
    patron = re.compile(re.escape(INICIO) + r".*?" + re.escape(FIN), re.S)
    m = patron.search(texto)
    if not m:
        sys.exit("ERROR: no encontré los marcadores catalogo:inicio / catalogo:fin en index.html")
    contenido = bloque(datos, mostrar)
    nuevo = patron.sub(lambda _: f"{INICIO}\n{contenido}\n      {FIN}", texto)
    # La nota visible va justo después del bloque y cambia según el interruptor.
    nota = NOTA_CON if mostrar else NOTA_SIN
    fin_pos = nuevo.index(FIN) + len(FIN)
    resto = nuevo[fin_pos:]
    n = NOTA_RE.match(resto)
    if n:
        resto = resto[n.end():]
    nuevo = nuevo[:fin_pos] + "\n" + nota + resto
    variante = "con marcas" if mostrar else "sin marcas"
    if "--check" in sys.argv:
        if nuevo != texto:
            sys.exit("index.html está desfasado respecto a data/catalogo.json: corre scripts/generar_catalogo.py")
        print(f"OK: index.html coincide con data/catalogo.json ({variante})")
        reportar()
        return
    if nuevo != texto:
        ruta.write_text(nuevo, encoding="utf-8")
        print(f"index.html actualizado ({variante})")
    else:
        print(f"sin cambios ({variante})")
    reportar()


if __name__ == "__main__":
    main()
