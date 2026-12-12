#!/usr/bin/env python3
"""Aplica las fichas verificadas de Sumi (2026-12-12) a data/catalogo.json (v6).

Fuentes (de solo lectura):
  /workspace/knowledge/sumi/fichas_productos.json      fichas por slug (estado, nombre oficial, specs, fuente…)
  /workspace/knowledge/sumi/complementarios_colores.md  complementarios (máx. 2) y listas de colores/variantes
Decisiones de Diego (2026-12-12): aplicar TODAS las correcciones de revision_json; Empire y Clean
Cosmetics se quedan con «Pregunta por detalles»; «Vegan» se queda en Spirit; se muestran los colores
retirados sin insignia. Este script es de un solo uso y queda como registro de cómo se armó la v6.
No inventa nada: lo que trae [DUDA], está vacío o es «sin verificar» se omite y el sitio muestra
«Pregunta por detalles». También escribe data/correcciones_2026-12-12.md con lo aplicado.
Uso: python3 scripts/aplicar_fichas_sumi.py"""
import json
import re
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
SUMI = Path("/workspace/knowledge/sumi")
ESTADOS = {"verificado": "verificada", "parcial": "parcial", "generico": "generica", "sin_verificar": "sin_verificar"}

def it(*nombres):
    return [{"titulo": "", "items": [{"nombre": n} for n in nombres]}]

