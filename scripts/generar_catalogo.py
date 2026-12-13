#!/usr/bin/env python3
"""Genera el catálogo estático de BlankSquid a partir de data/catalogo.json (v5).

Qué escribe:
  - index.html: el bloque entre los marcadores catalogo:inicio / catalogo:fin
    (tarjetas de categoría, cada una con enlace a su página).
  - categoria/<slug>/index.html: una página por categoría con la cuadrícula de productos.
  - producto/<slug>/index.html: una página por producto (descripción y cómo pedir).
  - cotizacion/index.html: la lista de cotización (varios productos en un solo mensaje por Instagram).
HTML estático, sin JS extra y sin paso de build en Netlify: se corre a mano y se hace
commit del resultado. Las rutas son relativas, así que funcionan igual en local y en Netlify.

Uso:  python3 scripts/generar_catalogo.py          # reescribe index.html, categoria/ y producto/
      python3 scripts/generar_catalogo.py --check  # falla si algo está desfasado o no pasa la validación

Validación (también en --check):
  - rechaza campos de precio o SKU, textos con precio ($, MXN, USD), «World Famous»,
    la palabra «tentativo/a» y afirmaciones sanitarias (estéril, certificado, hipoalergénico…);
  - rechaza logos (<img>/<svg>) dentro de los datos;
  - revisa que todos los enlaces y archivos internos de las páginas generadas existan.

Campos de categoría: id/slug, nombre, descripcion, icono (SVG principal), iconos (fila de
íconos pequeños, opcional), productos. Campos de producto: slug, nombre, marca (vacía si no
lleva), descripcion, variantes, modelos (opcional), foto (opcional, ruta dentro de img/productos/).
Los íconos se buscan en img/iconos/nuevos/ y luego en img/iconos/; si falta alguno no se rompe
y se imprime la lista de faltantes. Sin foto, el recuadro muestra el ícono de la categoría.
"mostrar_marcas" debe ser true: las páginas de producto llevan la marca en el texto."""
import html
import json
import re
import shutil
import sys
from html.parser import HTMLParser
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
ICONOS = RAIZ / "img" / "iconos"
NUEVOS = ICONOS / "nuevos"
FOTOS = RAIZ / "img" / "productos"
INICIO = "<!-- catalogo:inicio (generado por scripts/generar_catalogo.py; edita data/catalogo.json) -->"
FIN = "<!-- catalogo:fin -->"
DM = "https://ig.me/m/blanksquid.tats"  # mismo canal que usa el resto del sitio
PROHIBIDOS = {"precio", "price", "precio_mxn", "costo", "sku"}
CAMPOS_CATEGORIA = {"id", "slug", "nombre", "descripcion", "imagen", "icono", "iconos", "orden", "visible", "productos"}
CAMPOS_PRODUCTO = {"slug", "nombre", "tipo", "marca", "estado", "descripcion", "variantes", "modelos", "presentaciones",
                   "especificaciones", "modelos_detalle", "detalles", "opciones", "complementarios", "fuente", "foto"}
ESTADOS = {"verificada", "parcial", "generica", "sin_verificar"}
PREGUNTA = "Pregunta por detalles"
EXCLUIDAS = ("world famous",)
PRECIO_EN_TEXTO = re.compile(r"\$|\bMXN\b|\bUSD\b", re.I)
LOGO_EN_TEXTO = re.compile(r"<\s*(img|svg|picture)\b", re.I)
TENTATIVO = re.compile(r"tentativ", re.I)
CLAIMS = re.compile(r"est[eé]ril|steril|certificad|certified|hipoalerg|hypoallerg|seguro para la piel|sin riesgo|antis[eé]ptic|antimicrob|antibacter|germicid|"
                    r"dermatol[oó]g|no t[oó]xic|cumple con|regulaci[oó]n|\bFDA\b|aprobad[oa] por|sun ?block|\bvegan[oa]\b", re.I)
REACH = re.compile(r"\bREACH\b")
VEGAN = re.compile(r"\bvegan\b", re.I)
INTERNO = re.compile(r"\[DUDA|/workspace|\bSKU\b", re.I)
SVG_PELIGROSO = re.compile(r"<script|javascript:|xlink:href|<foreignObject|\bon[a-z]+\s*=", re.I)
NOMBRE_ICONO = re.compile(r"^[a-z0-9][a-z0-9-]*\.svg$")
ID_ICONO = re.compile(r"^[a-z0-9][a-z0-9-]*$")
SLUG = re.compile(r"^[a-z0-9][a-z0-9-]*$")

RESPALDO = {"limpieza": "alcohol.svg", "fuentes": "pedales.svg", "aftercare": "vendas.svg"}
ALT = {
    "guantes": "Guantes", "cubrebocas": "Cubrebocas", "ink-caps": "Ink caps", "stencil": "Stencil",
    "barreras": "Barreras y film", "grips": "Grips", "limpieza": "Limpieza", "aftercare": "Aftercare",
    "piel-sintetica": "Piel sintética",
}
faltantes = []
provisionales = []


def err(msg):
    sys.exit("ERROR: " + msg)


# ---------------------------------------------------------------- íconos
def buscar(nombre):
    for carpeta, rel in ((NUEVOS, "img/iconos/nuevos"), (ICONOS, "img/iconos")):
        ruta = (carpeta / nombre).resolve()
        if ruta.is_relative_to(carpeta.resolve()) and ruta.is_file():
            return ruta, f"{rel}/{nombre}"
    return None


def resolver(nombre, quien):
    if not NOMBRE_ICONO.fullmatch(nombre):
        err(f"{quien} tiene un ícono inválido: {nombre!r}")
    hallado = buscar(nombre)
    if hallado:
        return hallado
    marca = f"{nombre[:-4]} ({quien})"
    if marca not in faltantes:
        faltantes.append(marca)
    respaldo = RESPALDO.get(nombre[:-4])
    if respaldo:
        hallado = buscar(respaldo)
        if hallado:
            provisionales.append(f"{nombre[:-4]} ← {hallado[1]}")
            return hallado
    return None


def leer_svg(ruta, rel):
    bruto = ruta.read_text(encoding="utf-8").strip()
    if SVG_PELIGROSO.search(bruto):
        err(f"el SVG {rel} tiene contenido no permitido")
    if not bruto.startswith("<svg") or "</svg>" not in bruto:
        err(f"{rel} no parece un SVG")
    return bruto


def svg_inline(nombre, quien, clase="cat__svg"):
    hallado = resolver(nombre, quien)
    if not hallado:
        return None
    ruta, rel = hallado
    bruto = leer_svg(ruta, rel)
    bruto = re.sub(r'\s(class|aria-hidden|focusable)="[^"]*"', "", bruto, count=3)
    sust, n = re.subn(r"<svg\b", f'<svg class="{clase}" aria-hidden="true" focusable="false"', bruto, count=1)
    if n != 1:
        err(f"no pude etiquetar el SVG de {quien}")
    return sust


