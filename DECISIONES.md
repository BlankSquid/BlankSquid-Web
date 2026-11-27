# Decisiones — BlankSquid web

## 2026-11-26 · Carpeta del proyecto en `/workspace/projects/blanksquid-web/`

- **Contexto:** El prompt de la página (`PROMPT_pagina_blanksquid.md`) pide entregar en `/workspace/knowledge/dexter/web-inicio-2026-11/`. El prompt de Dexter (`docs/dexter.md` §11.3) y el encargo de esta base local piden `/workspace/projects/blanksquid-web/`.
- **Opciones:** A) knowledge/dexter/… B) projects/blanksquid-web/.
- **Decisión:** B. Hay un apuntador en `/workspace/knowledge/dexter/web-inicio-2026-11/README.md`.
- **Quién:** Dexter, siguiendo el encargo de Mate para la base local.

## 2026-11-26 · Solo andamiaje, no la página final

- **Contexto:** El prompt dice que Dexter programa el inicio cuando Mate apruebe el diseño de Skin (orden Echo → Skin → Dexter). Mate pidió dejar lista la base estática y el flujo de preview, y programar la página final después de ese OK.
- **Decisión:** Homescreen placeholder, neutro, con datos reales de las fuentes y huecos `[PENDIENTE]`. No se copia un diseño inventado ni se da por terminada la programación del inicio.
- **Quién:** Dexter, siguiendo a Mate.

## 2026-11-26 · CTA de WhatsApp con marcador, no Instagram como botón principal

- **Contexto:** El supuesto por defecto del prompt (§5) apunta el CTA al DM de Instagram hasta que haya número de WhatsApp. `docs/dexter.md` §7.1 pide botones «Cotiza por WhatsApp» que, sin número, apuntan a `#` y muestran el marcador. Mate pidió esos botones con `[PENDIENTE: número WhatsApp]`.
- **Decisión:** CTA principal = «Cotiza por WhatsApp» con marcador y `href="#"`. Instagram @blanksquid.tats queda como enlace secundario. El número vive solo en `data/contacto.json`.
- **Quién:** Dexter, siguiendo a Mate y a `docs/dexter.md`.

## 2026-11-26 · Categorías solo las de summary.md / §5 del prompt

- **Contexto:** Las categorías vienen de `summary.md` (y el ejemplo del prompt): cartuchos, agujas, máquinas, guantes, tintas, ink caps, piel sintética, cubrebocas, vendas, alcohol, mesas, pedales. El plan de arranque también menciona film y papel transfer como desechables de alta rotación, pero no están en esa lista del homescreen. Los 15–20 desechables aún no los eligen Sumi y Diego.
- **Decisión:** Las 12 categorías del prompt, sin film ni papel transfer, sin productos, marcas, SKU ni precios. Sin el campo `precio`.
- **Quién:** Dexter.

## 2026-11-26 · Sin fuentes de Google ni assets oficiosos como logo

- **Contexto:** El kit pide Barlow Condensed y Montserrat. No están autoalojadas. Cargar Google Fonts sería una petición a terceros (el encargo pide no usar cookies de terceros). Los logos oficiales no están en el box. Los iconos de atajo de Skin son propuestas, no el logo oficial.
- **Decisión:** Pila de fuentes del sistema. Hueco de logo con el nombre y un `[PENDIENTE]`. No se redibuja ni se recolorea el logo. No se usan los iconos de atajo como si fueran el kit.
- **Quién:** Dexter.

## 2026-11-26 · Paleta documentada solo como base del placeholder

- **Contexto:** El prompt asume Morado Calamar #8B3DFF, pendiente de que Diego lo confirme. Skin aún no entrega el diseño.
- **Decisión:** Se usan #111111, #FFFFFF y #D9D9D9, y el acento #8B3DFF para hover y foco. No es la identidad final. `#777777` no se usa en texto chico (contraste insuficiente, kit 16-nov-2026).
- **Quién:** Dexter.

## 2026-11-26 · `robots` en noindex mientras sea borrador

- **Contexto:** El sitio no es oficial y no debe anunciarse ni indexarse.
- **Decisión:** `noindex, nofollow` en el HTML, `X-Robots-Tag` en `netlify.toml` y `Disallow: /` en `robots.txt`, hasta que Diego apruebe publicar.
- **Quién:** Dexter.

## 2026-11-26 · Publish dir y script de preview

- **Contexto:** `docs/dexter.md` pone `publish = "."` con los archivos del sitio en la raíz. Un `netlify deploy --dir=.` subiría también docs, capturas y scripts.
- **Decisión:** `netlify.toml` declara `publish = "."`. `scripts/preview.sh` copia solo `index.html`, `404.html`, `robots.txt`, `css/`, `js/`, `data/` e `img/` a `.netlify-publish/` (en `.gitignore`) y despliega esa carpeta, sin `--prod`. Si no hay sitio ligado, el script se detiene y no crea nada.
- **Quién:** Dexter.

## 2026-11-26 · No crear sitio ni subir preview en este turno

- **Contexto:** Crear el sitio y subir una vista previa necesitan el sí explícito de Diego (`docs/dexter.md` §10.1). Mate pidió el flujo, no la subida.
- **Decisión:** No se corrió `netlify init`, `sites:create`, `link` ni `deploy`. Solo se consultó `netlify status` en modo lectura.
- **Quién:** Dexter.