# Correcciones curadas a mano a partir de revision_json (nombre, tipo, marca, variantes, modelos, opciones).
O = {
 "cartuchos-para-tatuar-kwadron": dict(nombre="KWADRON Cartridge System", tipo="Cartuchos para tatuar",
     variantes=["configuración (por ejemplo TRL, ERL, RSMT o RLLT)", "calibre"], modelos=None,
     presentaciones=["Por pieza", "Calibres vistos: 0.30 mm y 0.35 mm"]),
 "cartuchos-craft-cheyenne": dict(nombre="Cheyenne Craft Cartridges", tipo="Cartuchos para tatuar", modelos=None,
     variantes=["línea", "configuración", "caja de 10 o de 20"],
     opciones=dict(etiqueta="Línea", grupos=it("Liner Craft", "Shader Craft", "Magnum Craft", "Magnum Softedge Craft"))),
 "cartuchos-safety-cheyenne": dict(nombre="Cheyenne Safety Cartridges", tipo="Cartuchos para tatuar", modelos=None,
     variantes=["línea", "configuración", "caja de 10 o de 20"],
     opciones=dict(etiqueta="Línea", grupos=it("Liner SLT", "Liner MT", "Open Liner SLT", "Power Liner SLT", "Shader LT", "Shader MT", "Magnum LT", "Magnum Softedge LT", "Magnum Softedge TX LT"))),
 "cartuchos-para-tatuar-bishop-da-vinci": dict(modelos=None, variantes=["configuración", "calibre"]),
 "cartuchos-para-tatuar-empire": dict(modelos=None, variantes=["configuración", "calibre"]),
 "cartuchos-para-tatuar-emalla": dict(nombre="EMALLA Tattoo Cartridge Needles", tipo="Cartuchos para tatuar", modelos=None,
     variantes=["serie", "configuración", "calibre"],
     opciones=dict(etiqueta="Serie", grupos=it("Eliot", "Eliot Pro", "Evol", "Eliot Fineline"))),
 "cartuchos-para-tatuar-dragonhawk-mast": dict(nombre="Mast Tattoo Cartridge Needles", tipo="Cartuchos para tatuar", marca="Mast (Dragonhawk)", modelos=None,
     variantes=["línea", "configuración", "calibre"],
     opciones=dict(etiqueta="Línea", grupos=it("Mast Ledge Pro", "Mast Hyperink", "Mast Ocean Heart", "Mast Ocean Heart Titanium", "Mast Tattoo"))),
 "agujas-de-barra-kingpin": dict(nombre="Kingpin Pre-Made Needles", tipo="Agujas de barra", variantes=["acabado", "configuración", "calibre"],
     opciones=dict(etiqueta="Acabado", grupos=it("Pulido (Polished)", "Texturizado (Textured)"))),
 "agujas-de-barra-dragonhawk": dict(nombre="Dragonhawk Tattoo Needles", tipo="Agujas de barra", variantes=["configuración", "calibre"]),
 "guantes-de-nitrilo-ambiderm": dict(nombre="Guante Nitrilo Ambiderm", tipo="Guantes de nitrilo", variantes=["talla", "color"]),
 "guantes-de-nitrilo-gorilla": dict(nombre="Gorilla Black Nitrile Exam Gloves – Heavyweight", tipo="Guantes de nitrilo", marca="Gorilla Glove",
     variantes=["talla"], opciones=dict(etiqueta="Talla", grupos=it("XS", "S", "M", "L", "XL"))),
 "cubre-maquina-y-cubre-clip-cord-tatsoul": dict(nombre="Clip Cord Sleeves y bolsas para pen con cable", tipo="Cubre clip cord y bolsa para máquina", marca="TATSoul",
     variantes=["pieza"], opciones=dict(etiqueta="Pieza", grupos=it("TATSoul Clip Cord Sleeves (125 piezas)", "Jet Black Supply Corded Pen Machine Bags (200 piezas)"))),
 "grips-desechables-cheyenne": dict(nombre="Cheyenne Disposable Grips", tipo="Grips desechables", variantes=["tamaño"],
     opciones=dict(etiqueta="Tamaño", grupos=it("Ergo One Inch", "Ergo Round", "Ergo Long"))),
 "papel-transfer-termico-spirit": dict(nombre="reproFX Spirit Thermal Tattoo Transfer Paper", tipo="Papel transfer térmico", marca="reproFX Spirit",
     variantes=["versión", "cantidad de cajas"], opciones=dict(etiqueta="Versión", grupos=it("Classic", "Vegan", "Green"))),
 "papel-transfer-termico-dragonhawk": dict(nombre="Dragonhawk Transfer Stencil Paper", tipo="Papel transfer térmico", variantes=["paquete"],
     opciones=dict(etiqueta="Paquete", grupos=it("15 hojas", "25 hojas", "50 hojas", "100 hojas"))),
 "gel-de-stencil-stencil-stuff": dict(nombre="Stencil Stuff Tattoo Stencil Application Solution", tipo="Solución para stencil", variantes=["presentación"]),
 "gel-de-stencil-electrum": dict(nombre="Electrum Premium Tattoo Stencil Primer", tipo="Primer para stencil", variantes=["presentación"],
     opciones=dict(etiqueta="Presentación", grupos=it("2 oz", "4 fl oz / 120 mL"))),
 "gel-de-stencil-spirit": dict(nombre="Spirit Transfer Cream", tipo="Crema de transferencia para stencil", marca="reproFX Spirit",
     variantes=["versión", "tamaño (1, 2, 4 u 8 oz)"], opciones=dict(etiqueta="Versión", grupos=it("Classic", "Green", "Vegan"))),
 "green-soap-tattoo-goo": dict(nombre="Jabón de aftercare Tattoo Goo", tipo="Jabón de aftercare (cuidado posterior)", variantes=["cantidad"], mover_antes="butter-para-tatuaje-hustle-butter"),
 "desinfectante-de-superficies-madacide": dict(nombre="MadaCide-FD", tipo="Desinfectante de superficies", marca="Mada Medical", variantes=["presentación"],
     opciones=dict(etiqueta="Presentación", grupos=it("Spray de 32 oz", "1 galón", "2.5 galones", "5 galones", "55 galones"))),
 "pelicula-segunda-piel-saniderm": dict(nombre="Saniderm Artist Roll", tipo="Película segunda piel", variantes=["cantidad de rollos"]),
 "pelicula-segunda-piel-dermalize": dict(nombre="Dermalize Pro, Phantom y Total Black", tipo="Película segunda piel", variantes=["línea", "rollo u hojas precortadas"],
     opciones=dict(etiqueta="Línea", grupos=it("Dermalize Pro", "Dermalize Phantom", "Dermalize Total Black")),
     presentaciones=["Pro: rollo y hojas precortadas de 15 x 10 cm (paquete de 5)", "Phantom: paquete de 7 hojas de 15 x 10 cm", "Total Black: rollo de 15 cm x 10 m y hojas de 10 x 15 cm"]),
 "butter-para-tatuaje-hustle-butter": dict(nombre="Hustle Butter Deluxe Tattoo Balm", tipo="Butter para tatuaje", variantes=["cantidad"]),
 "butter-para-tatuaje-mad-rabbit": dict(nombre="Mad Rabbit Tattoo Balm", tipo="Bálsamo para tatuaje (cuidado posterior)", variantes=["aroma", "cantidad"]),
 "butter-para-tatuaje-tattoo-goo": dict(nombre="Tattoo Goo Pro Process Butter", tipo="Butter para tatuaje", variantes=["presentación"],
     opciones=dict(etiqueta="Presentación", grupos=it("Pro Process Butter", "Pro Butter Single Use Packs (caja de 50)"))),
 "piel-sintetica-reelskin": dict(nombre="ReelSkin Synthetic Tattoo Practice Skin", tipo="Piel sintética", marca="ReelSkin", variantes=["tamaño", "tono", "cantidad"],
     opciones=dict(etiqueta="Tamaño", grupos=it("Small", "Medium", "Large"))),
 "piel-sintetica-a-pound-of-flesh": dict(nombre="A Pound of Flesh Tattooable Synthetic Skin", tipo="Piel sintética", variantes=["forma y tamaño", "tono"],
     opciones=dict(etiqueta="Forma y tamaño", grupos=it('Canvas 11" x 17"', 'Rectangle Plaque 11" x 8.5"', "Flat Clear Canvas", "Micro Series plaques", 'PMU Flex Practice Skin 8" x 5"', "Formas 3D: brazo, mano, cara o bloque"))),
 "tinta-negra-dynamic": dict(nombre="Dynamic Black Tattoo Ink", tipo="Tinta negra", marca="Dynamic Color", variantes=["tono de negro", "presentación"],
     opciones=dict(etiqueta="Tono de negro", auto="grupos")),
 "negro-de-linea-kuro-sumi": dict(nombre="Kuro Sumi Outlining Ink", tipo="Negro de línea", variantes=["presentación"]),
 "tinta-negra-panthera": dict(nombre="Panthera Black Ink No Cap", tipo="Tinta negra", marca="Panthera Ink", variantes=["número (No Cap 01 a 04)", "presentación"],
     opciones=dict(etiqueta="Negro", grupos=it("No Cap 01", "No Cap 02", "No Cap 03", "No Cap 04"), incompleta=True, desde_colores=True)),
 "sets-de-greywash-dynamic": dict(nombre="Dynamic Greywash", tipo="Sets de greywash", marca="Dynamic Color", variantes=["set o presentación"],
     opciones=dict(etiqueta="Set", auto="entradas")),
 "sets-gray-wash-eternal-ink": dict(nombre="Eternal Ink Gray Wash Set", tipo="Sets de gray wash", variantes=["cantidad de sets"]),
 "colores-sueltos-eternal-ink": dict(nombre="Colores sueltos Eternal Ink", tipo="Tintas de color", variantes=["color", "presentación"],
     opciones=dict(etiqueta="Color", auto="grupos", incompleta=True)),
 "sets-de-color-eternal-ink": dict(nombre="Eternal Ink Standard Sets", tipo="Sets de color", variantes=["set"],
     opciones=dict(etiqueta="Set", auto="entradas")),
 "tinta-blanca-dynamic": dict(nombre="Dynamic Non Mixing Heavy White", tipo="Tinta blanca", marca="Dynamic Color", modelos=None, variantes=["presentación"],
     opciones=dict(etiqueta="Blanco", grupos=it("Dynamic Non Mixing Heavy White", "Dynamic White", "Dynamic Triple White"), desde_colores=True)),
 "tintas-de-color-fusion": dict(nombre="Fusion Tattoo Ink", tipo="Tintas de color", variantes=["color", "presentación"],
     opciones=dict(etiqueta="Color", auto="grupos", incompleta=True)),
 "tintas-de-color-radiant": dict(nombre="Radiant Colors Tattoo Ink", tipo="Tintas de color", marca="Radiant Colors", variantes=["color", "presentación (1/2, 1 o 2 oz)"],
     opciones=dict(etiqueta="Color", auto="grupos", incompleta=True)),
 "tintas-de-color-intenze": dict(nombre="INTENZE Professional Tattoo Ink", tipo="Tintas de color", variantes=["color", "presentación"],
     opciones=dict(etiqueta="Color", auto="grupos", incompleta=True)),
 "tintas-de-color-solid-ink": dict(nombre="Solid Ink", tipo="Tintas de color", variantes=["color", "presentación"],
     opciones=dict(etiqueta="Color", auto="grupos", incompleta=True)),
 "mixing-solution-dynamic": dict(nombre="Dynamic 00 Tattoo Ink Mixing Solution", tipo="Mixing solution", marca="Dynamic Color", variantes=["presentación"]),
 "maquina-para-tatuar-cheyenne": dict(nombre="Cheyenne SOL Nova Unlimited y HAWK Pen 2", tipo="Máquina para tatuar (inalámbrica)", variantes=["modelo"],
     modelos=["SOL Nova Unlimited", "SOL Nova Unlimited II", "HAWK Pen 2"],
     opciones=dict(etiqueta="Modelo", grupos=it("SOL Nova Unlimited", "SOL Nova Unlimited II", "HAWK Pen 2"))),
 "maquina-para-tatuar-fk-irons": dict(nombre="FK Irons Flux Max", tipo="Máquina para tatuar", variantes=["modelo"], modelos=["Flux Max", "ONE Adjust", "ONE Update", "Xion"],
     opciones=dict(etiqueta="Modelo", grupos=it("Flux Max", "ONE Adjust", "ONE Update", "Xion"))),
 "maquina-para-tatuar-ez": dict(nombre="EZ EvoTech y Portex Generation 2S (P2S)", tipo="Máquina para tatuar (inalámbrica)", marca="EZ Tattoo", variantes=["modelo"],
     modelos=["EvoTech", "Portex Generation 2S (P2S)"], opciones=dict(etiqueta="Modelo", grupos=it("EvoTech", "Portex Generation 2S (P2S)"))),
 "maquina-para-tatuar-bronc": dict(nombre="BRONC V2 Wireless Tattoo Pen", tipo="Máquina para tatuar (inalámbrica)", variantes=["cantidad"], modelos=["V2"]),
 "maquina-para-tatuar-dragonhawk-mast": dict(nombre="Mast Tour y Mast Fold 2 Pro", tipo="Máquina para tatuar (inalámbrica)", marca="Mast (Dragonhawk)", variantes=["modelo"],
     modelos=["Mast Tour", "Mast Fold 2 Pro"], opciones=dict(etiqueta="Modelo", grupos=it("Mast Tour", "Mast Fold 2 Pro"))),
 "mesa-o-camilla-tatsoul": dict(nombre="TATSoul Tattoo Client Chairs", tipo="Mesa o camilla", variantes=["modelo", "medidas o características que buscas"]),
 "mesa-o-camilla-comfort-soul": dict(nombre="ComfortSoul Solara Elite", tipo="Mesa o camilla", marca="ComfortSoul", variantes=["cantidad"], modelos=["Solara Elite"]),
 "fuente-de-poder-critical": dict(nombre="Baterías y bases Critical Connect", tipo="Fuente de poder o batería", marca="Critical Tattoo", variantes=["pieza", "máquina con la que la usarás"],
     opciones=dict(etiqueta="Pieza", grupos=it("Critical Connect V2 Universal Battery", "Critical Connect V2 Universal Shorty", "Critical Connect V3 Battery", "Dock Dual", "Dock Quad", "Bishop x Critical Advanced Battery Pack"))),
 "pedal-ez": dict(nombre="Pedales EZ", tipo="Pedal", marca="EZ Tattoo", variantes=["modelo"],
     opciones=dict(etiqueta="Modelo", grupos=[{"titulo": "Inalámbrico", "items": [{"nombre": "EZ Wireless Footswitch (MT)"}]}, {"titulo": "Con cable", "items": [{"nombre": "EZ Pro-design Solid Foot Switch"}, {"nombre": "EZ Delta"}]}])),
 "pedal-tatsoul": dict(nombre="TATSoul Gen 2 Premium Foot Switch", tipo="Pedal", variantes=["color"]),
 "pedal-critical": dict(nombre="Critical Connect Foot Switch", tipo="Pedal inalámbrico", marca="Critical Tattoo", variantes=["cantidad"],
     presentaciones=["Connect Foot Switch (inalámbrico)"]),
 "cable-rca-o-clip-cord-ez": dict(nombre="Cables EZ RCA y clip cord", tipo="Cable RCA o clip cord", marca="EZ Tattoo", variantes=["tipo de cable"],
     opciones=dict(etiqueta="Tipo", grupos=it("RCA en ángulo recto, 6 ft", "Clip cord, 6 ft", "Adaptador RCA ↔ jack 6.3 mm"))),
 "cable-rca-o-clip-cord-critical": dict(nombre="Critical Standard 90 degree RCA Cord", tipo="Cable RCA", marca="Critical Tattoo", variantes=["cantidad"]),
 "cartuchos-de-micropigmentacion-biomaser": dict(nombre="Biomaser Pinky, Misty y BMX Screw", tipo="Cartuchos de micropigmentación", variantes=["línea", "configuración"],
     opciones=dict(etiqueta="Línea y configuración", auto="grupos", incompleta=True, nota="Pregunta por más configuraciones")),
 "cartuchos-de-micropigmentacion-mast-pmu": dict(nombre="MAST PRO PMU Cartridge Needles", tipo="Cartuchos de micropigmentación", variantes=["línea", "configuración", "calibre"],
     opciones=dict(etiqueta="Línea", grupos=it("MAST PRO", "MAST Ocean Heart Titanium Series"))),
 "cartuchos-de-micropigmentacion-tina-davies": dict(nombre="Tina Davies PIXL Needle Cartridges", tipo="Cartuchos de micropigmentación", variantes=["configuración", "calibre"]),
 "pigmentos-para-cejas-labios-y-delineado-perma-blend": dict(nombre="Perma Blend PMU Pigments", tipo="Pigmentos para cejas, labios y correctores", variantes=["tono", "presentación"],
     opciones=dict(etiqueta="Tono", auto="grupos", incompleta=True)),
 "pigmentos-para-cejas-labios-y-delineado-tina-davies": dict(nombre="Tina Davies Pigments", tipo="Pigmentos para cejas y labios", variantes=["tono", "presentación"],
     opciones=dict(etiqueta="Tono", auto="grupos", incompleta=True)),
 "pigmentos-para-cejas-labios-y-delineado-li-pigments": dict(nombre="Li Pigments", tipo="Pigmentos para cejas, labios y delineado", variantes=["tono", "presentación"],
     opciones=dict(etiqueta="Tono", auto="grupos", incompleta=True)),
 "hojas-de-microblading-tina-davies": dict(nombre="Tina Davies Disposable Microblades", tipo="Hojas de microblading", variantes=["forma de la hoja", "cantidad"],
     opciones=dict(etiqueta="Forma", auto="grupos")),
 "maquina-para-micropigmentacion-microbeau": dict(nombre="Microbeau E.L.B., Flux Mini, Xion S y Bellar Air", tipo="Máquina para micropigmentación", variantes=["modelo"],
     modelos=["E.L.B.", "Flux Mini", "Xion S", "Bellar Air"], opciones=dict(etiqueta="Modelo", grupos=it("E.L.B.", "Flux Mini", "Xion S", "Bellar Air"))),
 "maquina-para-micropigmentacion-bronc-pmu": dict(nombre="BRONC V4 Tattoo and PMU Lightweight Pen", tipo="Máquina para micropigmentación", marca="Bronc", variantes=["carrera (3.2 o 3.5 mm)"], modelos=["V4"],
     opciones=dict(etiqueta="Carrera", grupos=it("3.2 mm", "3.5 mm"))),
}
# marcas oficiales según Sumi (solo en fichas que no son «sin verificar»)
MARCA_SUMI = {"tintas-de-color-fusion", "tintas-de-color-intenze", "tintas-de-color-solid-ink", "colores-sueltos-eternal-ink", "sets-de-color-eternal-ink", "sets-gray-wash-eternal-ink"}