def img_fila(nombre_id, cat_id, root):
    if not isinstance(nombre_id, str) or not ID_ICONO.fullmatch(nombre_id):
        err(f"la categoría {cat_id} tiene un elemento inválido en 'iconos': {nombre_id!r}")
    hallado = resolver(f"{nombre_id}.svg", f"fila de {cat_id}")
    if not hallado:
        return None
    ruta, rel = hallado
    leer_svg(ruta, rel)
    alt = html.escape(ALT.get(nombre_id, nombre_id.replace("-", " ").capitalize()), quote=True)
    return f'<li><img src="{root}{rel}" alt="{alt}" width="24" height="24" loading="lazy" decoding="async"></li>'


# ---------------------------------------------------------------- validación de datos
def revisar_texto(x, donde, vegan_ok=False):
    if not isinstance(x, str):
        err(f"{donde} debe ser texto")
    if REACH.search(x):
        err(f"{donde} menciona REACH (afirmación regulatoria que no se publica): {x!r}")
    if INTERNO.search(x):
        err(f"{donde} trae una marca interna ([DUDA], ruta o SKU) que no va al sitio: {x!r}")
    if VEGAN.search(x) and not vegan_ok:
        err(f"{donde} dice «Vegan»; solo se permite como nombre de versión en productos Spirit: {x!r}")
    if PRECIO_EN_TEXTO.search(x):
        err(f"{donde} parece traer un precio: {x!r}")
    if any(e in x.lower() for e in EXCLUIDAS):
        err(f"{donde} menciona una marca excluida: {x!r}")
    if LOGO_EN_TEXTO.search(x):
        err(f"{donde} trae una imagen; las marcas van solo como texto")
    if TENTATIVO.search(x):
        err(f"{donde} usa la palabra «tentativo/a», que ya no va en el sitio: {x!r}")
    if CLAIMS.search(x):
        err(f"{donde} tiene una afirmación sanitaria o de certificación que no se publica: {x!r}")


def lista_textos(v, donde, vacia_ok=False):
    if not isinstance(v, list) or (not v and not vacia_ok) or not all(isinstance(x, str) and x.strip() for x in v):
        err(f"{donde} debe ser una lista de textos no vacíos")
    for x in v:
        revisar_texto(x, donde)
    return v


def validar(datos):
    if datos.get("mostrar_marcas") is not True:
        err("'mostrar_marcas' debe ser true: en la v5 la marca va en cada recuadro y en cada página de producto")
    if any(a in sys.argv for a in ("--sin-marcas", "--con-marcas")):
        err("--sin-marcas / --con-marcas ya no existen en la v5; el interruptor es 'mostrar_marcas' (debe ser true)")
    cats = [c for c in datos["categorias"] if c.get("visible", True)]
    cats.sort(key=lambda c: c.get("orden", 0))
    vistos_cat, vistos_prod = set(), set()
    for c in cats:
        cid = c.get("id") or ""
        malos = PROHIBIDOS & {k.lower() for k in c}
        if malos:
            err(f"la categoría {cid} tiene campos no permitidos: {sorted(malos)}")
        extra = set(c) - CAMPOS_CATEGORIA
        if extra:
            err(f"la categoría {cid} tiene campos desconocidos: {sorted(extra)}")
        slug = c.get("slug") or cid
        if not SLUG.fullmatch(slug) or slug in vistos_cat:
            err(f"slug de categoría inválido o repetido: {slug!r}")
        vistos_cat.add(slug)
        c["_slug"] = slug
        if not c.get("icono"):
            err(f"la categoría {cid} no tiene campo 'icono'")
        for campo in ("nombre", "descripcion"):
            revisar_texto(str(c.get(campo, "")), f"'{campo}' de la categoría {cid}")
        if "iconos" in c:
            lista_textos(c["iconos"], f"'iconos' de la categoría {cid}")
        prods = c.get("productos")
        if not isinstance(prods, list) or not prods:
            err(f"la categoría {cid} necesita una lista 'productos' con al menos un producto")
        for p in prods:
            if not isinstance(p, dict):
                err(f"un producto de {cid} debe ser un objeto")
            malos = PROHIBIDOS & {k.lower() for k in p}
            if malos:
                err(f"un producto de {cid} tiene campos no permitidos: {sorted(malos)}")
            extra = set(p) - CAMPOS_PRODUCTO
            if extra:
                err(f"un producto de {cid} tiene campos desconocidos: {sorted(extra)}")
            ps = p.get("slug", "")
            if not SLUG.fullmatch(ps) or ps in vistos_prod:
                err(f"slug de producto inválido o repetido: {ps!r}")
            vistos_prod.add(ps)
            for campo in ("nombre", "descripcion"):
                if not isinstance(p.get(campo), str) or not p[campo].strip():
                    err(f"el producto {ps} necesita '{campo}'")
                revisar_texto(p[campo], f"'{campo}' del producto {ps}", vegan_ok="spirit" in ps)
            revisar_texto(p.get("marca", ""), f"'marca' del producto {ps}")
            validar_ficha(p, ps)
            lista_textos(p.get("variantes", []), f"'variantes' del producto {ps}", vacia_ok=True)
            if "modelos" in p:
                lista_textos(p["modelos"], f"'modelos' del producto {ps}")
            foto = p.get("foto", "")
            if foto:
                if not re.fullmatch(r"img/productos/[a-z0-9][a-z0-9._/-]*\.(webp|jpg|jpeg|png)", foto):
                    err(f"'foto' del producto {ps} debe estar en img/productos/ y ser webp, jpg o png: {foto!r}")
                if not (RAIZ / foto).is_file():
                    err(f"no existe la foto {foto} del producto {ps}")
                info = FOTOS_FUENTES.get(ps)
                if not info or info["archivo"] != foto or not (RAIZ / info["mini"]).is_file():
                    err(f"la foto de {ps} no está registrada en data/fotos_fuentes.json o le falta la miniatura")
    todos = {p["slug"] for c in cats for p in c["productos"]}
    for c in cats:
        for p in c["productos"]:
            for x in p.get("complementarios", []):
                if x["slug"] not in todos or x["slug"] == p["slug"]:
                    err(f"complementario inválido en {p['slug']}: {x['slug']!r}")
    return cats


def textos(v):
    """Todos los textos dentro de una estructura (para revisarlos)."""
    if isinstance(v, str):
        yield v
    elif isinstance(v, dict):
        for k, x in v.items():
            yield k
            yield from textos(x)
    elif isinstance(v, list):
        for x in v:
            yield from textos(x)


