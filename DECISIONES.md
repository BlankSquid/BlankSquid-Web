# Decisiones — BlankSquid web

## 2026-12-13 · Inicio más corto, catálogo arriba y «Quiénes somos» al final

- **Contexto:** Diego pidió (13-dic-2026, 07:50) hacer más corta la portada, subir el catálogo para que se vea al abrir la página, dejar «Qué es» hasta abajo con el nombre «Quiénes somos» y aplicar lo mismo al menú.
- **Decisión:** Portada con menos espacio y Blank chico a la derecha del título en celular; catálogo justo después. Orden de secciones y menú: Inicio, Catálogo, BlInk, Redes, Quiénes somos. El ancla cambia de `#que-es` a `#quienes-somos`. El texto de la sección no cambia.
- **Quién:** Diego (pedido), propuesta en el PR sin publicar.

## 2026-12-13 · «Encuentra a Blank» con X e íconos, y carrito con miniaturas

- **Contexto:** Diego pidió (13-dic-2026, 09:03): en «Encuentra a Blank» cambiar el texto por «Pasa a saludar a Blank y manda DM para cotizar», agregar X, poner un ícono de cada red junto a su nombre y cambiar el dibujo de Blank por uno nuevo (Blank con el celular) con el contorno limpio. En el carrito, una línea morada entre productos y una miniatura junto al nombre. A las 09:05 dijo que no hace falta mostrar el usuario de cada red, solo que cada enlace lleve a su red; confirmó que Facebook es @blanksquid.tats.
- **Decisión:** Redes: Instagram, Facebook y TikTok van a @blanksquid.tats y X a @BlankSquidtats (x.com/BlankSquidtats). Los íconos son SVG sencillos dibujados en el sitio (sin librerías ni CDN), en el color del texto. El dibujo nuevo es `img/ilustraciones/blank-celular.webp`: se le quitó el halo gris del fondo y se rehízo el contorno negro parejo. Carrito: línea morada de 2 px entre productos y miniatura de 64 px (foto del producto, la de la variante elegida si existe, o el ícono de la categoría si no hay foto); las rutas salen del generador en un bloque JSON de la página `cotizacion/`.
- **Quién:** Diego (pedido y dibujo), propuesta en el PR sin publicar.

## 2026-12-13 · «Que comience el juego», «Caja de juguetes» y carrito vacío con Blank

- **Contexto:** Diego pidió (13-dic-2026, 08:36): cambiar «Cotiza por DM» por «Que comience el juego» y que lleve a la sección de productos en vez de Instagram; cambiar «Qué puedes cotizar» por «Caja de juguetes» con el texto «Todo artista tiene sus juguetes favoritos. Encuentra los tuyos»; y en el carrito vacío poner su dibujo al centro con «¿Tú qué haces aquí? ¡Regresa a la tienda!» abajo.
- **Decisión:** «Que comience el juego» va en el encabezado, la portada y el pie, y lleva a `#catalogo` (en BlInk y en las páginas generadas lleva al catálogo del inicio). El botón «Cotiza por DM» junto a «¿No ves lo que buscas?» en cada categoría se queda con el DM, porque ahí sí es para escribirnos. Las descripciones para buscadores no cambian. El carrito vacío muestra el dibujo de Diego (Blank en el baño leyendo el periódico, `img/ilustraciones/carrito-vacio.webp`), el texto y un botón «Ir a la tienda».
- **Quién:** Diego (pedido y dibujo), propuesta en el PR sin publicar.

## 2026-12-13 · «Carrito» en lugar de «Mi cotización», menú sin «En Monterrey» y BlInk sin guion

- **Contexto:** Diego pidió (13-dic-2026): quitar «Leer el guion» de BlInk, quitar «En Monterrey», cambiar «Mi cotización» por un ícono pequeño de Blank manejando un carrito de supermercado (mandó el dibujo) y cambiar «Agregar a mi cotización» por «Agregar al carrito».
- **Decisión:** El menú lleva el ícono (en blanco sobre el encabezado negro, con el texto «Carrito» para lectores de pantalla y el número de productos en una pastilla amarilla). Botón «Agregar al carrito»; la página `cotizacion/` se llama «Mi carrito» y su botón sigue siendo «Pedir cotización por Instagram». El generador ya no rechaza la palabra «carrito». Después (13-dic, 07:40) Diego pidió quitar la sección «En Monterrey» por completo, también del inicio, y sacar el ícono del menú de 3 líneas para que quede a la izquierda del botón de menú y se vea siempre: el ícono vive en `.header__acciones`, fuera de `.nav`. Las clases `.mty` quedan sin uso en el CSS. Se quitó el bloque «Leer el guion» del cartón de BlInk.
- **Quién:** Diego (pedido), propuesta en el PR sin publicar.

## 2026-11-26 · Carpeta del proyecto en `/workspace/projects/blanksquid-web/`

- **Contexto:** El prompt de la página (`PROMPT_pagina_blanksquid.md`) pide entregar en `/workspace/knowledge/dexter/web-inicio-2026-11/`. El prompt de Dexter (`docs/dexter.md` §11.3) y el encargo de esta base local piden `/workspace/projects/blanksquid-web/`.
- **Opciones:** A) knowledge/dexter/… B) projects/blanksquid-web/.
- **Decisión:** B. Hay un apuntador en `/workspace/knowledge/dexter/web-inicio-2026-11/README.md`.
- **Quién:** Dexter, siguiendo el encargo de Mate para la base local.

## 2026-11-26 · (reemplazada, ver «Inicio final») Solo andamiaje, no la página final

- **Contexto:** El prompt dice que Dexter programa el inicio cuando Mate apruebe el diseño de Skin (orden Echo → Skin → Dexter). Mate pidió dejar lista la base estática y el flujo de preview, y programar la página final después de ese OK.
- **Decisión:** Homescreen placeholder, neutro, con datos reales de las fuentes y huecos `[PENDIENTE]`. No se copia un diseño inventado ni se da por terminada la programación del inicio.
- **Quién:** Dexter, siguiendo a Mate.