DUDA = re.compile(r"\s*\[(DUDA|visto)[^\]]*\]", re.I)
URL = re.compile(r"https?://[^\s,;)]+")


def limpia(s):
    if not isinstance(s, str):
        return None
    if re.search(r"visto en URL", s, re.I):
        return None
    t = DUDA.sub("", s).strip(" ;,")
    t = re.sub(r"\s*—\s*genérico, sin ficha de fabricante", "", t).strip()
    if not t or "DUDA" in t or "/workspace" in t or "complementarios_colores" in t:
        return None
    return t


def val_spec(v):
    t = limpia(v)
    return t if t else "Pregunta por detalles"


def fuentes(lista):
    out = []
    for s in lista:
        if re.search(r"no cargó|sin contenido|DUDA", s):
            continue
        m = URL.search(s)
        if not m:
            continue
        tipo = "distribuidor" if "distribuidor" in s else ("ficha del fabricante" if "ficha del fabricante" in s else "oficial")
        out.append({"url": m.group(0).rstrip(".:"), "tipo": tipo})
    return out


def nombre_opcion(s):
    t = re.sub(r"\s*\([^)]*\)", "", s).strip(" ;,")
    return t


def opciones_auto(lineas, modo):
    grupos, vistos = [], set()
    for ln in lineas:
        ln = DUDA.sub("", ln).strip()
        if modo == "entradas":
            if ":" in ln:
                nom, inc = ln.split(":", 1)
            else:
                m = re.search(r"\(([^)]*)\)", ln)
                nom, inc = ln, (m.group(1) if m else "")
            nom = nombre_opcion(nom)
            item = {"nombre": nom}
            if inc.strip():
                item["incluye"] = inc.strip()
            if not grupos:
                grupos.append({"titulo": "", "items": []})
            grupos[0]["items"].append(item)
            continue
        titulo, cuerpo = "", ln
        m = re.match(r"^([^:]{1,70}):\s*(.+)$", ln)
        if m:
            titulo, cuerpo = nombre_opcion(m.group(1)), m.group(2)
            partes = [p for p in re.split(r",\s*", cuerpo)]
        else:
            partes = [cuerpo]
        items = []
        for p in partes:
            n = nombre_opcion(p)
            if n and (titulo, n.lower()) not in vistos and len(n) <= 60 and " como parte de " not in n:
                vistos.add((titulo, n.lower()))
                items.append({"nombre": n})
        if not items:
            continue
        if titulo:
            grupos.append({"titulo": titulo, "items": items})
        else:
            if grupos and grupos[-1]["titulo"] == "":
                grupos[-1]["items"] += items
            else:
                grupos.append({"titulo": "", "items": items})
    return grupos