def validar_ficha(p, ps):
    vegan_ok = "spirit" in ps
    est = p.get("estado")
    if est not in ESTADOS:
        err(f"el producto {ps} necesita 'estado' en {sorted(ESTADOS)}")
    for campo in ("tipo",):
        if not isinstance(p.get(campo), str) or not p[campo].strip():
            err(f"el producto {ps} necesita '{campo}'")
        revisar_texto(p[campo], f"'{campo}' del producto {ps}")
    for campo in ("presentaciones", "detalles"):
        if not isinstance(p.get(campo, []), list) or not all(isinstance(x, str) and x.strip() for x in p.get(campo, [])):
            err(f"'{campo}' del producto {ps} debe ser una lista de textos")
        for x in p.get(campo, []):
            revisar_texto(x, f"'{campo}' del producto {ps}", vegan_ok)
    esp = p.get("especificaciones", {})
    if not isinstance(esp, dict):
        err(f"'especificaciones' del producto {ps} debe ser un objeto")
    for x in textos(esp):
        revisar_texto(x, f"'especificaciones' del producto {ps}", vegan_ok)
    for m in p.get("modelos_detalle", []):
        for x in textos(m):
            revisar_texto(x, f"'modelos_detalle' del producto {ps}", vegan_ok)
    if est == "sin_verificar" and (p.get("presentaciones") or esp or p.get("detalles")):
        err(f"el producto {ps} está «sin verificar»: no lleva presentaciones, especificaciones ni detalles")
    op = p.get("opciones")
    if op:
        if set(op) - {"etiqueta", "grupos", "incompleta", "nota", "fuente"}:
            err(f"'opciones' del producto {ps} tiene campos desconocidos")
        revisar_texto(op["etiqueta"], f"'opciones' de {ps}")
        if not op.get("grupos") or not all(g.get("items") for g in op["grupos"]):
            err(f"'opciones' del producto {ps} necesita grupos con items")
        for g in op["grupos"]:
            revisar_texto(g.get("titulo", ""), f"'opciones' de {ps}")
            for i in g["items"]:
                if set(i) - {"nombre", "incluye", "precio", "foto"}:
                    pass
                if i.get("foto"):
                    if not re.fullmatch(r"img/productos/variantes/[a-z0-9][a-z0-9._/-]*\.webp", i["foto"]) or not (RAIZ / i["foto"]).is_file():
                        err(f"la foto de la variante «{i['nombre']}» de {ps} no existe o no está en img/productos/variantes/: {i['foto']!r}")
                if set(i) - {"nombre", "incluye", "precio", "foto"}:
                    err(f"una opción de {ps} tiene campos desconocidos: {sorted(i)}")
                if i.get("precio") is not None:
                    err(f"la opción {i['nombre']!r} de {ps} trae precio: los precios están desactivados hasta que Diego los decida")
                revisar_texto(i["nombre"], f"opción de {ps}", vegan_ok)
                revisar_texto(i.get("incluye", ""), f"opción de {ps}", vegan_ok)
        if op.get("nota"):
            revisar_texto(op["nota"], f"'opciones' de {ps}")
    comp = p.get("complementarios", [])
    if not isinstance(comp, list) or len(comp) > 2:
        err(f"el producto {ps} admite máximo 2 complementarios")
    for x in comp:
        revisar_texto(x.get("razon", ""), f"complementario de {ps}")
    fu = p.get("fuente")
    if fu:
        for u in fu.get("urls", []):
            if not str(u.get("url", "")).startswith("https://"):
                err(f"fuente no https en {ps}: {u!r}")


# ---------------------------------------------------------------- piezas comunes de página
def e(s):
    return html.escape(s, quote=False)


def ea(s):
    return html.escape(s, quote=True)


def base_inicio():
    return (RAIZ / "index.html").read_text(encoding="utf-8")


def reescribir(fragmento, root):
    """Convierte las rutas del header/footer de index.html a rutas desde una subcarpeta."""
    fragmento = re.sub(r'href="#', f'href="{root}#', fragmento)
    fragmento = re.sub(r'(src|href)="(img|css|js|fonts|blink|cotizacion)/', lambda m: f'{m.group(1)}="{root}{m.group(2)}/', fragmento)
    return fragmento


def trozo(texto, patron, nombre):
    m = re.search(patron, texto, re.S)
    if not m:
        err(f"no encontré {nombre} en index.html")
    return m.group(0)


def pagina(titulo, descripcion, root, cuerpo, js_extra="", clase_body=""):
    inicio = base_inicio()
    header = reescribir(trozo(inicio, r'<header id="encabezado".*?</header>', "el encabezado"), root)
    footer = reescribir(trozo(inicio, r"<footer.*?</footer>", "el pie"), root)
    return f"""<!DOCTYPE html>
<html lang="es-MX">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(titulo)} | BlankSquid</title>
<meta name="description" content="{ea(descripcion)}">
<meta name="theme-color" content="#111111">
<!-- BORRADOR: sin indexar hasta que Diego apruebe publicar (igual que index.html). -->
<meta name="robots" content="noindex, nofollow">
<link rel="icon" type="image/png" sizes="32x32" href="{root}favicon-32.png">
<link rel="icon" type="image/png" sizes="512x512" href="{root}icon-512.png">
<link rel="apple-touch-icon" href="{root}apple-touch-icon.png">
<link rel="preload" href="{root}fonts/barlow-condensed-700-latin.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="{root}fonts/montserrat-400-latin.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{root}css/estilos.css">
</head>
<body{f' class="{clase_body}"' if clase_body else ""}>
<a class="skip" href="#contenido">Saltar al contenido</a>

{header}

<main id="contenido">
{cuerpo}
</main>

{footer}

<script src="{root}js/menu.js" defer></script>
<script src="{root}js/cotizacion.js" defer></script>
{f'<script src="{root}{js_extra}" defer></script>' + chr(10) if js_extra else ""}</body>
</html>
"""


def migas(root, pasos):
    items = []
    for i, (txt, href) in enumerate(pasos):
        if href:
            items.append(f'<li><a href="{href}">{e(txt)}</a></li>')
        else:
            items.append(f'<li><span aria-current="page">{e(txt)}</span></li>')
    return f'<nav class="migas" aria-label="Ruta de navegación"><ol>{"".join(items)}</ol></nav>'


FOTOS_FUENTES = json.loads((RAIZ / "data" / "fotos_fuentes.json").read_text(encoding="utf-8"))["fotos"] if (RAIZ / "data" / "fotos_fuentes.json").is_file() else {}
VARIANTES_FUENTES = json.loads((RAIZ / "data" / "fotos_fuentes.json").read_text(encoding="utf-8")).get("variantes", {}) if (RAIZ / "data" / "fotos_fuentes.json").is_file() else {}


def foto_tag(p, root, mini=False, clase="prod__foto", lazy=True):
    info = FOTOS_FUENTES.get(p["slug"])
    if not info or not p.get("foto"):
        return ""
    src = info["mini"] if mini else info["archivo"]
    w, h = (info["mini_ancho"], info["mini_alto"]) if mini else (info["ancho"], info["alto"])
    chica = " foto--chica" if info.get("chica") else ""
    alt = ea(p["nombre"] + (" " + p["marca"] if p.get("marca") else ""))
    carga = ' loading="lazy"' if lazy else ' fetchpriority="high"'
    return f'<img class="{clase}{chica}" src="{root}{src}" alt="{alt}" width="{w}" height="{h}"{carga} decoding="async">'


