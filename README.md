# BlankSquid — base local del homescreen

Andamiaje del inicio (una sola página) de BlankSquid, la distribuidora de insumos para tatuaje de Diego en Monterrey. **No es el diseño final ni el sitio oficial.** La página definitiva se programa cuando Mate apruebe el diseño de Skin (orden: Echo → Skin → Dexter).

Carpeta: `/workspace/projects/blanksquid-web/`

## Qué hay ahora

- `index.html`: placeholder del homescreen (hueco del logo, hero, grid de categorías desde datos, botones «Cotiza por WhatsApp»).
- `data/catalogo.json`: categorías editables, **sin precios**.
- `data/contacto.json`: único lugar del número de WhatsApp (hoy vacío).
- Hueco inerte de HubSpot en `index.html` (`#hubspot-placeholder`). No se carga ningún script de HubSpot.
- `scripts/preview.sh`: sube un **borrador** a Netlify, nunca `--prod`.

## Cómo verlo en local

Desde esta carpeta:

```bash
python3 -m http.server 8765
```

Abre <http://127.0.0.1:8765/>. El grid se pinta con un JS mínimo a partir de `data/catalogo.json`; hay que servirlo por HTTP (no como `file://`).

## Cómo editar categorías

1. Abre `data/catalogo.json`.
2. Campos: `id`, `nombre`, `descripcion`, `imagen`, `orden`, `visible`.
3. **No agregues precios, SKU, marcas concretas ni afirmaciones sanitarias.**
4. Para ocultar una categoría, pon `"visible": false`.
5. Recarga la página local.

## Cómo poner el número de WhatsApp (cuando Diego lo pase)

1. En `data/contacto.json`, deja `whatsapp` con el número en formato internacional, sin `+` ni espacios (México: `52` + 10 dígitos).
2. Recarga. Los botones dejarán de mostrar `[PENDIENTE: número WhatsApp]` y usarán `https://wa.me/<número>?text=…`.
3. Mientras el campo esté vacío, los botones apuntan a `#` y no inventan un `wa.me`.

## Preview en Netlify (solo con el sí de Diego)

1. **Crear o ligar el sitio** (`netlify init`, `sites:create` o `link`) necesita el sí explícito de Diego. Costo: $0 MXN en el plan Free. No se ha hecho.
2. Con el sitio ya ligado, el comando de la **primera vista previa** (borrador, 0 créditos, sin dominio de pago) es:

```bash
./scripts/preview.sh
```

Eso ejecuta `netlify deploy --dir=<carpeta temporal con el sitio>`, **sin** `--prod`. El script se niega a correr si le pasas `--prod`, `-p` o `--prod-if-unlocked`, o si todavía no hay un sitio ligado.

3. Publicar a producción (`netlify deploy --prod`) está prohibido en este flujo y necesita un sí aparte de Diego cada vez.

No conectes el repo a Netlify para auto-publicar en `main` (cada push gastaría 15 créditos de producción).

## Fuera de alcance (siguiente fase)

Catálogo completo como página propia, ficha de producto, contacto, aviso de privacidad, blog, tienda, dominio propio, publicar como producción y conectar HubSpot CRM.

## Capturas

En `capturas/`, tomadas en local el 2026-11-26 (America/Mexico_City):

- `2026-11-26_inicio_390.png` (móvil, 390 px de ancho)
- `2026-11-26_inicio_1280.png` (escritorio, 1280 px de ancho)