## 2026-11-26 · (reemplazada, ver «CTA «Cotiza por DM»») CTA de WhatsApp con marcador, no Instagram como botón principal

- **Contexto:** El supuesto por defecto del prompt (§5) apunta el CTA al DM de Instagram hasta que haya número de WhatsApp. `docs/dexter.md` §7.1 pide botones «Cotiza por WhatsApp» que, sin número, apuntan a `#` y muestran el marcador. Mate pidió esos botones con `[PENDIENTE: número WhatsApp]`.
- **Decisión:** CTA principal = «Cotiza por WhatsApp» con marcador y `href="#"`. Instagram @blanksquid.tats queda como enlace secundario. El número vive solo en `data/contacto.json`.
- **Quién:** Dexter, siguiendo a Mate y a `docs/dexter.md`.

## 2026-11-26 · Categorías solo las de summary.md / §5 del prompt

- **Contexto:** Las categorías vienen de `summary.md` (y el ejemplo del prompt): cartuchos, agujas, máquinas, guantes, tintas, ink caps, piel sintética, cubrebocas, vendas, alcohol, mesas, pedales. El plan de arranque también menciona film y papel transfer como desechables de alta rotación, pero no están en esa lista del homescreen. Los 15–20 desechables aún no los eligen Sumi y Diego.
- **Decisión:** Las 12 categorías del prompt, sin film ni papel transfer, sin productos, marcas, SKU ni precios. Sin el campo `precio`.
- **Quién:** Dexter.

## 2026-11-26 · (reemplazada, ver «Fuentes autoalojadas y logos oficiales») Sin fuentes de Google ni assets oficiosos como logo

- **Contexto:** El kit pide Barlow Condensed y Montserrat. No están autoalojadas. Cargar Google Fonts sería una petición a terceros (el encargo pide no usar cookies de terceros). Los logos oficiales no están en el box. Los iconos de atajo de Skin son propuestas, no el logo oficial.
- **Decisión:** Pila de fuentes del sistema. Hueco de logo con el nombre y un `[PENDIENTE]`. No se redibuja ni se recolorea el logo. No se usan los iconos de atajo como si fueran el kit.
- **Quién:** Dexter.

## 2026-11-26 · (reemplazada, ver «Paleta») Paleta documentada solo como base del placeholder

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

---

# Inicio final (Mate aprobó el diseño de Skin)

## 2026-11-26 · Inicio final a partir del mockup aprobado

- **Contexto:** Mate aprobó el diseño de Skin y los textos de Echo y pidió programar el inicio final en esta carpeta, sin tocar Netlify.
- **Decisión:** `index.html` y `css/estilos.css` parten de `mockup/index.html` y `mockup/styles.css` de Skin. Textos de Echo verbatim; mismo orden de secciones, tokens, breakpoints (768 y 1120 px) y estados. Cambios mínimos y solo técnicos: rutas, WOFF2, WebP, categorías desde JSON, favicon/OG, `rel` en enlaces externos.
- **Quién:** Dexter, con la aprobación de Mate (no equivale al sí de Diego para publicar).

## 2026-11-26 · Logos: secundario en el header, principal en el pie

- **Contexto:** Echo (§2.1) pedía el logo principal en el encabezado; el principal tiene mínimo digital de 300 px y no cabe en un header. Skin eligió el secundario (180 px, el mínimo del kit) y Mate lo ratificó.
- **Decisión:** `Logo_Secundario_Blanco.svg` en el header y `Logo_Principal_Blanco.svg` en el pie; Blank (`Blank_Mascota_Blanco.svg`) en el hero. SVG oficiales de `skin/marca/extraido/BlankSquid_Vectores_y_Tipografia_v01/` (idénticos byte a byte a los del mockup), colocados sin editar, recolorear ni estirar. Alt del header «Logo de BlankSquid» y alt largo de Echo en el pie.

## 2026-11-26 · Fuentes autoalojadas (licencia revisada)

- **Licencia:** Barlow Condensed y Montserrat están bajo SIL Open Font License 1.1 (textos `BarlowCondensed-OFL.txt` y `Montserrat-OFL.txt` del kit). La OFL permite usar, incrustar y redistribuir con una página web y convertir a otro formato (WOFF2) o recortar glifos (subset), siempre que se conserve el aviso de copyright y la licencia y que las fuentes no se vendan por sí solas. Los avisos de copyright de ambos archivos **no declaran «Reserved Font Name»**, así que el subset conserva el nombre de la familia. Las licencias están copiadas en `fonts/`. No es asesoría legal.
- **Decisión:** WOFF2 con subset latino (U+0020–007E, U+00A0–00FF, comillas, rayas, puntos suspensivos y €): `barlow-condensed-700`, `montserrat-400` y `montserrat-600` (≈15, 23 y 23 KB). Hechos con fontTools desde los TTF del kit. Sin Google Fonts ni peticiones a terceros. `BlankSquid Display` no se usa (el kit dice que el lettering no se sustituye; está en revisión).

## 2026-11-26 · Paleta

- **Decisión:** #111111, #FFFFFF, #D9D9D9, #777777 (solo líneas, nunca texto) y el acento propuesto #8B3DFF (botones y texto grande) y #B07CFF (texto chico sobre negro), como pidió Mate «por ahora». Diego aún no confirma el acento.

## 2026-11-26 · CTA «Cotiza por DM» → DM de Instagram (conflicto con la instrucción de WhatsApp)