def recuadro_img(c, p, root, mini=True, lazy=True):
    """Foto del producto si existe (miniatura en tarjetas); si no, recuadro neutro con el ícono de la categoría."""
    tag = foto_tag(p, root, mini=mini, lazy=lazy)
    if tag:
        return tag
    svg = svg_inline(c["icono"], f"recuadro de {c['id']}", clase="ph__svg")
    return f'<span class="ph" aria-hidden="true">{svg or ""}</span>'


# ---------------------------------------------------------------- bloque de inicio
def bloque_inicio(cats):
    lineas = ['      <ul class="cats">']
    for c in cats:
        cid, slug = c["id"], c["_slug"]
        svg = svg_inline(c["icono"], f"categoría {cid}")
        icono_html = f'<span class="cat__icon">{svg}</span>' if svg else ""
        n = len(c["productos"])
        partes = [
            f'        <li class="cat" data-id="{ea(cid)}"><div class="cat__head">{icono_html}'
            f'<h3 class="cat__t"><a class="cat__link" href="categoria/{slug}/">{e(c["nombre"])}</a></h3></div>'
            f'<p class="cat__d">{e(c.get("descripcion", ""))}</p>'
        ]
        fila = [i for i in (img_fila(x, cid, "") for x in c.get("iconos", [])) if i]
        if fila:
            partes.append('<ul class="cat__icons">' + "".join(fila) + "</ul>")
        partes.append(f'<span class="cat__go" aria-hidden="true">Ver productos ({n}) →</span></li>')
        lineas.append("".join(partes))
    lineas.append("      </ul>")
    return "\n".join(lineas)


# ---------------------------------------------------------------- páginas de categoría y producto
def pagina_categoria(c, cats):
    root = "../../"
    items = []
    for p in c["productos"]:
        marca = f'<span class="prod__m">{e(p["marca"])}</span>' if p.get("marca") else '<span class="prod__m prod__m--vacia"></span>'
        items.append(
            f'<li class="prod"><a class="prod__a" href="{root}producto/{p["slug"]}/">'
            f'<span class="prod__img">{recuadro_img(c, p, root)}</span>'
            f'<span class="prod__n">{e(p["nombre"])}</span>{marca}'
            f'<span class="prod__btn">Ver producto</span></a></li>'
        )
    cuerpo = f"""  <section class="pag-cab dark">
    <div class="wrap">
      {migas(root, [("Inicio", root), ("Catálogo", root + "#catalogo"), (c["nombre"], None)])}
      <h1 class="pag-h1">{e(c["nombre"])}</h1>
      <p class="intro">{e(c.get("descripcion", ""))}</p>
    </div>
  </section>

  <section class="section light pag-lista">
    <div class="wrap">
      <ul class="prods">
        {chr(10).join("        " + i for i in items).strip()}
      </ul>
      <div class="pag-pie">
        <p>¿No ves lo que buscas? Escríbenos y te lo cotizamos.</p>
        <a class="btn btn--primary" href="{DM}" rel="noopener">Cotiza por DM</a>
        <a class="btn btn--ghost-dark" href="{root}#catalogo">Ver todas las categorías</a>
      </div>
    </div>
  </section>"""
    desc = f'{c["nombre"]}: {c.get("descripcion", "")} Cotiza por DM en BlankSquid, Monterrey.'
    return pagina(c["nombre"], desc, root, cuerpo)


def fecha_txt(f):
    meses = ["ene", "feb", "mar", "abr", "may", "jun", "jul", "ago", "sep", "oct", "nov", "dic"]
    m = re.fullmatch(r"(\d{4})-(\d{2})-(\d{2})", f or "")
    return f"{int(m.group(3))}-{meses[int(m.group(2)) - 1]}-{m.group(1)}" if m else ""


def dominio(u):
    return re.sub(r"^https?://(www\.)?", "", u).split("/")[0]


def icono_rel(c):
    hallado = resolver(c["icono"], f"miniatura de {c['id']}")
    return hallado[1] if hallado else ""


def mini(c, p, root, etiqueta=""):
    rel = icono_rel(c)
    img = f'<img src="{root}{rel}" alt="" width="48" height="48" loading="lazy" decoding="async">' if rel else ""
    if p.get("foto"):
        img = foto_tag(p, root, mini=True, clase="mini__foto")
    marca = f'<span class="mini__m">{e(p["marca"])}</span>' if p.get("marca") else ""
    eti = f'<span class="mini__eti">{e(etiqueta)}</span>' if etiqueta else ""
    return (f'<a class="mini" href="{root}producto/{p["slug"]}/">{eti}<span class="mini__img">{img}</span>'
            f'<span class="mini__n">{e(p["nombre"])}</span>{marca}</a>')


def fila(k, v):
    return f"<tr><th scope=\"row\">{e(k)}</th><td>{v}</td></tr>"


def pregunta():
    return f'<span class="pregunta">{PREGUNTA}</span>'


def foto_variante(p, i):
    """Info de la foto de una variante: la del item («foto») o la registrada en data/fotos_fuentes.json → variantes."""
    reg = VARIANTES_FUENTES.get(p["slug"], {}).get(i["nombre"])
    if i.get("foto"):
        if reg and reg["archivo"] == i["foto"]:
            return reg
        ruta = RAIZ / i["foto"]
        if ruta.is_file():
            from PIL import Image
            with Image.open(ruta) as im:
                w, h = im.size
            return {"archivo": i["foto"], "mini": i["foto"], "ancho": w, "alto": h, "mini_ancho": w, "mini_alto": h, "chica": max(w, h) < 600}
        return None
    return reg if reg and (RAIZ / reg["archivo"]).is_file() else None


def base_principal(c, p):
    info = FOTOS_FUENTES.get(p["slug"])
    if info and p.get("foto"):
        return {"src": info["archivo"], "w": info["ancho"], "h": info["alto"], "chica": bool(info.get("chica"))}
    return None


