# Changelog

Formato [Keep a Changelog](https://keepachangelog.com/es-ES/1.1.0/).
Las versiones publicadas a producción (cuando existan) irán aquí; cada una equivale a 15 créditos en el plan Free. **Hasta ahora solo hay borradores en Netlify; ningún deploy de producción.**

## 2026-12-13 · v15 carrito con ícono de Blank (propuesta en PR, sin subir)

- **Pedido:** Diego, 13-dic-2026.
- **Menú:** «Mi cotización» pasa a ser un ícono de Blank manejando un carrito (dibujo de Diego) con el número de productos en una pastilla amarilla. Sale «En Monterrey» del menú y del inicio (Diego pidió quitar la sección por completo). El ícono del carrito queda fuera del menú de 3 líneas, a su izquierda, visible siempre; en computadora va a la derecha de «Cotiza por DM».
- **Productos:** el botón dice «Agregar al carrito»; el aviso dice «Agregado al carrito» y «Ver carrito». La página `cotizacion/` se llama «Mi carrito».
- **BlInk:** sale «Leer el guion» del cartón.
- **Inicio (07:50):** la portada es más corta (Blank chico junto al título) para que el catálogo se vea apenas abre la página. Orden nuevo: Inicio, Catálogo, BlInk, Redes y al final «Quiénes somos» (antes «Qué es», ancla `#quienes-somos`). El menú sigue el mismo orden.
- **Barra de arriba (08:05):** más amarillo y morado: franja morada y amarilla abajo (la misma del inicio), botón de menú en amarillo y enlaces que se ponen amarillos con subrayado morado al pasar el dedo o el mouse.
- **Textos y carrito vacío (08:36):** «Cotiza por DM» pasa a «Que comience el juego» y lleva al catálogo (el de «¿No ves lo que buscas?» sigue yendo al DM). «Qué puedes cotizar» pasa a «Caja de juguetes» con «Todo artista tiene sus juguetes favoritos. Encuentra los tuyos». El carrito vacío muestra el dibujo de Blank en el baño con «¿Tú qué haces aquí? ¡Regresa a la tienda!» y un botón «Ir a la tienda».
- **Redes y carrito (09:05):** «Encuentra a Blank» dice «Pasa a saludar a Blank y manda DM para cotizar», suma X y lleva ícono en cada red (sin el usuario). Nuevo dibujo de Blank con el celular, con el contorno limpio. En el carrito, línea morada entre productos y miniatura junto a cada nombre.
- **Ojo de Blank (16:51):** el ojo abierto de Blank con el celular ahora tiene blanco por dentro y la pupila como círculo negro. A las 18:21, con el visto bueno de Diego, la pupila queda grande, viendo hacia el celular y tapada en parte por él.
- **Generador:** «carrito» ya no está prohibido; la revisión pide «Agregar al carrito» en cada producto.

## 2026-12-13 · v14 recorte del catálogo (propuesta en PR, sin subir)

- **Pedido:** Diego, 13-dic-2026: quedarse con lo fácil de conseguir con los proveedores de «Envíos a mayoristas» y de alta rotación, porque no hay presupuesto. La decisión por producto está en la página de Notion «Variantes por producto: revisar surtido».
- **Productos:** de 71 quedan 43. Salen 28 productos marcados «Sale». Se quedan los marcados «Se queda» y «Por confirmar».
- **Excepción:** las 2 camillas (TATSoul y ComfortSoul) salen en Notion, pero se quedan porque Diego pidió la sección «Camillas y estaciones» ese mismo día. Falta que él decida.
- **PMU:** Perma Blend queda con 10 tonos y Tina Davies con 11, los de la lista de Notion. Li Pigments sale.
- **Tintas:** sin cambios.
- **Textos:** Aftercare ahora dice «Bálsamo y película segunda piel»; Desechables ya no muestra los íconos de aftercare ni de piel sintética.
- **Pruebas:** `--check` OK; revisor de enlaces 54 páginas, 0 errores; flujo de la lista de cotización OK.

## 2026-12-13 · v13 secciones, ink caps y lista de cotización (propuesta en PR, sin subir)

- **Pedido:** Diego, 13-dic-2026 (hora de Monterrey): juntar agujas y cartuchos en una sola sección; agregar las secciones «Camillas y estaciones» y «Aftercare»; subir las fotos pendientes; poder añadir varios productos para pedir una sola cotización; y en ink caps agregar los tamaños que hay.
- **Agujas y cartuchos:** una sola categoría `agujas-y-cartuchos` (7 cartuchos + 2 agujas de barra). Las páginas `categoria/agujas/` y `categoria/cartuchos/` se borran.
- **Camillas y estaciones:** categoría nueva con las 2 camillas que estaban en Máquinas (TATSoul y ComfortSoul). Máquinas ya no dice «Mesas bajo pedido».
- **Aftercare:** categoría nueva con 6 productos que estaban en Desechables: jabón Tattoo Goo, Hustle Butter, Mad Rabbit y las películas Saniderm, Dermalize y Second Skin. El Pro Process Butter de Tattoo Goo y la vaselina se quedan en Desechables porque se usan durante la sesión.
- **Ink caps Saferly:** tamaños #9 (chico), #11 (chico) y #16 (grande), con presentaciones por bolsa, según Microbeau y Painful Pleasures (13-dic). La ficha pasa de «sin verificar» a «parcial».
- **Lista de cotización:** botón «Agregar a mi cotización» en cada producto, «Mi cotización» en el menú y página `cotizacion/` que copia la lista y abre el DM de Instagram. Sin precios, pagos ni checkout; guardada solo en el navegador (localStorage). Menú de escritorio con separaciones de 24/4 px (antes 32/8) para que quepa a 1120 px.
- **Publicación:** `scripts/build_publish.sh` copia también la carpeta `cotizacion/` (sin ella la página daba 404 en la vista previa). `netlify.toml` no cambia.
- **Fotos pendientes:** sin cambios; desde la sesión que preparó esto no se pudieron descargar imágenes. Ver PENDIENTES.md.
- **Pruebas:** `--check` OK. Flujo de la lista probado con jsdom (agregar, sumar repetidos, cambiar cantidad, quitar, copiar texto, vaciar, contador del menú). Revisado en la vista previa a 500 y 1440 px.

## 2026-12-12 · v12 recorte solo de Tintas, solo local, sin subir

- **Pedido:** Diego, 12-dic-2026 13:04 (hora de Monterrey): «Solamente recorta la sección de intas, el resto déjalos como están».
- **Respaldo:** `data/catalogo.json.bak_2026-12-12_1306`.
- **Tintas pasa de 14 a 7.** Se quitaron: negro-de-linea-kuro-sumi, tinta-negra-panthera, sets-de-color-eternal-ink, tintas-de-color-fusion, tintas-de-color-radiant, tintas-de-color-intenze, tintas-de-color-solid-ink. Quedan: tinta-negra-dynamic (5), sets-de-greywash-dynamic (5), sets-gray-wash-eternal-ink, colores-sueltos-eternal-ink (de 67 a 8 colores), tinta-blanca-dynamic (3), mixing-solution-dynamic y mixing-solution-eternal-ink.
- Las demás categorías quedan idénticas. El sitio pasa de 78 a 71 productos.
- Fotos de variante de las tintas que quedan (20), desde el manifest de Sumi; la llave eternal-colores-base se reasigna a colores-sueltos-eternal-ink. scripts/fotos_variantes.py acepta --solo slug1,slug2. «Greywash #20, #40, #60 y #80» no tiene foto propia y usa la foto principal.
- **Pruebas:** --check OK. Rastreador local: 80 páginas, 251 URLs internas, 0 errores. Las 7 páginas quitadas dan 404 y ningún HTML las enlaza.
- **Subida:** no se subió; falta el OK de Diego.

## 2026-12-12 · v9 responsive (celular y monitor), solo local, sin subir

- **Pedido:** Diego, 12-dic-2026 11:13 (hora de Monterrey): «También es importante que la página se vea bien tanto en la pantalla de un teléfono como en un monitor de computadora».
- **Respaldo:** `/workspace/projects/blanksquid-web.bak_2026-12-12_1113`.
- **Cambios (solo `css/estilos.css`, sin tocar textos, marcas ni productos):** marca en tarjetas de producto de 12 a 14 px; «Ver productos (N)» de 13 a 14 px en celular; migas de pan, «Volver al inicio» de BlInk, enlace de categoría del producto y enlaces de fuentes de BlInk con área táctil de al menos 44 px; casilla de BlInk de 22 a 24 px dentro de una etiqueta de 44 px; párrafos anchos de BlInk (editorial, suscripción y cierre) con máximo de 70 caracteres por línea en monitor; logo del pie limitado al ancho disponible (a 320 px medía 300 px); desde 1600 px, contenedor de 1360 px y texto de 19 px.
- **Pruebas:** `--check` OK. Rastreador local: 87 páginas, 113 URLs, 0 errores. Sin desborde horizontal en las 87 páginas a 320, 360, 390, 768, 1280, 1440 y 1920 px.
- **Subida:** no se subió al borrador; falta el OK de Diego.

## [Unreleased]

### Deploy (borrador v8 BlInk en página propia, 2026-12-12 00:18)

- Por el pedido de Diego (00:15) se subió la v8 al borrador con `./scripts/preview.sh --alias=borrador` (sin `--prod`): deploy `6b1ce70184b4b8c33dea737e` en https://borrador--blanksquid.netlify.app. `/blink/` responde 200 con la edición completa, la columna Piel y las imágenes; el botón «Leer BlInk» y el menú llevan a `blink/`. Rastreador sobre el sitio publicado: 87 páginas, 113 URLs internas, 0 errores. Producción `https://blanksquid.netlify.app/` sigue en 404.

### Changed (BlInk en página propia, v8, 2026-12-12 00:15, local)

- Pedido de Diego (00:15): «mejor agrega un botón para ir directo a otra ventana que sea exclusiva para Blink». La edición completa de BlInk pasó a `blink/index.html`, con el encabezado, el menú y el pie del sitio y el enlace «← Volver al inicio». Las anclas internas (Piel, Línea fina, Ojo al mercado, Cartón) siguen funcionando dentro de esa página.
- En el inicio, entre el catálogo y «En Monterrey», queda un bloque corto: logo BlInk, «El periódico del tatuaje · Edición No. 1» y el botón morado «Leer BlInk» hacia `blink/`.
- El enlace «BlInk» del menú apunta a `blink/` en el inicio y a `../../blink/` en las páginas de categoría y producto. El generador ahora ajusta también las rutas `blink/` del encabezado.
- `scripts/preview.sh` copia también `blink/`.

### Deploy (borrador v7 BlInk, 2026-12-12 00:10)

- Diego aprobó el texto de la columna Piel y la subida de BlInk al borrador (2026-12-12 00:09, «Súbela con la columna Piel completa, apruebo ese texto»). Se subió con `./scripts/preview.sh --alias=borrador` (sin `--prod`): deploy `6b1ce56cc88d087d63ea786a` en https://borrador--blanksquid.netlify.app. `#blink` muestra la columna Piel completa y las imágenes (200). Rastreador sobre el sitio publicado: 86 páginas, 112 URLs internas, 0 errores. Producción `https://blanksquid.netlify.app/` sigue en 404.

### Changed (BlInk: imágenes de la tira y el meme, 2026-12-11 23:57, solo local)

- Los marcadores de Zona de Recreo se cambiaron por las imágenes de Nex, convertidas a WebP con Pillow: tres paneles (en fila desde 768 px, apilados en celular) y el meme (1:1 desde 768 px, 4:5 en celular con `<picture>`). La columna Piel sigue igual («Columna en revisión.»). No se subió nada.

### Added (sección BlInk, edición 01, 2026-12-11 23:49, solo local)

- Sección `#blink` en el inicio, entre `#catalogo` y `#en-monterrey`, con formato de periódico: cabezal negro con el logo BlInk de Diego, «El periódico del tatuaje», «Edición No. 1 · Borrador», etiqueta «Borrador · Edición de prueba», índice de anclas, editorial, tres columnas, Zona de Recreo, Suscríbete y cierre con Fuentes. Link «BlInk» en el menú del inicio y de las 81 páginas generadas.
- Copy de `edicion_01.md` (parte «COPY WEB») tal cual, salvo la columna Piel: su texto trata de higiene y seguridad sanitaria y no se publica sin OK expreso de Diego; la columna muestra su etiqueta, su título y «Columna en revisión.».
- Formulario sin envío y sin JS: sin `action`, sin atributo de Netlify, botón `type="button"` con `aria-disabled="true"` y el aviso fijo «Esto es un borrador. Aún no estamos enviando nada.».
- Logo: copia del original de Diego, recortada en los márgenes negros y convertida a WebP (36 KB), en `img/logos/blink-logo.webp`.
- Imágenes de la tira y el meme: marcadores grises; los archivos de Nex aún no están.
- No se subió nada a Netlify.

### Deploy (borrador v6 Tintas, 2026-12-11 23:38)

- Con el sí de Diego (23:37, «Sí, Dexter puede subir al borrador los cambios de la tarjeta Tintas (con marcas, sin precios, no producción)») se subió la v6 al borrador con `./scripts/preview.sh --alias=borrador` (sin `--prod`): deploy `6b1cddca3a2a472cf9655378` en https://borrador--blanksquid.netlify.app. `/categoria/tintas/` (14 productos) y `/producto/tinta-blanca-dynamic/` responden 200; el slug viejo `/producto/tintas-de-color-eternal-ink/` da 404 y nada enlaza a él. Rastreador sobre el sitio publicado: 86 páginas, 107 URLs internas, 0 errores. Producción `https://blanksquid.netlify.app/` sigue en 404.

### Changed (Tintas v6, 2026-12-11 23:37, solo local)

- Cambios pedidos por Sumi con aprobación de Diego («Sí, dale haz los cambios», 23:36): «Tintas de color – Eternal Ink» se separa en «Colores sueltos – Eternal Ink» y «Sets de color – Eternal Ink»; se agregan «Tinta blanca – Dynamic» (modelo Heavy White), «Tintas de color – Fusion» y «Tintas de color – Radiant»; en Intenze y Solid Ink la variante «colores» pasa a «qué colores buscas»; la descripción de Tintas queda «Negro, gris, blanco y color para armar tu paleta.» en el inicio y en la página de categoría. Tintas pasa de 10 a 14 productos; el sitio, de 74 a 78.
- Se eliminó la página `producto/tintas-de-color-eternal-ink/`; ninguna otra página enlazaba a ella. No se subió nada a Netlify.

### Deploy (borrador v5, 2026-12-11 20:10)

- Con el «Confirmado» de Diego (20:10) se subió la v5 al borrador con `./scripts/preview.sh --alias=borrador` (sin `--prod`): deploy `6b1cad301859b6d1ea7f59aa` en https://borrador--blanksquid.netlify.app (incluye `categoria/` y `producto/`). Inicio, categoría Cartuchos y producto responden 200; rastreador: 82 páginas, 103 URLs internas, 0 errores. Producción `https://blanksquid.netlify.app/` sigue en 404.

### Added (catálogo v5: páginas de categoría y de producto, 2026-12-11, solo local)

- Pedido de Diego («necesito que la página funcione…»): cada tarjeta del inicio lleva a `categoria/<slug>/` (cuadrícula de productos estilo tienda: recuadro con imagen o ícono, nombre, marca y botón «Ver producto») y cada recuadro lleva a `producto/<slug>/` (nombre, marca, categoría, descripción, modelos o configuraciones, «Cómo hacer tu pedido» y el botón «Cotiza por DM» al mismo canal de siempre).
- `data/catalogo.json` v5: 7 categorías y 74 productos, uno por marca cuando el producto tiene varias (p. ej. guantes de nitrilo Ambiderm, Adenna y Gorilla). Sin precios, SKU, logos ni World Famous.
- `scripts/generar_catalogo.py` genera inicio, 7 páginas de categoría y 74 de producto, y `--check` valida todo (precio, `$`, World Famous, «tentativo», afirmaciones sanitarias, fotos y enlaces internos rotos).
- `scripts/revisar_enlaces.py`: rastreador local que revisa que cada enlace y recurso interno responda 200.
- `scripts/preview.sh` ahora copia también `categoria/` y `producto/`. No se corrió: nada se subió.

### Removed

- Todas las etiquetas y notas «tentativo/a» del sitio («Productos tentativos», «Marcas tentativas», «Lista y marcas tentativas»). Las listas de la v4 en el inicio se sustituyen por el enlace «Ver productos (N)».
- Interruptor `--con-marcas` / `--sin-marcas`: Diego decidió que sí van marcas; `"mostrar_marcas"` debe ser `true`.

### Changed (catálogo v4, 2026-12-11, solo local)

- `data/catalogo.json` v4: 7 tarjetas (Cartuchos, Agujas, Desechables, Tintas, Máquinas, Fuentes pedales y cables, PMU), con los textos pedidos por Diego vía Mate. Alcohol, Mesas, Pedales y Vendas dejan de ser tarjetas; sus SVG siguen en `img/iconos/`.
- Desechables lleva una fila de 9 íconos pequeños (`"iconos"`) y ocupa 2 columnas (ancho completo entre 768 y 1119 px, donde la grilla pasa a 2 columnas).
- Cada tarjeta lleva su lista de productos tentativos (`"productos"`) de Sumi, y las marcas tentativas quedan guardadas en el JSON, solo como texto.
- Interruptor de marcas: `"mostrar_marcas"` en el JSON (por defecto `false`) y banderas `--con-marcas` / `--sin-marcas` para generar una variante sin tocar el JSON. `index.html` queda **sin marcas** hasta que Diego decida.
- Nota visible bajo el catálogo: «Lista tentativa: puede cambiar. Cotiza por DM lo que buscas.» (con marcas: «Lista y marcas tentativas: pueden cambiar…»).
- El generador busca cada ícono primero en `img/iconos/nuevos/` y luego en `img/iconos/`; si falta, no rompe y lista los faltantes. Sigue rechazando precio y SKU (ya no rechaza marcas); rechaza «World Famous» y logos en los datos.
- Íconos nuevos de Skin integrados: `img/iconos/nuevos/` (desechables, stencil, barreras, grips, limpieza, aftercare, fuentes, pmu).
- Capturas locales: `capturas/2026-12-11_catalogo_v4_{390,1280}_{con,sin}-marcas.png`. Sin deploy: el borrador de Netlify no se tocó.

### Deploy (borrador, catálogo v4 con marcas, 2026-12-11)

- Diego aprobó subir la página («Dexter súbe la página», 19:43) y antes había dicho «Que sí utilice marcas, solo dejemos fuera los precios por el momento». `"mostrar_marcas": true`.
- `./scripts/preview.sh --alias=borrador` (sin `--prod`): deploy `6b1ca6fe0e62e4b5734b04db` → https://borrador--blanksquid.netlify.app. Responde 200, con «Marcas tentativas» y la nota «Lista y marcas tentativas»; el HTML es idéntico al `index.html` local. `https://blanksquid.netlify.app/` sigue en 404: sin producción.
- Ícono nuevo de aftercare de Skin (tubo de crema) visible en la fila de Desechables.
- Capturas del borrador publicado: `capturas/2026-12-11_borrador_v4_390.png` y `_1280.png`.

### Changed (ajuste color e íconos, 2026-11-27)

- Botones principales: Amarillo Flash #FFD400, texto #111111, hover #F5B800. Franja del hero morada con tramo amarillo en corte diagonal.
- Tarjetas de categoría: placa amarilla con ícono junto al nombre, borde superior morado, sin números 01–12. `data/catalogo.json` v3 con campo `icono`; el generador incrusta los SVG de `img/iconos/` (aria-hidden).
- Borrador actualizado en https://borrador--blanksquid.netlify.app (deploy `6b09208b8520177332ba8d64`, alias `borrador`, 0 créditos de producción). Sin `--prod`.

### Borradores (2026-11-26)

- Sitio `blanksquid` en BlankSquid.co. Borradores `6b09185e4d128321bdef9cba` y `6b09186cf64234fbd59de41b` (alias `borrador`). 0 créditos de producción.
- `og:url`, `og:image` y `twitter:image` absolutos al alias del borrador; Facebook en minúsculas.
- Protección de visitante (SSO de equipo, `sso_login`) desactivada en este sitio con sí de Diego («Sí, quita la protección del borrador», vía Mate). Los borradores son públicos. El ajuste del equipo no se tocó. Sigue sin producción. Lighthouse en el alias: móvil 99/100/100/66, escritorio 100/100/100/66 (SEO 66 por `noindex`).

### Added (inicio final, 2026-11-26)

- Inicio final programado según el mockup aprobado de Skin y el copy aprobado de Echo (verbatim): header con logo secundario, hero con Blank, «Qué es BlankSquid», «Qué puedes cotizar» (12 categorías), «Aquí en Monterrey», «Encuentra a Blank» (Instagram, Facebook, TikTok @blanksquid.tats) y pie con logo principal, «Monterrey, N.L.» y «© BlankSquid, 2026». Sin bloque [PENDIENTE] visible.
- Fuentes autoalojadas en WOFF2 (Barlow Condensed 700, Montserrat 400 y 600) con sus licencias OFL.
- Logos SVG oficiales, ilustraciones WebP, favicons (32, 180, 512 px), `og-image.png` y metas Open Graph / Twitter.
- `scripts/generar_catalogo.py` (categorías desde `data/catalogo.json` a HTML estático) y `scripts/captura.mjs` (capturas de página completa).
- Menú móvil (`js/menu.js`) con teclado (Esc) y alternativa sin JS.
- Capturas 390 y 1280 px de página completa.

### Changed

- `data/catalogo.json` v2: textos cortos aprobados por Echo.
- `scripts/preview.sh`: verifica el catálogo y copia los archivos nuevos (fuentes, favicons, og-image).
- `404.html` con la identidad del sitio.
- Contenedor `#hubspot-placeholder` ahora dentro de `<main>`, oculto, sin script.

### Removed

- `data/contacto.json` y `js/catalogo.js` (el número de WhatsApp aún no existe; las categorías ya no se pintan con JS).
- Textos y hueco de logo del andamiaje anterior.

### Added (base local, 2026-11-26)

- `netlify.toml`, `scripts/preview.sh` (solo borradores; rechaza `--prod`), `robots.txt` (Disallow), `.env.example` sin valores y documentación.


## v10 · 2026-12-12 (solo local, sin deploy)
- Catálogo v6: fichas de Sumi (18 verificadas, 42 parciales, 4 genéricas, 14 sin verificar), correcciones aplicadas, complementarios (máx. 2) y listas de colores/variantes.
- Página de producto tipo Amazon: pestañas fijas (Explorar, Detalles, Opiniones, Arriba), galería lista para fotos, selector de opción con chips, cantidad 1/2/3+, «Pedir por Instagram» (copia y abre DM), Lo más destacado + Ver más, acordeones de Especificaciones y Detalles adicionales, Comprados juntos (+ «Pedir los 3»), Productos similares, Opiniones vacías, anterior/siguiente y fuente.
- Fotos de producto en webp (página y miniaturas de tarjetas), solo borrador.
- --check: valida los campos nuevos, rechaza precio con valor, [DUDA], rutas internas, REACH/FDA/regulación, estéril/sterile, antimicrob, germicid, «Vegan» fuera de Spirit, «Comprar ahora»/carrito y calificaciones numéricas; también falla si una imagen referenciada no existe o no está en data/fotos_fuentes.json.
- js/producto.js (solo páginas de producto). scripts/auditar_v10.mjs: desborde, texto < 14 px, áreas táctiles < 44 px, errores de consola y prueba del botón.
- Capturas: capturas/2026-12-12_v10_*.png.


- 2026-12-12 12:0x: borrador v10 (página de producto nueva, catálogo v6 con correcciones de Sumi y fotos de producto) subido al alias borrador con OK de Diego 12:06; deploy 6b1d8d2bbe92bf1361effb26. Producción sin tocar (404).

## v11 · 2026-12-12 (solo local, sin subir)
- Las opciones de variante/color pasan de chips de texto a tarjetas con miniatura y nombre, justo debajo de la foto principal (pedido de Diego vía Sumi, 12:22). Fila con scroll horizontal en celular y en varias líneas en escritorio; la tarjeta elegida lleva borde morado; radios nativos (teclado y lectores de pantalla).
- Al elegir una variante cambia la foto principal (src, alt, width y height); la caja no cambia de tamaño.
- Foto por variante opcional: "foto" en opciones[].grupos[].items[] de catalogo.json, o registrada por scripts/fotos_variantes.py desde /workspace/knowledge/sumi/fotos_variantes/ en data/fotos_fuentes.json → "variantes". Sin foto de variante se usa la foto principal; sin foto, el ícono de la categoría.
- --check falla si una foto de variante referenciada o registrada no existe.
- Capturas: capturas/2026-12-12_v11_*.png.