def main():
    cat = json.loads((RAIZ / "data/catalogo.json").read_text(encoding="utf-8"))
    fichas = json.loads((SUMI / "fichas_productos.json").read_text(encoding="utf-8"))
    md = (SUMI / "complementarios_colores.md").read_text(encoding="utf-8")
    bloque = md.split("## JSON por slug", 1)[1].split("```json", 1)[1].split("```", 1)[0]
    comp = json.loads(bloque)
    slugs = {p["slug"] for c in cat["categorias"] for p in c["productos"]}
    assert slugs == set(fichas) == set(comp), "los slugs de Sumi no coinciden con catalogo.json"
    log = []
    for c in cat["categorias"]:
        nuevos = []
        for p in c["productos"]:
            s = fichas[p["slug"]]
            o = O.get(p["slug"], {})
            antes = {k: p.get(k) for k in ("nombre", "marca", "descripcion", "variantes", "modelos")}
            est = ESTADOS[s["estado"]]
            q = {"slug": p["slug"]}
            q["nombre"] = o.get("nombre", p["nombre"])
            q["tipo"] = o.get("tipo", p["nombre"])
            marca = o.get("marca")
            if marca is None:
                marca = s["marca"] if (p["slug"] in MARCA_SUMI) else p.get("marca", "")
            q["marca"] = marca
            q["estado"] = est
            if est == "sin_verificar":
                q["descripcion"] = f"{q['tipo']} {q['marca']}".strip() + ". Aún no confirmamos la ficha oficial de este producto: pregunta por detalles."
            else:
                q["descripcion"] = limpia(s["descripcion"]) or p["descripcion"]
            q["variantes"] = o.get("variantes", p.get("variantes", []))
            mods = o.get("modelos", p.get("modelos"))
            if mods:
                q["modelos"] = mods
            if est != "sin_verificar":
                pres = o.get("presentaciones") or [x for x in (limpia(y) for y in s["presentaciones"]) if x]
                q["presentaciones"] = pres
                q["especificaciones"] = {k: val_spec(v) for k, v in s["especificaciones"].items()}
                q["detalles"] = [x for x in (limpia(y) for y in s["detalles"]) if x]
                subs = []
                for sub in s.get("sub_entradas", []):
                    subs.append({"modelo": sub["modelo"], "especificaciones": {k: val_spec(v) for k, v in sub["especificaciones"].items()}})
                if subs:
                    q["modelos_detalle"] = subs
                if s["estado"] == "generico":
                    q["fuente"] = {"tipo": "generico", "fecha": s["verificado"], "urls": []}
                else:
                    q["fuente"] = {"tipo": "marca", "fecha": s["verificado"], "urls": fuentes(s["fuente"])}
            else:
                q["presentaciones"], q["especificaciones"], q["detalles"] = [], {}, []
            op = o.get("opciones")
            if op:
                colores = comp[p["slug"]].get("variantes")
                nuevo = {"etiqueta": op["etiqueta"]}
                if op.get("auto"):
                    nuevo["grupos"] = opciones_auto(colores["lista"], op["auto"])
                else:
                    nuevo["grupos"] = op["grupos"]
                nuevo["incompleta"] = bool(op.get("incompleta"))
                if op.get("nota"):
                    nuevo["nota"] = op["nota"]
                if colores and (op.get("auto") or op.get("desde_colores")):
                    fs = fuentes([colores["fuente"]])
                    tipo = "distribuidor" if colores.get("tipo_fuente", "").startswith("distribuidor") else "oficial"
                    if fs:
                        nuevo["fuente"] = {"url": fs[0]["url"], "tipo": tipo, "fecha": colores.get("verificado", "")}
                q["opciones"] = nuevo
            q["complementarios"] = [{"slug": x["slug"], "razon": x["razon"]} for x in comp[p["slug"]]["complementarios"]][:2]
            q["foto"] = p.get("foto", "")
            cambios = [k for k in antes if antes[k] != q.get(k)]
            revs = [r for r in s["revision_json"] if not r.startswith("Bandera") and r.strip() != "Sin cambios." and not r.startswith("[DUDA")]
            log.append((c["id"], p["slug"], est, antes, q, cambios, revs))
            nuevos.append(q)
        # reordenar (mover_antes)
        for slug, o in O.items():
            if o.get("mover_antes") and any(x["slug"] == slug for x in nuevos):
                item = next(x for x in nuevos if x["slug"] == slug)
                nuevos.remove(item)
                idx = next(i for i, x in enumerate(nuevos) if x["slug"] == o["mover_antes"])
                nuevos.insert(idx, item)
        c["productos"] = nuevos
    cat["version"] = 6
    cat["fuente"] = ("Catálogo v6 (12-dic-2026): v5 + fichas verificadas por Sumi (/workspace/knowledge/sumi/fichas_productos.json) "
                     "y complementarios/colores (/workspace/knowledge/sumi/complementarios_colores.md), con las correcciones aprobadas por Diego el 12-dic. "
                     "Marcas solo como texto, sin logos. Sin precios, SKU ni World Famous.")
    cat["nota"] = ("Fuente editable del catálogo. NO agregues precios ni SKU (opciones[].items[].precio existe en el modelo pero debe ser null hasta que Diego decida precios). "
                   "Campos de producto: slug, nombre, tipo, marca, estado (verificada/parcial/generica/sin_verificar), descripcion, variantes (lo que el cliente indica al pedir), "
                   "modelos, presentaciones, especificaciones, modelos_detalle, detalles, opciones {etiqueta, grupos[{titulo, items[{nombre, incluye?}]}], incompleta, nota?, fuente?}, "
                   "complementarios (máx. 2: slug y razón), fuente {tipo, fecha, urls[{url, tipo}]}, foto. Lo que no esté confirmado NO se escribe: el sitio muestra «Pregunta por detalles». "
                   "Después de editar, corre: python3 scripts/generar_catalogo.py")
    (RAIZ / "data/catalogo.json").write_text(json.dumps(cat, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    # registro de correcciones
    lineas = ["# Correcciones aplicadas a data/catalogo.json — 2026-12-12", "",
              "Origen: revision_json de /workspace/knowledge/sumi/fichas_productos.json. Aprobadas por Diego el 2026-12-12 («Sí, aplícalas todas»).",
              "Los slugs (URLs) no cambian, para no romper enlaces ni las referencias de Sumi.", ""]
    n_prod = 0
    for cid, slug, est, antes, q, cambios, revs in log:
        if not cambios and not revs:
            continue
        n_prod += 1
        lineas.append(f"## {slug} ({est})")
        for r in revs:
            lineas.append(f"- Sumi: {r}")
        for k in cambios:
            lineas.append(f"- {k}: {json.dumps(antes[k], ensure_ascii=False)} → {json.dumps(q.get(k), ensure_ascii=False)}")
        lineas.append("")
    (RAIZ / "data/correcciones_2026-12-12.md").write_text("\n".join(lineas) + "\n", encoding="utf-8")
    print(f"catalogo.json v6 escrito; productos con cambios: {n_prod}")


if __name__ == "__main__":
    main()