def selector(c, p, root):
    """Tarjetas de variante (miniatura + nombre) justo debajo de la foto principal, estilo Amazon. Sin precios."""
    op = p.get("opciones")
    if not op:
        return ""
    total = sum(len(g["items"]) for g in op["grupos"])
    base = base_principal(c, p)
    nombre_prod = p["nombre"] + (" " + p["marca"] if p.get("marca") else "")
    icono = icono_rel(c)
    bloques = []
    for g in op["grupos"]:
        cards = []
        for i in g["items"]:
            fv = foto_variante(p, i)
            if fv:
                mini = (fv["mini"], fv["mini_ancho"], fv["mini_alto"], fv.get("chica"))
                prin = (fv["archivo"], fv["ancho"], fv["alto"], fv.get("chica"))
            elif base:
                info = FOTOS_FUENTES[p["slug"]]
                mini = (info["mini"], info["mini_ancho"], info["mini_alto"], base["chica"])
                prin = (base["src"], base["w"], base["h"], base["chica"])
            else:
                mini = prin = None
            if mini:
                ch = " vcard__foto--chica" if mini[3] else ""
                img = f'<img class="vcard__foto{ch}" src="{root}{mini[0]}" alt="" width="{mini[1]}" height="{mini[2]}" loading="lazy" decoding="async">'
            else:
                img = f'<img class="vcard__icono" src="{root}{icono}" alt="" width="40" height="40" loading="lazy" decoding="async">' if icono else ""
            datos = ""
            if prin:
                datos = (f' data-src="{root}{prin[0]}" data-w="{prin[1]}" data-h="{prin[2]}" data-chica="{"1" if prin[3] else "0"}"'
                         f' data-alt="{ea(nombre_prod + " · " + op["etiqueta"] + ": " + i["nombre"])}"')
            else:
                datos = ' data-src=""'
            inc = f' data-incluye="{ea(i["incluye"])}"' if i.get("incluye") else ""
            cards.append(f'<label class="vcard"><input type="radio" name="opcion" value="{ea(i["nombre"])}"{inc}{datos}>'
                         f'<span class="vcard__img">{img}</span><span class="vcard__n">{e(i["nombre"])}</span></label>')
        tit = f'<p class="vcards__t">{e(g["titulo"])}</p>' if g.get("titulo") else ""
        bloques.append(f'{tit}<div class="vcards__g" role="presentation">{"".join(cards)}</div>')
    nota = ""
    if op.get("incompleta"):
        nota = f'<p class="chips__nota">{e(op.get("nota") or "Pregunta por más colores")}: esta lista solo trae los verificados.</p>'
    fu = ""
    if op.get("fuente"):
        tf = "PDF de la marca en la tienda de un distribuidor" if op["fuente"]["tipo"] == "distribuidor" else "sitio oficial"
        fu = (f'<p class="chips__fuente">Lista de {e(op["etiqueta"].lower())}: <a href="{ea(op["fuente"]["url"])}" rel="noopener nofollow">{tf}</a>'
              f'{", " + fecha_txt(op["fuente"].get("fecha")) if op["fuente"].get("fecha") else ""}</p>')
    return f"""<fieldset class="sel vsel" data-sel>
            <legend class="sel__l">{e(op["etiqueta"])}: <strong data-sel-nombre>elige una opción</strong> <span class="sel__n">({total} {"opción" if total == 1 else "opciones"})</span></legend>
            <p class="sel__inc" data-sel-incluye hidden></p>
            <div class="vcards">{"".join(bloques)}</div>
            {nota}{fu}
          </fieldset>"""


def tabla_specs(esp):
    if not esp:
        return f"<p>{pregunta()}</p>"
    filas = "".join(fila(k, e(v) if v != PREGUNTA else pregunta()) for k, v in esp.items())
    return f'<table class="tabla"><tbody>{filas}</tbody></table>'