- **Contexto:** La instrucción de Mate/Diego para esta tarea hablaba de mantener un CTA con marcador de WhatsApp. El texto aprobado de Echo y el mockup de Skin dicen «Cotiza por DM» y apuntan a `https://ig.me/m/blanksquid.tats`; Echo (§2.7) prohíbe WhatsApp y marcadores visibles en el pie, y Mate pidió no mostrar el bloque [PENDIENTE] del pie.
- **Decisión:** se sigue el copy aprobado: CTA al DM de Instagram; no hay botón de WhatsApp. Cuando haya número, ver el README (cambiar 4 `href` y las etiquetas). Hay que confirmar con Mate/Echo. El destino `ig.me/m/` no está verificado en una sesión logueada.

## 2026-11-26 · Redes: URLs convencionales, sin verificar

- Instagram `https://www.instagram.com/blanksquid.tats/` (handle confirmado por Echo el 17-nov). Facebook `https://www.facebook.com/BlankSquid.tats` y TikTok `https://www.tiktok.com/@blanksquid.tats`, **sin verificar** (Mate pidió usar estas formas). Se muestran como @blanksquid.tats. Facebook usa «BlankSquid.tats» (indicación de Mate); Echo y Skin tenían «blanksquid.tats». Hay que confirmar cuál es la URL real del perfil.

## 2026-11-26 · Categorías generadas a HTML estático desde JSON

- **Contexto:** el prompt pide que el adelanto salga de un JSON editable; un JS que lo pinte empeora SEO/LCP y deja una sección vacía sin JS.
- **Decisión:** `scripts/generar_catalogo.py` escribe el bloque en `index.html` entre marcadores (HTML estático, sin JS en el navegador, sin build en Netlify; se corre a mano y se hace commit). Rechaza campos de precio/SKU. `preview.sh` corre `--check` antes de subir. Se eliminó `data/contacto.json` (ya no se usa): los enlaces están en `index.html`.

## 2026-11-26 · Imágenes

- Ilustraciones de Blank (poses v2, de Skin, **no** del kit oficial) convertidas a WebP de 800 px (≈43 y 35 KB), `loading="lazy"`. Hay que confirmar el OK de Diego para usarlas (nota de Skin); si no se aprueban, se quitan.
- Sin fotos de categoría (no hay fotos reales y no se inventan). Favicons 32/180/512 px: el Blank oficial en blanco, sin editar, centrado sobre #111111.
- `og-image.png` (1200×630, de Skin) con el alt de Echo. `og:image` queda relativo hasta tener URL del preview.

## 2026-11-26 · Sigue en borrador y `noindex`

- `noindex, nofollow` en el HTML, `X-Robots-Tag` y `Disallow: /`. Eso hace que Lighthouse marque «La página está bloqueada para indexación» y el SEO sea 66; es intencional. Con la meta quitada (copia en /tmp, igual que producción) el SEO es 100.

## 2026-11-26 · Lighthouse (local)

Lighthouse 13.6.0, chrome-headless-shell 158.0.8127.36, contra `python3 -m http.server` en 127.0.0.1.

| Config | Perf | Accesibilidad | Buenas prácticas | SEO |
| --- | --- | --- | --- | --- |
| Móvil, sitio tal cual (con `noindex`) | 100 | 100 | 100 | 66 |
| Escritorio, sitio tal cual (con `noindex`) | 100 | 100 | 100 | 66 |
| Móvil, copia sin `noindex`/`Disallow` | 100 | 100 | 100 | 100 |
| Escritorio, copia sin `noindex`/`Disallow` | 100 | 100 | 100 | 100 |

LCP móvil 0.8 s, escritorio 0.2 s; TBT 0 ms; CLS ≈ 0. Medido en `localhost`: sin latencia de red ni de CDN, así que el rendimiento real en Netlify será menor. Lo único «no perfecto» son avisos informativos (CSS sin minificar, caché de `localhost`).

## 2026-11-26 · Sigue sin tocar Netlify

- No se ejecutó `netlify init`, `link`, `sites:create` ni `deploy`. El preview espera el sí de Diego, que pasará Mate.

---

# Respuestas de QA y aprobación del preview

## 2026-11-26 · Sí de Diego para el preview en Netlify (borrador)

- **Aprobación:** Diego, en el chat de Mate, 2026-11-26, en sus palabras: «Sí, dale y pásamelo» (sobre subir la vista previa a Netlify). Llegó **reenviada por Mate**, no en el chat de Dexter.
- **Alcance aprobado:** crear UN sitio nuevo en el equipo BlankSquid.co (plan Free, $0 MXN), ligar esta carpeta y subir **solo borradores** (`./scripts/preview.sh`). Se permite un re-deploy como borrador para fijar `og:image`/`og:url` absolutos.
- **No incluye:** `--prod`, dominio propio, DNS, cambio de plan, variables de entorno, ligar GitHub, borrar nada. Cada una necesita otro sí de Diego.
- Diego puede retirar esta autorización cuando quiera.

## 2026-11-26 · Respuestas de QA de Mate

- **CTA:** se queda «Cotiza por DM» hacia `https://ig.me/m/blanksquid.tats`. Sin WhatsApp por ahora.
- **Redes:** Facebook `https://www.facebook.com/blanksquid.tats` (minúsculas, como Echo/Skin), TikTok `https://www.tiktok.com/@blanksquid.tats`; las tres se muestran como @blanksquid.tats.
- **Color y poses:** Diego dijo «Usen ambos»: se quedan las poses de Blank de Skin y la mascota oficial; acento principal Morado Calamar #8B3DFF, secundario Lila #B07CFF (texto chico sobre negro).

## 2026-11-26 · Sitio de Netlify creado y borradores subidos (con el sí de Diego vía Mate)

