#!/usr/bin/env python3
"""Fotos por variante (v11). Lee el manifest de Sumi en /workspace/knowledge/sumi/fotos_variantes/
si existe, convierte cada foto con Pillow (máx. 1200 px + miniatura de 160 px) a
img/productos/variantes/<slug>/<variante>.webp y registra fuentes en data/fotos_fuentes.json → "variantes".
No toca data/catalogo.json: el generador une las fotos a las opciones al generar.

Formato esperado del manifest (manifest.json en esa carpeta), dos formas aceptadas:
  A) {"<slug>": {"<nombre exacto de la variante>": {"archivo": "<ruta relativa a la carpeta>",
                 "fuente_imagen": "https://…", "pagina_producto": "https://…", "tipo_fuente": "oficial"}}}
  B) [{"slug": "…", "variante": "…", "archivo": "…", "fuente_imagen": "…", "pagina_producto": "…", "tipo_fuente": "…"}]
Si no hay manifest.json, se aceptan archivos sueltos <slug>/<variante>.<ext> o <slug>__<variante>.<ext>,
donde <variante> es el nombre de la variante en minúsculas, sin acentos y con guiones.
Uso: python3 scripts/fotos_variantes.py [--solo slug1,slug2]"""
import json
import re
import sys
import unicodedata
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
ORIGEN = Path("/workspace/knowledge/sumi/fotos_variantes")
DESTINO = RAIZ / "img" / "productos" / "variantes"
FUENTES = RAIZ / "data" / "fotos_fuentes.json"
EXT = {".jpg", ".jpeg", ".png", ".webp", ".gif"}
# Llaves del manifest de Sumi que no son slugs del catálogo (slugs nuevos cancelados el 12-dic 13:00).
ALIAS = {"eternal-colores-base": "colores-sueltos-eternal-ink"}


def clave(s):
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode()
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")


def opciones_por_slug():
    cat = json.loads((RAIZ / "data" / "catalogo.json").read_text(encoding="utf-8"))
    out = {}
    for c in cat["categorias"]:
        for p in c["productos"]:
            if p.get("opciones"):
                out[p["slug"]] = [i["nombre"] for g in p["opciones"]["grupos"] for i in g["items"]]
    return out


def entradas(ops):
    """[(slug, variante_clave_o_nombre, archivo, meta)]"""
    res = []
    man = ORIGEN / "manifest.json"
    if man.is_file():
        m = json.loads(man.read_text(encoding="utf-8"))
        if isinstance(m, dict) and isinstance(m.get("variantes"), (dict, list)):
            m = m["variantes"]
        if isinstance(m, dict):
            for slug, d in m.items():
                if not isinstance(d, dict):
                    continue
                for var, info in d.items():
                    if isinstance(info, str):
                        info = {"archivo": info}
                    if isinstance(info, dict) and info.get("archivo"):
                        res.append((slug, var, info["archivo"], info))
        elif isinstance(m, list):
            for x in m:
                if isinstance(x, dict) and x.get("slug") and x.get("variante") and x.get("archivo"):
                    res.append((x["slug"], x["variante"], x["archivo"], x))
        return res, "manifest.json"
    for f in sorted(ORIGEN.rglob("*")):
        if f.suffix.lower() not in EXT or not f.is_file():
            continue
        rel = f.relative_to(ORIGEN)
        if len(rel.parts) == 2:
            res.append((rel.parts[0], f.stem, str(rel), {}))
        elif len(rel.parts) == 1 and "__" in f.stem:
            slug, var = f.stem.split("__", 1)
            res.append((slug, var, str(rel), {}))
    return res, "archivos sueltos"


def main():
    fuentes = json.loads(FUENTES.read_text(encoding="utf-8"))
    if not ORIGEN.is_dir():
        print(f"{ORIGEN} no existe todavía: sin fotos de variante (se usan los respaldos).")
        return
    from PIL import Image
    ops = opciones_por_slug()
    lista, modo = entradas(ops)
    lista = [(ALIAS.get(slug, slug), var, arch, meta) for slug, var, arch, meta in lista]
    # --solo slug1,slug2: procesa solo esos productos y conserva lo ya registrado de los demás.
    solo = None
    if "--solo" in sys.argv:
        solo = set(sys.argv[sys.argv.index("--solo") + 1].split(","))
    nuevas, avisos = {}, []
    for slug, var, arch, meta in lista:
        if solo is not None and slug not in solo:
            continue
        if slug not in ops:
            avisos.append(f"{slug}: no es un producto con opciones")
            continue
        nombre = next((n for n in ops[slug] if n == var), None) or next((n for n in ops[slug] if clave(n) == clave(var)), None)
        if not nombre:
            avisos.append(f"{slug}: la variante «{var}» no coincide con ninguna opción")
            continue
        src = (ORIGEN / arch).resolve()
        if not src.is_relative_to(ORIGEN.resolve()) or not src.is_file():
            avisos.append(f"{slug}/{var}: no existe {arch}")
            continue
        im = Image.open(src)
        im.load()
        if im.mode not in ("RGB", "RGBA"):
            im = im.convert("RGBA")
        w0, h0 = im.size
        kv = clave(nombre)
        carpeta = DESTINO / slug
        (carpeta / "mini").mkdir(parents=True, exist_ok=True)

        def guarda(maxl, ruta):
            x = im.copy()
            if max(x.size) > maxl:
                x.thumbnail((maxl, maxl), Image.LANCZOS)
            x.save(ruta, "WEBP", quality=80, method=3)
            return x.size
        g = guarda(1200, carpeta / f"{kv}.webp")
        t = guarda(160, carpeta / "mini" / f"{kv}.webp")
        nuevas.setdefault(slug, {})[nombre] = {
            "archivo": f"img/productos/variantes/{slug}/{kv}.webp",
            "mini": f"img/productos/variantes/{slug}/mini/{kv}.webp",
            "ancho": g[0], "alto": g[1], "mini_ancho": t[0], "mini_alto": t[1], "chica": max(w0, h0) < 600,
            "fuente_imagen": meta.get("fuente_imagen", ""), "pagina_producto": meta.get("pagina_producto", ""),
            "tipo_fuente": meta.get("tipo_fuente", ""), "original": f"{w0}x{h0}",
        }
    if solo is not None:
        previas = dict(fuentes.get("variantes", {}))
        previas.update(nuevas)
        nuevas = previas
    fuentes["variantes"] = nuevas
    FUENTES.write_text(json.dumps(fuentes, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"Fotos de variante ({modo}): {sum(len(v) for v in nuevas.values())} en {len(nuevas)} productos")
    for a in avisos:
        print("  aviso:", a)


if __name__ == "__main__":
    main()