def pagina_producto(c, p, cats, todos):
    root = "../../"
    prods = c["productos"]
    idx = next(i for i, x in enumerate(prods) if x["slug"] == p["slug"])
    ant, sig = prods[idx - 1], prods[(idx + 1) % len(prods)]
    sv = p["estado"] == "sin_verificar"
    nombre_marca = p["nombre"] + (f' · {p["marca"]}' if p.get("marca") else "")
    op = p.get("opciones")
    etiqueta = op["etiqueta"] if op else ""
    indica = ", ".join(p.get("variantes", []))
    marca_html = f'<p class="pp__marca"><span>Marca:</span> {e(p["marca"])}</p>' if p.get("marca") else ""
    aviso_sv = (f'<p class="aviso-sv"><strong>{PREGUNTA}.</strong> Aún no confirmamos la ficha oficial de este producto; '
                f'te damos presentación, medidas y disponibilidad por mensaje.</p>') if sv else ""

    # «Lo más destacado»
    filas = []
    filas.append(fila("Marca", e(p["marca"]) if p.get("marca") else pregunta()))
    filas.append(fila("Tipo", e(p["tipo"])))
    pres = p.get("presentaciones", [])
    filas.append(fila("Presentación", "<br>".join(e(x) for x in pres[:3]) if pres else pregunta()))
    if op:
        tot = sum(len(g["items"]) for g in op["grupos"])
        filas.append(fila(etiqueta, f'{tot} {"opción verificada" if tot == 1 else "opciones verificadas"}' + (" (pregunta por más)" if op.get("incompleta") else "")))
    if p.get("modelos"):
        filas.append(fila("Modelos", e(", ".join(p["modelos"]))))
    if indica:
        filas.append(fila("Al pedir, indica", e(indica)))
    det = p.get("detalles", [])
    if det:
        vis = "".join(f"<li>{e(x)}</li>" for x in det[:2])
        resto = "".join(f"<li>{e(x)}</li>" for x in det[2:])
        mas = f'<details class="mas"><summary><span class="mas__a">Ver más</span><span class="mas__c">Ver menos</span></summary><ul class="pp__lista">{resto}</ul></details>' if resto else ""
        bullets = f'<h3 class="pp__sub">Acerca de este producto</h3><ul class="pp__lista">{vis}</ul>{mas}'
    else:
        bullets = f'<h3 class="pp__sub">Acerca de este producto</h3><p>{pregunta()}</p>'

    # Especificaciones
    esp_html = tabla_specs(p.get("especificaciones", {}))
    for m in p.get("modelos_detalle", []):
        esp_html += f'<h3 class="pp__sub">{e(m["modelo"])}</h3>' + tabla_specs(m["especificaciones"])

    # Detalles adicionales
    adic = []
    if pres:
        adic.append('<h3 class="pp__sub">Presentaciones</h3><ul class="pp__lista">' + "".join(f"<li>{e(x)}</li>" for x in pres) + "</ul>")
    if op and any(i.get("incluye") for g in op["grupos"] for i in g["items"]):
        adic.append('<h3 class="pp__sub">Qué incluye cada opción</h3><ul class="pp__lista">' + "".join(
            f"<li><strong>{e(i['nombre'])}:</strong> {e(i['incluye'])}</li>" for g in op["grupos"] for i in g["items"] if i.get("incluye")) + "</ul>")
    if p.get("modelos"):
        adic.append('<h3 class="pp__sub">Modelos</h3><ul class="pp__lista">' + "".join(f"<li>{e(x)}</li>" for x in p["modelos"]) + "</ul>")
    adic.append(f'<h3 class="pp__sub">Categoría</h3><p><a class="enlace" href="{root}categoria/{c["_slug"]}/">{e(c["nombre"])}</a></p>')
    if sv:
        adic.append(f"<p>{pregunta()}</p>")

    # Fuente
    fu = p.get("fuente") or {}
    if fu.get("tipo") == "generico":
        fuente_html = f'<p class="fuente">Producto genérico, sin ficha de fabricante. Revisado el {fecha_txt(fu.get("fecha"))}.</p>'
    elif fu.get("urls"):
        links = " · ".join(f'<a href="{ea(u["url"])}" rel="noopener nofollow">{e(dominio(u["url"]))}</a>' + ("" if u["tipo"] == "oficial" else f" ({e(u['tipo'])})") for u in fu["urls"])
        quien = e(p["marca"]) if p.get("marca") else "Marca"
        tipo = "sitio oficial" if all(u["tipo"] == "oficial" for u in fu["urls"]) else "fuentes"
        fuente_html = f'<p class="fuente">Fuente: {quien} ({tipo}): {links}. Consultado el {fecha_txt(fu.get("fecha"))}.</p>'
    else:
        fuente_html = ""

    # Comprados juntos
    comps = [todos[x["slug"]] for x in p.get("complementarios", [])]
    juntos = ""
    if comps:
        tiles = [mini(c, p, root, "Este producto")]
        for (cc, pc), x in zip(comps, p["complementarios"]):
            tiles.append('<span class="juntos__mas" aria-hidden="true">+</span>' + mini(cc, pc, root))
        razones = "".join(f'<li><strong>{e(pc["nombre"])}:</strong> {e(x["razon"])}</li>' for (cc, pc), x in zip(comps, p["complementarios"]))
        lista = [p] + [pc for _, pc in comps]
        datos = " | ".join(f'{x["nombre"]}' + (f' ({x["marca"]})' if x.get("marca") else "") for x in lista)
        n = len(lista)
        juntos = f"""<section class="bloque" aria-labelledby="juntos-t">
        <h2 id="juntos-t" class="bloque__t">Comprados juntos habitualmente</h2>
        <div class="juntos">{"".join(tiles)}</div>
        <ul class="juntos__razones">{razones}</ul>
        <a class="btn btn--primary btn-ig" href="{DM}" rel="noopener" data-pedido-combo="{ea(datos)}">Pedir los {n} por Instagram</a>
      </section>"""

    # Similares
    otros = [x for x in prods if x["slug"] != p["slug"]]
    similares = ""
    if otros:
        similares = f"""<section class="bloque" aria-labelledby="similares-t">
        <h2 id="similares-t" class="bloque__t">Productos similares</h2>
        <ul class="tira">{"".join(f"<li>{mini(c, x, root)}</li>" for x in otros)}</ul>
      </section>"""

    estrellas = "".join('<span class="estrella" aria-hidden="true">★</span>' for _ in range(5))
    cuerpo = f"""  <section class="section light pp-sec" id="arriba">
    <div class="wrap">
      {migas(root, [("Inicio", root), ("Catálogo", root + "#catalogo"), (c["nombre"], f"{root}categoria/{c['_slug']}/"), (p["nombre"], None)])}
    </div>
    <nav class="tabs" aria-label="Secciones del producto">
      <div class="wrap tabs__row">
        <a class="tabs__a" href="#explorar">Explorar</a>
        <a class="tabs__a" href="#detalles">Detalles</a>
        <a class="tabs__a" href="#opiniones">Opiniones</a>
        <a class="tabs__a tabs__arriba" href="#arriba" aria-label="Volver arriba">↑ Arriba</a>
      </div>
    </nav>
    <div class="wrap">
      <div class="pp" id="explorar" data-estado="{p['estado']}">
        <div class="pp-galeria" data-galeria>
          <div class="pp__img" data-principal>{recuadro_img(c, p, root, mini=False, lazy=False)}</div>
          <!-- Galería: cuando haya más fotos, van como miniaturas aquí (img/productos/<slug>/). -->
          <ul class="pp-galeria__mini" hidden></ul>
{("          " + selector(c, p, root) + chr(10)) if p.get("opciones") else ""}        </div>
        <div class="pp__info">
          <p class="pp__cat"><a href="{root}categoria/{c['_slug']}/">{e(c["nombre"])}</a> <span class="pp__tipo">· {e(p["tipo"])}</span></p>
          <h1 class="pp__h1">{e(p["nombre"])}</h1>
          {marca_html}
          <p class="pp__desc">{e(p["descripcion"])}</p>
          {aviso_sv}
          <form class="compra" data-compra data-slug="{ea(p['slug'])}" data-nombre="{ea(p['nombre'])}" data-marca="{ea(p.get('marca', ''))}" data-etiqueta="{ea(etiqueta)}" data-indica="{ea(indica)}" onsubmit="return false">
          <fieldset class="cant">
            <legend class="sel__l">Cantidad</legend>
            <div class="cant__ops">
              <label class="chip"><input type="radio" name="cantidad" value="1" checked><span>1</span></label>
              <label class="chip"><input type="radio" name="cantidad" value="2"><span>2</span></label>
              <label class="chip"><input type="radio" name="cantidad" value="3+"><span>3+</span></label>
              <label class="cant__num"><span class="sr">Cantidad exacta</span><input type="number" name="cantidad_num" min="3" max="999" value="3" inputmode="numeric"></label>
            </div>
          </fieldset>
          <a class="btn btn--primary btn-ig pp__cta" href="{DM}" rel="noopener" data-pedido>Pedir por Instagram</a>
          <button class="btn btn--ghost-dark btn-ig" type="button" data-agregar data-slug="{ea(p['slug'])}">Agregar al carrito</button>
          <p class="toast" role="status" aria-live="polite" data-toast hidden></p>
          <details class="texto-pedido" data-texto-wrap><summary>Ver el texto del pedido</summary><textarea readonly rows="6" data-texto aria-label="Texto del pedido">Hola BlankSquid, quiero pedir: {e(nombre_marca)}</textarea></details>
          </form>
        </div>
      </div>
      <nav class="prevsig" aria-label="Otros productos de {ea(c['nombre'])}">
        <a class="prevsig__a" href="{root}producto/{ant['slug']}/" rel="prev"><span class="prevsig__f" aria-hidden="true">←</span><span><span class="prevsig__l">Anterior</span><span class="prevsig__n">{e(ant["nombre"])}</span></span></a>
        <a class="prevsig__a prevsig__a--sig" href="{root}producto/{sig['slug']}/" rel="next"><span><span class="prevsig__l">Siguiente</span><span class="prevsig__n">{e(sig["nombre"])}</span></span><span class="prevsig__f" aria-hidden="true">→</span></a>
      </nav>
      {juntos}

      <section class="bloque" id="detalles" aria-labelledby="destacado-t">
        <h2 id="destacado-t" class="bloque__t">Lo más destacado</h2>
        <table class="tabla tabla--dest"><tbody>{"".join(filas)}</tbody></table>
        {bullets}
        <details class="acor"><summary>Especificaciones del producto</summary><div class="acor__c">{esp_html}</div></details>
        <details class="acor"><summary>Detalles adicionales</summary><div class="acor__c">{"".join(adic)}</div></details>
        {fuente_html}
      </section>

      <section class="pedido" aria-labelledby="pedido-t">
        <h2 id="pedido-t" class="pedido__t">Cómo hacer tu pedido</h2>
        <ol class="pedido__pasos">
          <li>{f"Elige {e(etiqueta.lower())} y la cantidad." if op else "Elige la cantidad."}{f" Si hace falta, indica también: {e(indica)}." if indica else ""}</li>
          <li>Toca <strong>Pedir por Instagram</strong>: copiamos el texto de tu pedido y se abre el chat de @blanksquid.tats.</li>
          <li>Pega el texto en el chat y envíalo.</li>
          <li>Te respondemos por el mismo chat con la cotización y la disponibilidad.</li>
        </ol>
        <p class="pedido__nota">¿Quieres cotizar varios productos a la vez? Toca <strong>Agregar al carrito</strong> en cada uno y envía la lista completa desde <a class="enlace" href="{root}cotizacion/">tu carrito</a>.</p>
        <p class="pedido__nota">No hay pagos en línea: todo se cotiza y se confirma por mensaje.</p>
      </section>

      <section class="bloque" id="opiniones" aria-labelledby="opiniones-t">
        <h2 id="opiniones-t" class="bloque__t">Opiniones de clientes</h2>
        <div class="opiniones">
          <p class="opiniones__est">{estrellas}<span class="sr">Sin calificaciones todavía</span></p>
          <p class="opiniones__t">Aún no hay opiniones</p>
          <p class="opiniones__d">Cuando haya opiniones reales de clientes, aparecerán aquí.</p>
        </div>
      </section>

      {similares}

      <p class="pag-volver"><a class="btn btn--ghost-dark" href="{root}categoria/{c['_slug']}/">← Ver todos los de {e(c["nombre"])}</a></p>
    </div>
  </section>"""
    desc = f'{nombre_marca}. {p["descripcion"]} Pide por Instagram en BlankSquid, Monterrey.'
    return pagina(nombre_marca, desc, root, cuerpo, js_extra="js/producto.js", clase_body="pg-producto")