- **Sitio:** `blanksquid` · ID `e2215a0b-9193-41eb-8f8b-c5c03c7af798` · equipo BlankSquid.co (`yaki-rest`, plan Free). Panel: https://app.netlify.com/projects/blanksquid . Esta carpeta quedó ligada (`.netlify/state.json`, fuera de Git).
- **Borrador 1:** deploy `6b09185e4d128321bdef9cba` → https://6b09185e4d128321bdef9cba--blanksquid.netlify.app
- **Borrador 2 (vigente):** deploy `6b09186cf64234fbd59de41b`, alias estable → https://borrador--blanksquid.netlify.app . Lleva `og:url`, `og:image` y `twitter:image` absolutos a ese alias.
- **Sin producción:** `published_deploy` = null; `https://blanksquid.netlify.app/` responde 404. Sin dominio propio, sin DNS, sin variables, sin cambio de plan, sin GitHub.
- **Protección de borradores (al subir):** Netlify respondía 401 «Login Redirect» (edge-access). Esa configuración se quitó el mismo día con sí de Diego; ver la entrada siguiente.
- Siguientes borradores: `./scripts/preview.sh --alias=borrador` (misma URL estable).

## 2026-11-26 · Sí de Diego para quitar la protección de los borradores

- **Aprobación:** Diego, en el chat de Mate, 2026-11-26, en sus palabras: «Sí, quita la protección del borrador». Llegó **reenviada por Mate**, no en el chat de Dexter.
- **Alcance aprobado:** solo ese ajuste de protección para deploys que no son de producción, en el sitio `blanksquid`. No incluye `--prod`, dominio propio, DNS, cambio de plan, variables, ligar GitHub ni otros ajustes.
- **Por qué `sso_login: false` (el ajuste más estrecho que deja los borradores públicos):** el sitio tenía `sso_login: true` y `sso_login_context: "all"` (login de equipo de Netlify en todos los deploys), heredado del equipo (`site_sso_login: true`, context `"all"`). Los contextos de la API son `"all"` y `"non_production"`; ninguno protege solo producción y deja los borradores públicos. Sin producción publicada, desactivar el SSO a nivel de este sitio es lo que abre los borradores y no toca el ajuste del equipo.
- **Comando:** `netlify api updateSite --data '{"site_id":"e2215a0b-9193-41eb-8f8b-c5c03c7af798","body":{"sso_login":false}}'` (26 nov 2026, 23:46 CST, America/Mexico_City; `updated_at` 2026-11-27T05:46:21.821Z).
- **Qué cambió en `getSite`:** `sso_login` true → false; `account_sso_login` true → false (valor efectivo de este sitio, no un cambio de equipo); `feature_flags` `{}` → `null` (serialización). `sso_login_context` sigue en `"all"` (ya no aplica). Plan `nf_team_dev`, sin dominio propio.
- **Qué no se tocó:** el ajuste del equipo BlankSquid.co sigue `site_sso_login: true` (`updated_at` del equipo 2026-10-16T07:50:20.688Z). El sitio `unique-lily-83fc40` del mismo equipo sigue con SSO activo. `published_deploy` sigue null. Sin `--prod`, sin DNS, sin cambio de plan.
- **Verificación HTTP (26 nov 2026, 23:47 CST):** https://borrador--blanksquid.netlify.app/ responde 200, título «BlankSquid | Insumos para tatuar en Monterrey». Cabeceras (`X-Robots-Tag: noindex, nofollow`, `X-Frame-Options: DENY`, etc.) en su sitio. El HTML coincide con el `index.html` local. https://blanksquid.netlify.app/ sigue en 404. Siguen solo los 2 deploys de borrador (`6b09185e4d128321bdef9cba` y `6b09186cf64234fbd59de41b`), ambos con `published_at` null.
- **Dato observado, sin acción:** `getSite` reportó un `deploy_url` con id `6b091970d1a66a2237b87186` que no aparece en `listSiteDeploys` y `getDeploy` devuelve Not Found (igual que el id anterior `6b091915fd62d284e181b69a`).

## 2026-11-26 · Lighthouse sobre la URL del borrador

Lighthouse 13.6.0, chrome-headless-shell 158.0.8127.36, contra https://borrador--blanksquid.netlify.app/ (ya público, 26 nov 2026, ~23:47 CST).

| Config | Perf | Accesibilidad | Buenas prácticas | SEO |
| --- | --- | --- | --- | --- |
| Móvil | 99 | 100 | 100 | 66 |
| Escritorio | 100 | 100 | 100 | 66 |

Móvil: LCP 0.8 s, FCP 0.8 s, TBT 100 ms, CLS 0, SI 1.0 s. Escritorio: LCP 0.3 s, FCP 0.3 s, TBT 0 ms, CLS 0.001, SI 0.3 s.

Auditorías que no llegan a 100:

- `is-crawlable` (0), móvil y escritorio: «Page is blocked from indexing». Esperado por `noindex`; es lo que deja el SEO en 66.
- Móvil: `total-blocking-time` 0.98 (100 ms) y `max-potential-fid` 0.93. El rendimiento queda en 99.
- Insights (no bajan las categorías principales por sí solos): `image-delivery-insight` 0.5, `network-dependency-tree-insight` 0, `render-blocking-insight` 0.5, en ambos.

## 2026-11-27 · Ajuste de color e íconos (v2 de Skin), solo en local

