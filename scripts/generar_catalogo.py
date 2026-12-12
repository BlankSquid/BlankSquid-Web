#!/usr/bin/env python3
"""Genera el catálogo estático de BlankSquid a partir de data/catalogo.json (v5).

Qué escribe:
  - index.html: el bloque entre los marcadores catalogo:inicio / catalogo:fin
    (tarjetas de categoría, cada una con enlace a su página).
  - categoria/<slug>/index.html: una página por categoría con la cuadrícula de productos.
  - producto/<slug>/index.html: una página por producto (descripción y cómo pedir).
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
CAMPOS_PRODUCTO = {"slug", "nombre", "marca", "descripcion", "variantes", "modelos", "foto"}
EXCLUIDAS = ("world famous",)
PRECIO_EN_TEXTO = re.compile(r"\$|\bMXN\b|\bUSD\b", re.I)
LOGO_EN_TEXTO = re.compile(r"<\s*(img|svg|picture)\b", re.I)
TENTATIVO = re.compile(r"tentativ", re.I)
CLAIMS = re.compile(r"est[eé]ril|certificad|hipoalerg|seguro para la piel|sin riesgo|antis[eé]ptic", re.I)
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
def revisar_texto(x, donde):
    if not isinstance(x, str):
        err(f"{donde} debe ser texto")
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
                revisar_texto(p[campo], f"'{campo}' del producto {ps}")
            revisar_texto(p.get("marca", ""), f"'marca' del producto {ps}")
            lista_textos(p.get("variantes", []), f"'variantes' del producto {ps}", vacia_ok=True)
            if "modelos" in p:
                lista_textos(p["modelos"], f"'modelos' del producto {ps}")
            foto = p.get("foto", "")
            if foto:
                if not re.fullmatch(r"img/productos/[a-z0-9][a-z0-9._/-]*\.(webp|jpg|jpeg|png)", foto):
                    err(f"'foto' del producto {ps} debe estar en img/productos/ y ser webp, jpg o png: {foto!r}")
                if not (RAIZ / foto).is_file():
                    err(f"no existe la foto {foto} del producto {ps}")
    return cats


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
    fragmento = re.sub(r'(src|href)="(img|css|js|fonts|blink)/', lambda m: f'{m.group(1)}="{root}{m.group(2)}/', fragmento)
    return fragmento


def trozo(texto, patron, nombre):
    m = re.search(patron, texto, re.S)
    if not m:
        err(f"no encontré {nombre} en index.html")
    return m.group(0)


def pagina(titulo, descripcion, root, cuerpo):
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
<body>
<a class="skip" href="#contenido">Saltar al contenido</a>

{header}

<main id="contenido">
{cuerpo}
</main>

{footer}

<script src="{root}js/menu.js" defer></script>
</body>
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


def recuadro_img(c, p, root):
    """Foto del producto si existe; si no, recuadro neutro con el ícono de la categoría (sin foto inventada)."""
    if p.get("foto"):
        return f'<img class="prod__foto" src="{root}{p["foto"]}" alt="{ea(p["nombre"] + (" " + p["marca"] if p.get("marca") else ""))}" loading="lazy" decoding="async">'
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


def pagina_producto(c, p):
    root = "../../"
    nombre_marca = p["nombre"] + (f' · {p["marca"]}' if p.get("marca") else "")
    marca_html = f'<p class="pp__marca"><span>Marca:</span> {e(p["marca"])}</p>' if p.get("marca") else ""
    modelos = ""
    if p.get("modelos"):
        lis = "".join(f"<li>{e(m)}</li>" for m in p["modelos"])
        modelos = f'<h2 class="pp__sub">Modelos y configuraciones</h2><ul class="pp__lista">{lis}</ul>'
    var = p.get("variantes", [])
    if var:
        frase_var = "Cantidad y, según aplique: " + ", ".join(var) + "."
    else:
        frase_var = "Cantidad."
    mensaje = f"{p['nombre']}" + (f" ({p['marca']})" if p.get("marca") else "")
    cuerpo = f"""  <section class="section light pp-sec">
    <div class="wrap">
      {migas(root, [("Inicio", root), ("Catálogo", root + "#catalogo"), (c["nombre"], f"{root}categoria/{c['_slug']}/"), (p["nombre"], None)])}
      <div class="pp">
        <div class="pp__img">{recuadro_img(c, p, root)}</div>
        <div class="pp__info">
          <p class="pp__cat"><a href="{root}categoria/{c['_slug']}/">{e(c["nombre"])}</a></p>
          <h1 class="pp__h1">{e(p["nombre"])}</h1>
          {marca_html}
          <p class="pp__desc">{e(p["descripcion"])}</p>
          {modelos}
          <a class="btn btn--primary pp__cta" href="{DM}" rel="noopener">Cotiza por DM</a>
        </div>
      </div>

      <section class="pedido" aria-labelledby="pedido-t">
        <h2 id="pedido-t" class="pedido__t">Cómo hacer tu pedido</h2>
        <ol class="pedido__pasos">
          <li>Toca <strong>Cotiza por DM</strong>: se abre el mensaje directo de Instagram de @blanksquid.tats.</li>
          <li>Escribe el producto{" y la marca" if p.get("marca") else ""}: <strong>{e(mensaje)}</strong>.</li>
          <li>Indica {e(frase_var[0].lower() + frase_var[1:])}</li>
          <li>Te respondemos por el mismo mensaje con la cotización.</li>
        </ol>
        <p class="pedido__nota">En el sitio no mostramos precios: se cotiza por mensaje.</p>
      </section>

      <p class="pag-volver"><a class="btn btn--ghost-dark" href="{root}categoria/{c['_slug']}/">← Ver todos los de {e(c["nombre"])}</a></p>
    </div>
  </section>"""
    desc = f'{nombre_marca}. {p["descripcion"]} Cotiza por DM en BlankSquid, Monterrey.'
    return pagina(nombre_marca, desc, root, cuerpo)


# ---------------------------------------------------------------- escritura / comprobación
def construir(datos):
    cats = validar(datos)
    archivos = {}
    for c in cats:
        archivos[f"categoria/{c['_slug']}/index.html"] = pagina_categoria(c, cats)
        for p in c["productos"]:
            archivos[f"producto/{p['slug']}/index.html"] = pagina_producto(c, p)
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
        print(f"OK: index.html, {len(cats)} categorías y {len(archivos) - len(cats)} productos coinciden con data/catalogo.json (enlaces internos revisados)")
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
    print(f"{escritos} archivos escritos; {len(cats)} categorías y {len(archivos) - len(cats)} productos; {len(sobran)} páginas sobrantes borradas")
    reportar()


if __name__ == "__main__":
    main()