def minis_carrito(cats, root):
    """Miniatura de cada producto para el carrito (Diego, 13-dic-2026): foto chica del producto o, si no
    tiene, el ícono de su categoría; y la foto de cada variante cuando existe. Va como JSON en la página."""
    mapa = {}
    for c in cats:
        for p in c["productos"]:
            info = FOTOS_FUENTES.get(p["slug"])
            src = info["mini"] if info and p.get("foto") else icono_rel(c)
            item = {"src": root + src if src else "", "foto": bool(info and p.get("foto"))}
            var = {n: root + v["mini"] for n, v in VARIANTES_FUENTES.get(p["slug"], {}).items() if v.get("mini")}
            if var:
                item["v"] = var
            mapa[p["slug"]] = item
    return json.dumps(mapa, ensure_ascii=False, separators=(",", ":"), sort_keys=True).replace("<", "\\u003c")


def pagina_cotizacion(cats):
    """Lista de cotización: el cliente junta varios productos y manda un solo mensaje por Instagram.
    La lista vive solo en el navegador del cliente (localStorage); sin precios, pagos ni checkout."""
    root = "../"
    cuerpo = f"""  <section class="pag-cab dark">
    <div class="wrap">
      {migas(root, [("Inicio", root), ("Mi carrito", None)])}
      <h1 class="pag-h1">Mi carrito</h1>
      <p class="intro">Junta aquí los productos que quieres cotizar y mándanos la lista completa en un solo mensaje por Instagram.</p>
    </div>
  </section>

  <section class="section light pag-lista">
    <div class="wrap">
      <div class="cot" data-cot>
        <script type="application/json" data-cot-minis>{minis_carrito(cats, root)}</script>
        <div class="cot__vacia" data-cot-vacia>
          <img class="cot__vacia-img" src="{root}img/ilustraciones/carrito-vacio.webp" width="640" height="604" decoding="async" alt="Blank sentado en el baño leyendo el periódico">
          <p class="cot__vacia-t">¿Tú qué haces aquí? ¡Regresa a la tienda!</p>
          <a class="btn btn--primary" href="{root}#catalogo">Ir a la tienda</a>
        </div>
        <ul class="cot__lista" data-cot-lista hidden></ul>
        <div class="cot__acciones" data-cot-acciones hidden>
          <a class="btn btn--primary btn-ig" href="{DM}" rel="noopener" data-cot-enviar>Pedir cotización por Instagram</a>
          <button class="btn btn--ghost-dark" type="button" data-cot-vaciar>Vaciar lista</button>
          <p class="toast" role="status" aria-live="polite" data-cot-toast hidden></p>
          <details class="texto-pedido" data-cot-texto-wrap><summary>Ver el texto de la cotización</summary><textarea readonly rows="8" data-cot-texto aria-label="Texto de la cotización"></textarea></details>
        </div>
        <noscript><p class="cot__vacia">Para usar la lista de cotización activa JavaScript, o pide cada producto con su botón «Pedir por Instagram».</p></noscript>
      </div>
      <section class="pedido" aria-labelledby="pedido-t">
        <h2 id="pedido-t" class="pedido__t">Cómo funciona</h2>
        <ol class="pedido__pasos">
          <li>En cada producto elige la opción y la cantidad, y toca <strong>Agregar al carrito</strong>.</li>
          <li>Aquí revisa la lista: cambia cantidades o quita lo que no quieras.</li>
          <li>Toca <strong>Pedir cotización por Instagram</strong>: copiamos la lista y se abre el chat de @blanksquid.tats.</li>
          <li>Pega el texto en el chat y envíalo. Te respondemos con la cotización y la disponibilidad.</li>
        </ol>
        <p class="pedido__nota">No hay pagos en línea: todo se cotiza y se confirma por mensaje. La lista se guarda solo en este navegador.</p>
      </section>
      <div class="pag-pie">
        <a class="btn btn--ghost-dark" href="{root}#catalogo">Seguir viendo el catálogo</a>
      </div>
    </div>
  </section>"""
    return pagina("Mi carrito", "Junta varios productos y pide tu cotización en un solo mensaje por Instagram. BlankSquid, Monterrey.", root, cuerpo, clase_body="pg-cotizacion")


PROHIBIDO_HTML = re.compile(r"\$|\bMXN\b|\bUSD\b|tentativ|\[DUDA|/workspace|\bSKU\b|Comprar ahora|\b\d(?:[.,]\d)? de 5\b|\bREACH\b", re.I)


def revisar_html_producto(rel, texto):
    vis = re.sub(r"<[^>]+>", " ", re.sub(r"<svg.*?</svg>", "", texto, flags=re.S))
    m = PROHIBIDO_HTML.search(vis)
    if m:
        err(f"{rel} trae texto no permitido: {m.group(0)!r}")
    m = CLAIMS.search(vis)
    if m and not (VEGAN.fullmatch(m.group(0)) and "spirit" in rel):
        err(f"{rel} trae una afirmación sanitaria/regulatoria: {m.group(0)!r}")
    if "Pedir por Instagram" not in texto or "Aún no hay opiniones" not in texto or "Agregar al carrito" not in texto:
        err(f"{rel} no trae el botón «Pedir por Instagram», el de «Agregar al carrito» o el bloque de opiniones")