- **Encargo:** Diego pidió que el inicio use los dos acentos (Morado Calamar #8B3DFF y Amarillo Flash #FFD400; eso es a lo que se refería con «Usen ambos») y un ícono de producto en cada categoría. Prompt: `/workspace/knowledge/prompts/PROMPT_ajuste_color_inicio_blanksquid.md`. Diseño de Skin, con QA de Mate: `/workspace/knowledge/skin/entregas/web-inicio-2026-11/ajuste-color-iconos-2026-11/`.
- **Qué se aplicó en el código (sin subir a Netlify):**
  - Botones principales: fondo #FFD400, texto #111111, hover #F5B800 (contraste 13.19:1 y 10.56:1, AAA). El anillo de foco sigue visible (`:focus-visible`, lila #B07CFF sobre negro, 6.45:1).
  - Franja de 8 px bajo el hero: morado con tramo amarillo y corte diagonal, como el mockup (`linear-gradient(110deg, … 76% / 77.5%)`).
  - Tarjetas: placa amarilla de 32 px (44 px desde 768) con el SVG en #111 junto al nombre, borde superior morado de 4 px. Se quitaron los números 01–12 (decisión de Skin: no hay ranking, y con número + ícono no cabían en 2 columnas a 360).
  - Los 12 SVG de Skin viven en `img/iconos/<id>.svg` e van inline, `aria-hidden="true"` y `focusable="false"`. `data/catalogo.json` v3 suma el campo `icono`; el generador sigue rechazando precio/SKU. Nombres y descripciones, sin cambio.
  - El lila #B07CFF se queda en el lema, handles y foco sobre negro. El logo y Blank no se recolorearon.
- **Paleta:** sigue siendo propuesta hasta que Diego la confirme él mismo (Skin lo dejó [PENDIENTE]; lo mismo los 12 íconos, que no estaban en el kit).
- **Deploy del borrador (después, mismo día):** con el sí de Diego reenviado por Mate («subas ya el ajuste… al borrador»), se corrió `./scripts/preview.sh --alias=borrador` (sin `--prod`). Ver la entrada siguiente.

## 2026-11-27 · Lighthouse (local, después del ajuste v2)

Lighthouse 13.6.0, chrome-headless-shell 158.0.8127.36, contra `python3 -m http.server` en 127.0.0.1 (27 nov 2026, ~00:12 CST, America/Mexico_City).

| Config | Perf | Accesibilidad | Buenas prácticas | SEO |
| --- | --- | --- | --- | --- |
| Móvil | 100 | 100 | 100 | 66 |
| Escritorio | 100 | 100 | 100 | 66 |

Móvil: LCP 0.9 s, FCP 0.9 s, TBT 0 ms, CLS 0, SI 0.9 s. Escritorio: LCP 0.2 s, FCP 0.2 s, TBT 0 ms, CLS 0.001, SI 0.2 s.

El SEO 66 es por `is-crawlable` (0, `noindex`), intencional. Lo demás que no llega a 100 es de entorno local o informativo (`unminified-css`, caché de `localhost`, `image-delivery-insight`, `render-blocking-insight`, `network-dependency-tree-insight`). Sin desbordes horizontales a 360, 390, 768, 1280 y 1440 px (`scrollWidth` = ancho). Capturas de página completa: `capturas/2026-11-27_inicio_390.png` y `capturas/2026-11-27_inicio_1280.png`.

## 2026-11-27 · Borrador actualizado con el ajuste v2 (sí de Diego vía Mate)

- **Aprobación:** Diego, en el chat de Mate, pidió subir ya el ajuste de colores e íconos al alias `borrador`. Llegó **reenviada por Mate**.
- **Comando:** `./scripts/preview.sh --alias=borrador` (27 nov 2026, 00:17 CST, America/Mexico_City). Sin `--prod`, sin dominio, sin DNS, sin cambio de plan ni de protección.
- **Deploy:** `6b09208b8520177332ba8d64` · context `branch-deploy` · `published_at` null · https://borrador--blanksquid.netlify.app
- **Verificación HTTP (00:18 CST):** la URL responde 200; el HTML coincide con el `index.html` local (SHA-1 `cff694533542e011511f50adb8c1ad97f8b68b12`). 12 placas con ícono, sin números 01–12, botones y token `#FFD400`, franja del hero con el tramo amarillo. Título «BlankSquid | Insumos para tatuar en Monterrey». Cabeceras (`X-Robots-Tag: noindex, nofollow`, etc.) en su sitio.
- **Sin producción:** `published_deploy` sigue null; `https://blanksquid.netlify.app/` responde 404. Plan `nf_team_dev`, sin dominio propio. `sso_login` sigue en false.

## 2026-11-27 · Lighthouse sobre el borrador (ajuste v2)

Lighthouse 13.6.0, chrome-headless-shell 158.0.8127.36, contra https://borrador--blanksquid.netlify.app/ (27 nov 2026, ~00:18 CST).

| Config | Perf | Accesibilidad | Buenas prácticas | SEO |
| --- | --- | --- | --- | --- |
| Móvil | 95 | 100 | 100 | 66 |
| Escritorio | 100 | 100 | 100 | 66 |

Móvil: LCP 0.9 s, FCP 0.9 s, TBT 250 ms, CLS 0, SI 1.2 s. Escritorio: LCP 0.3 s, FCP 0.3 s, TBT 0 ms, CLS 0.001, SI 0.3 s.

Auditorías que no llegan a 100:

- `is-crawlable` (0), móvil y escritorio: esperado por `noindex`; deja el SEO en 66.
- Móvil: `total-blocking-time` 0.84 (250 ms) y `max-potential-fid` 0.68. El rendimiento queda en 95 (en local era 100; en el borrador anterior, 99).
- Insights: `image-delivery-insight` 0.5, `network-dependency-tree-insight` 0, `render-blocking-insight` 0.5, en ambos.

## 2026-12-11 · Catálogo v4 (solo local, sin deploy)

- **Encargo:** Diego, vía Mate: rehacer el catálogo con 7 tarjetas, solo en local/borrador. Sumi sumó la lista de productos tentativos por tarjeta (pedida por Diego). Nada se subió a Netlify.
- **Campo `iconos`:** lista de nombres sin `.svg` para la fila de íconos pequeños de Desechables (guantes, cubrebocas, ink-caps, stencil, barreras, grips, limpieza, aftercare, piel-sintetica). El generador valida que sea lista de textos.
- **Resolución de íconos:** primero `img/iconos/nuevos/<nombre>.svg`, luego `img/iconos/<nombre>.svg`. Si no existe, la tarjeta sale sin ícono o el ícono se omite de la fila, y el generador imprime la lista de faltantes. Respaldo provisional previsto (limpieza ← alcohol, fuentes ← pedales, aftercare ← vendas) por si faltaba alguno; **no se usó**: los 8 íconos de Skin llegaron a `img/iconos/nuevos/` el mismo día.
- **Accesibilidad de la fila:** cada ícono es un `<img>` con `alt` descriptivo en español («Guantes», «Barreras y film», «Piel sintética»…). La descripción de la tarjeta no nombra todos los íconos, así que un `alt=""` dejaría información fuera para lectores de pantalla. El ícono principal de cada tarjeta sigue inline y `aria-hidden`, porque el nombre ya está en el `<h3>`.
- **Productos tentativos:** `"productos"` es una lista; cada elemento es un texto o `{"nombre": …, "marcas": […]}`. Se muestra como `<ul>` con el rótulo «Productos tentativos». Desechables (15 ítems) va siempre visible, sin `<details>`, en 1 columna en móvil y en 2 o 3 columnas desde 768 px; la tarjeta ocupa 2 columnas de la grilla. «Agujas de barra (por confirmar)» queda marcado así porque Diego no ha decidido si se llevan.
- **Marcas, cambio y conflicto:** Sumi transmitió de Diego (11-dic): «Que sí utilice marcas, solo dejemos fuera los precios por el momento», solo nombres en texto, sin logos hasta confirmar autorización de proveedores, y sin World Famous (retiros recientes en Francia). Después Mate transmitió «sin marcas ni precios». Como las instrucciones chocan, **decide Diego**. Las marcas se quedan en el JSON. Interruptor: `"mostrar_marcas": false` por defecto, más `--con-marcas` / `--sin-marcas` para generar variantes. `index.html` queda sin marcas.
- **Marcas por tarjeta o por ítem:** cuando las marcas aplican a toda la tarjeta (Cartuchos, Tintas, Máquinas) van en `"marcas"` de la tarjeta, bajo «Marcas tentativas». Cuando cambian por producto van en el producto, como «Guantes de nitrilo — Ambiderm, Adenna, Gorilla». «Butter o vaselina» muestra «Butter: Hustle Butter, Mad Rabbit, Tattoo Goo», porque la vaselina es genérica. Cubrebocas, alcohol, vaselina y contenedor RPBI van sin marca y sin la palabra «certificados» ni afirmaciones sanitarias. «Máquinas PMU» (Microbeau, Bronc PMU), que Sumi marcó como opcional, se incluyó como ítem tentativo.
- **Validación:** el generador ya no rechaza los campos de marca; sigue rechazando precio/SKU (también dentro de un producto) y textos con `$`, MXN o USD. Además rechaza «World Famous» y cualquier `<img>`/`<svg>` dentro de los datos.
- **Grilla:** 2 columnas en móvil y entre 768 y 1119 px; 4 columnas desde 1120 px. Con 7 tarjetas y Desechables ancha no quedan huecos; en escritorio la última fila es Tintas, Máquinas, Fuentes y PMU.
- **Textos fuera del catálogo:** no se tocaron, incluidos los de «salones de microblading».

## 2026-12-11 · Marcas sí, y catálogo v4 subido al borrador

- **Marcas:** Diego dijo «Que sí utilice marcas, solo dejemos fuera los precios por el momento» (lo transmitió Sumi). Eso resuelve el choque con la instrucción de Mate de ir sin marcas. `"mostrar_marcas": true` en `data/catalogo.json`. Marcas solo como texto, sin logos y sin World Famous. Sin precios ni SKU.
- **Subida al borrador:** Diego, directo en el chat de Dexter, 11-dic-2026 19:43 (hora de Monterrey): «Dexter súbe la página».
- **Qué se hizo:** `./scripts/preview.sh --alias=borrador`, sin `--prod`. Deploy `6b1ca6fe0e62e4b5734b04db`, alias https://borrador--blanksquid.netlify.app. Sin cambios de configuración, dominio ni DNS.
- **Verificación:** el borrador responde 200 y su HTML coincide con el `index.html` local (SHA-1 `20730928cf5e1cef2be694aeebb2c61e5c54d7cb`). Muestra «Marcas tentativas» y «Lista y marcas tentativas». `https://blanksquid.netlify.app/` responde 404: **no hay producción**. La salida de Netlify dijo «Context: production», pero la URL publicada es la del alias `borrador` y producción sigue sin publicar.
- **Producción:** sigue necesitando un «sí» aparte de Diego.

## 2026-12-11 · Catálogo v5: categorías y productos como páginas (solo local, sin deploy)

- **Pedido:** Diego, 19:53: que al tocar una categoría se vea una lista de productos individuales (estilo tienda, como su captura de referencia), sin foto si no hay, sin marcarlo como tentativo, con producto, nombre y marca en cada recuadro, y que cada recuadro lleve a una ventana del producto con descripción y lo necesario para pedir. Primero capturas, luego su aprobación para subir. No se corrió `preview.sh` ni ningún comando de Netlify.
- **Sin base de datos ni JS:** HTML estático generado por `scripts/generar_catalogo.py`. Rutas relativas (`../../css/…`, `../../producto/<slug>/`), así que funcionan igual con `python3 -m http.server` y en Netlify (URL con barra final, `index.html` por carpeta).
- **Un producto por marca:** donde una línea tiene varias marcas se separó (Guantes de nitrilo — Ambiderm / Adenna / Gorilla). Cubrebocas, alcohol, vaselina y contenedor RPBI van sin marca (línea de marca vacía), como pidió Diego, sin la palabra «certificados».
- **Cartuchos:** un producto por marca (Kwadron; Cheyenne Craft y Cheyenne Safety; Bishop Da Vinci; Emalla; Empire; Dragonhawk/Mast) y las configuraciones RL, RS, M1 y RM como lista dentro de la página, porque los archivos de Sumi no dicen qué marca tiene qué configuración y no se inventó esa tabla. Mismo criterio en Máquinas (un producto por marca con sus modelos de referencia).
- **Sin foto:** el recuadro muestra el ícono de la categoría sobre gris neutro, con `aria-hidden`. `foto` es opcional por producto (`img/productos/`); si se llena, `--check` exige que el archivo exista.
- **Descripciones:** 1–3 frases tomadas de las descripciones de `catalogo_productos.md` (qué es y para qué se usa), sin especificaciones, sin precios y sin afirmaciones sanitarias. El generador rechaza «estéril», «certificado», «hipoalergénico», «seguro para la piel» y similares.
- **Cómo hacer tu pedido:** se usa el único canal que el sitio tiene hoy (DM de Instagram `ig.me/m/blanksquid.tats`). Pasos: tocar «Cotiza por DM», escribir producto y marca, indicar cantidad y la variante que aplique (campo `variantes` por producto), y esperar la respuesta con la cotización. No se inventaron teléfonos, WhatsApp, formas de pago, tiempos ni zonas de entrega.
- **Inicio:** las tarjetas ya no muestran la lista de productos; el título es el enlace (toda la tarjeta es clicable) y abajo dice «Ver productos (N)». Se conserva la fila de íconos de Desechables. Se quitó la nota «Lista y marcas tentativas». El texto de introducción («Un adelanto de lo que cotizamos…») y los textos de microblading no se tocaron.
- **Marcas:** `"mostrar_marcas"` queda en `true` y es obligatorio; las banderas `--con-marcas`/`--sin-marcas` se retiraron, porque con marcas ocultas varios productos quedarían con el mismo nombre.
- **--check ampliado:** valida datos (precio, SKU, `$`, MXN, World Famous, «tentativo», afirmaciones sanitarias, logos, slugs únicos, fotos) y que las páginas generadas coincidan con el JSON y no tengan enlaces ni anclas rotos.
- **Rastreador:** `scripts/revisar_enlaces.py` contra `http.server` local: 82 páginas HTML, 103 URLs internas, 0 errores.
- **`preview.sh`:** ahora copia `categoria/` y `producto/` al directorio de subida. Sigue rechazando `--prod`.
- **Sigue siendo borrador:** `noindex` en las páginas nuevas (igual que el inicio). Producción requiere un «sí» aparte de Diego.

## 2026-12-11 · Sección BlInk, edición 01 (solo local, sin deploy)

- **Pedido:** Echo transmitió el pedido de Diego (t85u) de agregar BlInk al borrador. La tarea llegó como «solo local» porque Diego no había aprobado la subida directamente.
- **Columna Piel retenida:** el copy cita a la FDA sobre tintas contaminadas y la palabra «estéril», y habla de formaldehído y reacciones alérgicas. La regla del sitio es no publicar afirmaciones de salud ni de seguridad sanitaria. Se dejaron la etiqueta PIEL y el título, y el cuerpo dice «Columna en revisión.» hasta que Diego lo apruebe expresamente. El brief pedía no esconderlo sin consultar a Echo; queda reportado.
- **Fuente de Línea fina:** se quitó la URL de La Lista porque el propio copy la marca [PENDIENTE: abrir y confirmar]; se dejó el texto «Fuente de la tendencia: nota viral del 3–5 dic 2026 reseñada por el Tatuador (La Lista)».
- **Índice:** el copy dice «Cartón» como cuarto enlace y el brief dice «Zona de Recreo»; se usó «Cartón» (copy tal cual), apuntando a `#blink-recreo`.
- **Formulario:** opción sin JS del brief. No hay `js/blink.js`.
- **Cierre:** el brief lo llama `footer.blink__close`, pero el generador copia el primer `<footer>` de `index.html` a las páginas de categoría y producto. Al regenerar, ese cierre reemplazó el pie del sitio en las 81 páginas. Se cambió a `<div class="blink__close">` y se regeneró; el pie volvió a su lugar.
- **Logo:** recorte de márgenes negros vacíos (con 24 px de margen) y WebP calidad 90: 36 KB, diferencia máxima de 12/255 por canal, sin cambios visibles. No se usó ningún derivado de Skin.
- **Crema `#F2EBDD`:** propuesta de Skin, pendiente de medir contra la demo de Diego.
- **Marcadores de imagen:** cajas grises sin `<img>`, porque un `src` a un archivo inexistente daría 404 y el rastreador lo marcaría. Cada caja lleva `role="img"` con el alt provisional del brief.
- **Fuentes:** solo las locales del sitio. Sin amarillo en BlInk.

## 2026-12-12 · Columna Piel completa en BlInk (aprobada por Diego)

- **Aprobación:** Diego, 2026-12-12 00:09: «Súbela con la columna Piel completa, apruebo ese texto». Se reemplazó «Columna en revisión.» por el cuerpo completo de la columna Piel, tal cual la parte «COPY WEB» de `edicion_01.md`, con sus tres fuentes al pie de la columna.
- **`--check`:** no hizo falta cambiarlo. La revisión de afirmaciones sanitarias (`CLAIMS`, que incluye «estéril») solo se aplica a los textos de `data/catalogo.json`; en `index.html` solo revisa la palabra «tentativo/a» y los enlaces internos. `--check` pasó con el texto de Piel. El catálogo y los productos siguen rechazando esas palabras igual que antes.
- **Excepción:** queda limitada a la sección BlInk y a este texto aprobado. No se extiende al catálogo.

## 2026-12-12 · BlInk en su propia página (v8)

- **Pedido:** Diego, 00:15: «Cambia para que no esté todo hasta abajo, mejor agrega un botón para ir directo a otra ventana que sea exclusiva para Blink».
- **Página:** `blink/index.html`, escrita a mano (el generador no la toca). Encabezado y pie copiados del inicio con rutas `../`. El menú «BlInk» dentro de esa página apunta a `./`.
- **Bloque del inicio:** logo, «El periódico del tatuaje · Edición No. 1» (textos del copy) y botón «Leer BlInk». No hay texto de adelanto en el copy, así que no se inventó ninguno. El bloque dice «Edición No. 1» sin «Borrador»; la página conserva «Edición No. 1 · Borrador» y la etiqueta «Borrador · Edición de prueba».
- **Botón:** el estilo de enlaces de BlInk pintaba el texto de negro; se forzó blanco sobre morado.
- **Columna Piel:** sigue completa en la página propia, con el texto aprobado por Diego el 12-dic 00:09. `--check` no revisa palabras sanitarias en el HTML, así que no hubo que cambiar nada.
- **Deploy:** borrador v8, deploy `6b1ce70184b4b8c33dea737e` (alias `borrador`, sin `--prod`). Producción sigue en 404.



## 2026-12-12 · Página de producto v10 y catálogo v6 (decisiones de Diego)
1. **Correcciones de Sumi:** se aplican TODAS las de revision_json (nombres, productos, modelos). Registro: data/correcciones_2026-12-12.md. Los slugs/URLs no cambian.
2. **Empire y Clean Cosmetics** (Sumi no los encontró) se quedan en el catálogo con «Pregunta por detalles».
3. **«Vegan»** se queda en Spirit: es el nombre oficial de la versión. --check solo lo permite en productos Spirit.
4. **Botón de pedido:** sin carrito, sin «Comprar ahora» y sin pagos. «Pedir por Instagram» copia el texto (producto, marca, opción, cantidad), avisa «Texto copiado, pégalo en el chat» y abre https://ig.me/m/blanksquid.tats. Si no se puede copiar, deja el texto visible.
5. **Colores:** se muestran los verificados, incluidos los 4 con aviso de retiro (Dynamic Highlighter Yellow, Dynamic Baby Blue, Intenze Lemon Yellow, Solid Diablo Red), sin insignia. Las listas incompletas llevan «Pregunta por más colores». Nota: en el catálogo no hay un producto de colores Dynamic, así que Highlighter Yellow y Baby Blue no aparecen en ninguna ficha.
- Datos faltantes: «sin verificar», [DUDA] o vacío = «Pregunta por detalles». Sin precios, reseñas ni calificaciones inventadas. El modelo admite `precio` por opción, pero --check falla si trae un valor (hasta que Diego decida precios).
- Sin claims de salud ni regulatorios: se quitaron «Sterile» (agujas Dragonhawk), «Antimicrobial» (jabón Tattoo Goo, que queda como «Jabón de aftercare Tattoo Goo»), «Germicidal» (MadaCide-FD), «Sun Block» (Dermalize Total Black) y las menciones REACH/regulación UE.
- Selector con chips de texto: no hay códigos de color verificados, así que no se inventan muestras de color.

## 2026-12-12 · Fotos de producto (pedido de Diego vía Sumi, 11:43)
- 68 fotos de Sumi (sitios de marca o distribuidores) en img/productos/<slug>.webp (1200 px máx.) e img/productos/mini/ (400 px). La fuente de cada una está en data/fotos_fuentes.json.
- **Las fotos de marca se permiten SOLO en el borrador.** Antes de producción hay que pedir permiso a cada proveedor. Traen el logo de la marca.
- Las 10 sin foto conservan el ícono de la categoría. Las 4 menores de 600 px (las 2 de Spirit, Dermalize y el butter de Tattoo Goo) se muestran a su tamaño, sin ampliar.

## 2026-12-12 · Recorte solo de Tintas (Diego, 13:04)
- Diego: «Solamente recorta la sección de intas, el resto déjalos como están». Solo se recorta Tintas con la lista de Sumi (catalogo_surtible.md); cartuchos, agujas, desechables, máquinas, fuentes y PMU no se tocan.
- Las fotos de variante se importan solo para las tintas que quedan (--solo), para no cambiar las tarjetas de las otras categorías. Los pigmentos de PMU se quedan porque no son la sección Tintas.
- Sin _redirects: scripts/preview.sh no lo copia al publicar. Local, sin subir.

## 2026-12-12: Diego aprueba colores de acento y que la web lleve precios; pagos en línea siguen sin aprobar
- **Colores:** Diego confirma que los colores de acento están aprobados: morado #8B3DFF y amarillo #FFD400. El lila #B07CFF no se marcó como aprobado: la nota del 11-dic en «Lanzamiento web oficial – tareas» lista morado, amarillo, blanco y negro, y en el Centro de trabajo hay notas del 11-dic que se contradicen sobre el lila. Queda pendiente de confirmar por Diego.
- **Precios:** la web sí llevará precios. Solo se muestran precios que Diego dé o apruebe; nunca inventados ni estimados.
- **Pagos en línea:** siguen sin aprobar. Sin carrito, sin «Comprar ahora», sin checkout. Los botones siguen como están: «Cotiza por DM» y «Pedir por Instagram».
- **Solo documentos:** se actualizaron GUIA_ESTILO.md, AGENTS.md y CLAUDE.md. El código, el catálogo y los comentarios del CSS no se tocaron. `scripts/generar_catalogo.py` todavía rechaza precios; habrá que ajustarlo cuando lleguen precios de Diego y haya encargo.

## 2026-12-13: Diego pide secciones nuevas y poder cotizar varios productos a la vez
- **Pedido (Diego, 13-dic):** juntar agujas y cartuchos; agregar «Camillas y estaciones» y «Aftercare»; subir las fotos pendientes; «agregar la opción de añadir al carrito para que los clientes puedan pedir las cotizaciones de varios productos al mismo tiempo»; tamaños de ink caps.
- **Lista de cotización en vez de carrito de compra:** el pedido es para cotizar, no para pagar, así que se hizo una lista que termina en el mismo DM de Instagram. Sigue sin precios, pagos ni checkout. Diego dijo el 13-dic que los precios se publicarán después, cuando los tenga.
- **Dónde se guarda:** en el navegador del cliente (localStorage). No es cookie, no se manda a ningún servidor y no hay scripts de terceros.
- **Qué pasó a Aftercare:** jabón, bálsamos para después y películas segunda piel. El butter de proceso y la vaselina se quedan en Desechables (se usan durante la sesión).

