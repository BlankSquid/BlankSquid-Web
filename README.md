# BlankSquid — inicio (homescreen)

Sitio estático de una sola página de BlankSquid, la distribuidora de insumos para tatuaje de Diego en Monterrey. HTML + CSS propio, un JS de ~20 líneas (menú móvil), sin build, mobile-first, sin precios, sin pagos, sin formulario, sin analítica y sin cookies ni scripts de terceros.

- Diseño aprobado (Skin): `/workspace/knowledge/skin/entregas/web-inicio-2026-11/`
- Textos aprobados (Echo): `/workspace/knowledge/marketing/web/2026-11-26_homescreen_blanksquid.md`
- Logos y fuentes oficiales: `/workspace/knowledge/skin/marca/extraido/`
- **Estado:** borrador público con el ajuste v2 (amarillo + íconos) en https://borrador--blanksquid.netlify.app (sitio `blanksquid`, equipo BlankSquid.co). Sin login de visitante. **No hay deploy de producción.**

## Estructura

```
index.html            inicio (catálogo generado entre marcadores desde data/catalogo.json)
404.html  robots.txt  og-image.png  favicon-32.png  apple-touch-icon.png  icon-512.png
css/estilos.css       estilos (tokens, breakpoints 768 y 1120 px)
js/menu.js            único JS: menú móvil
data/catalogo.json    categorías editables, SIN precios
fonts/                Barlow Condensed 700 y Montserrat 400/600 (WOFF2, subset latino) + licencias OFL
img/logos/            SVG oficiales (secundario en header, principal en pie, Blank en hero)
img/ilustraciones/    poses de Blank (WebP, de Skin)
scripts/              preview.sh, generar_catalogo.py, captura.mjs
capturas/             capturas de página completa a 390 y 1280 px
netlify.toml          publish dir y encabezados
```

## Ver en local

```bash
cd /workspace/projects/blanksquid-web
python3 -m http.server 8765      # http://127.0.0.1:8765/
```

## Editar categorías

1. Edita `data/catalogo.json` (campos `id`, `nombre`, `descripcion`, `imagen` [reservado, sin uso], `icono` [SVG en `img/iconos/`], `orden`, `visible`). **Sin precios, SKU, marcas ni afirmaciones sanitarias.**
2. Corre `python3 scripts/generar_catalogo.py` (v4: campos opcionales `iconos`, `productos`, `marcas`; `mostrar_marcas` true/false en el JSON, por defecto false; `--con-marcas`/`--sin-marcas` solo para esa corrida) (reescribe el bloque entre `<!-- catalogo:inicio -->` y `<!-- catalogo:fin -->` en `index.html`; rechaza campos de precio). `--check` verifica que no esté desfasado.
3. Haz commit de `data/catalogo.json` e `index.html`.

## Cambiar el destino de «Cotiza por DM» (cuando Diego pase el número de WhatsApp)

Hoy todos los CTA de cotizar van a `https://ig.me/m/blanksquid.tats` (DM de Instagram), como dicen el texto de Echo y el diseño de Skin. El número de WhatsApp **no existe aún**. Cuando Diego lo pase:

1. Reemplaza en `index.html` los 4 `href="https://ig.me/m/blanksquid.tats"` por `https://wa.me/52<10 dígitos>?text=<mensaje codificado>`.
2. Cambia las etiquetas «Cotiza por DM» y los textos «por DM» con el copy que apruebe Echo (hoy el copy habla de DM).
3. Nunca pongas un `wa.me` inventado.

## Preview en Netlify (solo con el sí de Diego)

El sitio `blanksquid` (ID `e2215a0b-9193-41eb-8f8b-c5c03c7af798`) ya existe y esta carpeta está ligada (2026-11-26, con el sí de Diego vía Mate). Para nuevos borradores usa `./scripts/preview.sh --alias=borrador` (URL estable).

1. **Crear/ligar el sitio** (`netlify init`, `sites:create` o `link`) necesita el sí explícito de Diego. Costo: $0 MXN en plan Free (equipo BlankSquid.co).
2. Con el sitio ligado, la primera vista previa (borrador, 0 créditos, sin dominio):

```bash
./scripts/preview.sh
```

   Verifica que el catálogo esté sincronizado, copia solo los archivos del sitio a `.netlify-publish/` y corre `netlify deploy --dir=.netlify-publish` **sin `--prod`**. El script rechaza `--prod`, `-p` y `--prod-if-unlocked`, y se detiene si no hay sitio ligado.
3. Producción (`--prod`) está prohibida en este flujo y requiere un sí aparte de Diego cada vez. No ligues GitHub para auto-publicar en `main`.

## Verificación hecha (2026-11-26)

- Lighthouse 13.6.0 con chrome-headless-shell 158.0.8127.36, ajuste v2: en local (http.server) móvil y escritorio 100/100/100/66; en el alias del borrador, móvil 95/100/100/66 y escritorio 100/100/100/66 (SEO 66 por `noindex`). Ver DECISIONES.
- Sin desbordes horizontales a 360, 390, 768, 1280 y 1440 px; las 3 fuentes cargan desde `fonts/`.
- Sin precios, sin formularios, sin scripts ni fuentes de terceros, sin secretos.
- Capturas (ajuste v2, página completa): `capturas/2026-11-27_inicio_390.png`, `capturas/2026-11-27_inicio_1280.png`. Se regeneran con `node scripts/captura.mjs http://127.0.0.1:8765/index.html <ancho> <salida.png>`.

## Fuera de alcance (siguiente fase)

Catálogo completo como página propia, ficha de producto, contacto, aviso de privacidad, blog, tienda, dominio propio, publicar como producción y conectar HubSpot CRM (el contenedor `#hubspot-placeholder` ya existe, vacío y oculto).