# ---------------------------------------------------------------- escritura / comprobación
def revisar_variantes_registradas():
    """Toda foto de variante registrada en data/fotos_fuentes.json debe existir (grande y miniatura)."""
    for slug, d in VARIANTES_FUENTES.items():
        for nombre, v in d.items():
            for k in ("archivo", "mini"):
                if not (RAIZ / v[k]).is_file():
                    err(f"falta la foto de variante {v[k]} ({slug} · {nombre}) registrada en data/fotos_fuentes.json")


def construir(datos):
    revisar_variantes_registradas()
    cats = validar(datos)
    archivos = {}
    todos = {p["slug"]: (c, p) for c in cats for p in c["productos"]}
    for c in cats:
        archivos[f"categoria/{c['_slug']}/index.html"] = pagina_categoria(c, cats)
        for p in c["productos"]:
            rel = f"producto/{p['slug']}/index.html"
            archivos[rel] = pagina_producto(c, p, cats, todos)
            revisar_html_producto(rel, archivos[rel])
    archivos["cotizacion/index.html"] = pagina_cotizacion(cats)
    return cats, archivos


NOTA_RE = re.compile(r'\n      <p class="cat-nota">.*?</p>', re.S)


def nuevo_index(texto, cats):
    patron = re.compile(re.escape(INICIO) + r".*?" + re.escape(FIN), re.S)
    if not patron.search(texto):
        err("no encontré los marcadores catalogo:inicio / catalogo:fin en index.html")
    nuevo = patron.sub(lambda _: f"{INICIO}\n{bloque_inicio(cats)}\n      {FIN}", texto)
    nuevo = NOTA_RE.sub("", nuevo)  # la nota «tentativa» de la v4 ya no va
    return nuevo


class Enlaces(HTMLParser):
    def __init__(self):
        super().__init__()
        self.refs = []
        self.ids = set()

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if "id" in a:
            self.ids.add(a["id"])
        for k in ("href", "src"):
            if k in a and a[k]:
                self.refs.append((tag, k, a[k]))


def revisar_enlaces(rutas_html):
    """Cada href/src interno debe existir (y cada #ancla, estar en su página)."""
    cache = {}

    def analiza(ruta):
        if ruta not in cache:
            p = Enlaces()
            p.feed(ruta.read_text(encoding="utf-8"))
            cache[ruta] = p
        return cache[ruta]

    problemas = []
    for rel, texto in rutas_html.items():
        ruta_pag = (RAIZ / rel)
        p = Enlaces()
        p.feed(texto)
        cache[ruta_pag] = p
        for tag, k, ref in p.refs:
            if re.match(r"^(https?:|mailto:|tel:|data:)", ref):
                continue
            ruta_ref, _, ancla = ref.partition("#")
            ruta_ref = ruta_ref.split("?")[0]
            destino = ruta_pag if ruta_ref == "" else (ruta_pag.parent / ruta_ref).resolve()
            if not destino.is_relative_to(RAIZ.resolve()):
                problemas.append(f"{rel}: {ref} sale del sitio")
                continue
            if ref.split("#")[0].split("?")[0].endswith("/") or (destino.suffix == "" and not destino.is_file()):
                destino = destino / "index.html"
            if not (destino.is_file() or rel_a(destino) in rutas_html):
                problemas.append(f"{rel}: enlace roto {ref}")
                continue
            if ancla and destino.suffix == ".html":
                clave = rel_a(destino)
                if clave in rutas_html:
                    if destino not in cache:
                        q = Enlaces(); q.feed(rutas_html[clave]); cache[destino] = q
                elif destino not in cache:
                    analiza(destino)
                if ancla not in cache[destino].ids:
                    problemas.append(f"{rel}: la ancla #{ancla} no existe en {ref.split('#')[0] or rel}")
    return problemas


def rel_a(ruta):
    return str(Path(ruta).resolve().relative_to(RAIZ.resolve()))


def reportar():
    if faltantes:
        print("Íconos faltantes (no están en img/iconos/nuevos/ ni en img/iconos/): " + ", ".join(faltantes))
    else:
        print("Íconos faltantes: ninguno")
    if provisionales:
        print("Respaldo provisional usado: " + ", ".join(sorted(set(provisionales))))


def obsoletos():
    """Páginas generadas que ya no corresponden a ningún dato."""
    return None


def main():
    datos = json.loads((RAIZ / "data" / "catalogo.json").read_text(encoding="utf-8"))
    cats, archivos = construir(datos)
    ruta_index = RAIZ / "index.html"
    texto = ruta_index.read_text(encoding="utf-8")
    nuevo = nuevo_index(texto, cats)
    if TENTATIVO.search(nuevo):
        err("index.html todavía contiene la palabra «tentativo/a»")
    todo = dict(archivos)
    todo["index.html"] = nuevo
    problemas = revisar_enlaces(todo)
    if problemas:
        print(f"ERROR: enlaces o anclas rotos ({len(problemas)}):")
        for p in sorted(set(problemas))[:15]:
            print("  - " + p)
        sys.exit(1)
    # Páginas sobrantes (generadas antes y ya sin datos)
    esperados = set(archivos)
    sobran = []
    for carpeta in ("categoria", "producto"):
        base = RAIZ / carpeta
        if base.is_dir():
            for d in sorted(p for p in base.iterdir() if p.is_dir()):
                if f"{carpeta}/{d.name}/index.html" not in esperados:
                    sobran.append(d)
    # (fotos opcionales no se tocan)
    if "--check" in sys.argv:
        desfasados = []
        if nuevo != texto:
            desfasados.append("index.html")
        for rel, contenido in archivos.items():
            f = RAIZ / rel
            if not f.is_file() or f.read_text(encoding="utf-8") != contenido:
                desfasados.append(rel)
        desfasados += [rel_a(d) + "/ (sobra)" for d in sobran]
        if desfasados:
            print(f"ERROR: desfasado respecto a data/catalogo.json ({len(desfasados)}): " + ", ".join(desfasados[:8]) + (" …" if len(desfasados) > 8 else ""))
            print("Corre: python3 scripts/generar_catalogo.py")
            sys.exit(1)
        print(f"OK: index.html, {len(cats)} categorías, {len(archivos) - len(cats) - 1} productos y la lista de cotización coinciden con data/catalogo.json (enlaces internos revisados)")
        reportar()
        return
    for d in sobran:
        shutil.rmtree(d)
    escritos = 0
    for rel, contenido in archivos.items():
        f = RAIZ / rel
        f.parent.mkdir(parents=True, exist_ok=True)
        if not f.is_file() or f.read_text(encoding="utf-8") != contenido:
            f.write_text(contenido, encoding="utf-8")
            escritos += 1
    if nuevo != texto:
        ruta_index.write_text(nuevo, encoding="utf-8")
        escritos += 1
    print(f"{escritos} archivos escritos; {len(cats)} categorías, {len(archivos) - len(cats) - 1} productos y la lista de cotización; {len(sobran)} páginas sobrantes borradas")
    reportar()


if __name__ == "__main__":
    main()
