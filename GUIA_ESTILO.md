# Guía de estilo y diseño · BlankSquid

Para cualquier IA o persona que edite este sitio (ChatGPT Codex, Claude Code, etc.). Todo lo de aquí sale del código real: `css/estilos.css`, las plantillas de `scripts/generar_catalogo.py` y las páginas generadas (estado v12, 12-dic-2026). Si algo no está definido en el código, se dice «no definido». No inventes estilos nuevos: copia los que ya existen.

## 1. Propósito y reglas de oro

El sitio debe verse como un solo trabajo, hecho por una sola mano. Para eso:

1. **Reusa las clases y variables CSS que ya existen.** Antes de escribir CSS nuevo, busca si ya hay una clase que haga eso.
2. **Nada de fuentes, colores ni frameworks nuevos.** Solo las variables de `:root` y las dos familias de `fonts/`. Sin Tailwind, Bootstrap, Google Fonts ni ningún CDN externo.
3. **Sin paso de build.** HTML + CSS propio y poquísimo JS (`js/menu.js` para el menú, `js/producto.js` para la página de producto y `js/cotizacion.js` para la lista de cotización). No agregues librerías.
4. **Sin analítica, píxeles, cookies ni scripts de terceros** en esta versión.
5. **Mobile first.** El CSS base es para celular; lo demás va en `@media (min-width: …)`.
6. **Prueba a 390 px (celular) y 1440 px (monitor)** antes de proponer un cambio. Revisa también que no haya desbordamiento horizontal.
7. **Texto chico mínimo 14 px** y **áreas táctiles de al menos 44 px** (regla v9 del CSS).
8. **Respeta accesibilidad existente:** enlace «Saltar al contenido» (`.skip`), `:focus-visible` con contorno de 3 px, `alt` en imágenes, `<html lang="es-MX">`.

## 2. Paleta

Variables en `:root` de `css/estilos.css`:

| Variable | Valor | Uso en el código |
|---|---|---|
| `--negro` | `#111111` | Fondo de `body`, secciones `.dark`, encabezado, botones de tarjeta `.prod__btn`, texto sobre blanco y sobre amarillo |
| `--blanco` | `#FFFFFF` | Secciones `.light`, tarjetas `.cat`, texto sobre negro |
| `--niebla` | `#D9D9D9` | Secciones `.mist`, bordes de tarjetas y tablas, texto secundario sobre negro (`.lead`, `.intro`, pie) |
| `--grafito` | `#777777` | Solo líneas y detalles (borde del encabezado, separadores). El comentario del CSS dice: nunca texto chico |
| `--morado` | `#8B3DFF` | Identidad: bordes superiores de `.cat`, borde inferior de cabeceras `.pag-cab`, pestaña activa, opción o variante seleccionada, viñetas. **Aprobado por Diego** (el comentario del CSS todavía dice «propuesta»; es solo un comentario) |
| `--lila` | `#B07CFF` | Énfasis y texto chico sobre negro (`.lema`, handles, hover de enlaces del menú), color de foco en secciones oscuras. Sigue como propuesta pendiente de confirmar por Diego |
| `--amarillo` | `#FFD400` | Botón principal (`.btn--primary`), placas de íconos `.cat__icon`, borde del bloque `.pedido`. **Aprobado por Diego**. Regla del CSS: nunca texto blanco encima ni amarillo como texto sobre blanco; sobre amarillo, texto `#111111` |
| `--amarillo-profundo` | `#F5B800` | Hover del botón principal |

El **morado #8B3DFF** y el **amarillo #FFD400** están **aprobados por Diego** (12-dic-2026). El **lila #B07CFF** sigue como **propuesta pendiente de confirmar por Diego**. No cambies ninguno de estos colores. Los comentarios del CSS todavía dicen «propuesta» para todos; es solo un comentario.

Colores escritos directo en el CSS, sin variable (úsalos solo donde ya están):

| Valor | Dónde |
|---|---|
| `#4A4A4A` | Texto secundario sobre blanco: marca en tarjeta (`.prod__m`), `.pp__sub`, `.sel__n`, `.prevsig__l`, `.mini__m` |
| `#3D3D3D` | Notas: `.pedido__nota`, `.chips__nota`, `.chips__fuente`, `.fuente`, `.vcards__t`, `.tabs__arriba` |
| `#F2F2F2` | Fondo de los recuadros de foto (`.prod__img`, `.pp__img`, `.mini__img`, `.vcard__img`) y del bloque `.pedido` |
| `#fff` | Fondo detrás de las fotos de producto y tarjetas `.mini` |
| `#8A8A8A` | Borde de chips de cantidad, campos y tarjetas de variante |
| `#F7F7F7` | Fondo de los encabezados de fila de `.tabla` |
| `#F3ECFF` | Fondo del chip de cantidad seleccionado |
| `#5A2BB0` | Texto «Pregunta por detalles» (`.pregunta`) |
| `#FFF7CC` | Fondo del aviso `.aviso-sv` (producto sin verificar) |
| `#C9C9C9` | Estrellas vacías de opiniones |
| `#B8B8B8` | Ícono de marcador de posición (`.ph`) |
| `#7a2ef0` | Hover del botón del bloque corto de BlInk (`.blink-teaser__btn`) |

**BlInk** (la sección tipo periódico) tiene su propia subpaleta en `.blink`: `--blink-tinta #111111`, `--blink-negro #000000`, `--blink-crema #F2EBDD` (papel), `--blink-blanco #FFFFFF`, `--blink-niebla #D9D9D9`, `--blink-morado #8B3DFF`, `--blink-lila #B07CFF`. Úsala solo dentro de BlInk.

## 3. Tipografía

- Títulos: `--f-head: "Barlow Condensed", "Arial Narrow", sans-serif`. Solo existe el peso **700** (`fonts/barlow-condensed-700-latin.woff2`). Siempre en mayúsculas (`text-transform: uppercase`).
- Texto y botones: `--f-body: "Montserrat", Arial, sans-serif`. Pesos **400** y **600**.
- Las fuentes son locales (`@font-face`, `font-display: swap`). No cargues otras ni otros pesos (no hay cursivas ni peso 500).
- `body` no define `line-height`; cada clase de texto trae el suyo.

| Clase / elemento | Familia | Tamaño (celular / ≥768 / ≥1120) | Interlineado | Peso |
|---|---|---|---|---|
| `.h1` (inicio) | Barlow Condensed | 56 / 80 / 104 px | .95 / .95 / .92 | 700 |
| `.h2` | Barlow Condensed | 44 / 60 / 72 px | 1 / 1 / .95 | 700 |
| `.h2--xl` (Monterrey) | Barlow Condensed | igual que `.h2`; ≥1120: 112 px | ≥1120: .9 | 700 |
| `.lema` | Barlow Condensed, color lila | 22 / 22 / 26 px | 1.1 | 700 |
| `.pag-h1` (categoría) | Barlow Condensed | 44 / 64 px | 1 | 700 |
| `.pp__h1` (producto) | Barlow Condensed | 40 / 56 px | 1 | 700 |
| `.bloque__t`, `.pedido__t` | Barlow Condensed | 28 px | 1.05 | 700 |
| `.cat__t` | Barlow Condensed | 19 / 28 px | 1.05 | 700 |
| `.lead` | Montserrat, color niebla | 17 / 18 / 20 px | 28 / 30 / 32 px | 400 |
| `.body`, `.intro` | Montserrat | 16 / 18 px (≥1600: 19 px) | 26 / 30 px (≥1600: 32 px) | 400 |
| `.btn` | Montserrat | 16 px (`.btn--sm`: 15 px) | 1 | 600 |
| `.prod__n` (nombre en tarjeta) | Montserrat | 14 / 15 px | 20 px | 600 |
| `.prod__m` (marca en tarjeta) | Montserrat, mayúsculas | 14 px | 20 px | 600 |
| Menú `.nav__list a` | Montserrat | 18 px; ≥1120: 15 px | — | 600 |

Letter-spacing de títulos: `.005em`. Etiquetas en mayúsculas chicas (`.prod__m`, `.pp__cat`, `.pp__sub`): `.04em` o `.06em`.

## 4. Espaciado, anchos, breakpoints, bordes

- **Contenedor:** `.wrap` con `max-width: 1280px`, centrado, padding lateral `--pad-x`. Desde 1600 px, `max-width: 1360px`.
- **Padding lateral `--pad-x`:** 20 px en celular, 40 px desde 768 px.
- **Padding vertical de sección `--sec-y`:** 64 px celular, 96 px desde 768, 120 px desde 1120.
- **Alto del encabezado `--header-h`:** 104 px (fijo, sticky).
- **Breakpoints:** `768px` (tablet), `1120px` (escritorio; el menú pasa de botón a barra), `1600px` (monitor grande). No hay otros.
- **Cuadrículas:** categorías `.cats`: 2 / 3 / 4 columnas. Productos `.prods`: 2 / 3 / 4 columnas. Separación 12 px en celular, 16 px desde 768.
- **Radios:** 4 px es el estándar (botones, tarjetas, bloques). Excepciones existentes: 2 px en el recuadro de foto, 6 px en la miniatura de variante `.vcard__img`, 8 px en `.prod__btn`, 22 px en los chips de cantidad (píldora), 0 en BlInk.
- **Sombras:** no hay sombras difusas. Solo contornos: `.cat:hover` → `0 0 0 3px` amarillo; `.prod__a:hover` → `0 2px 0` negro; variante seleccionada → `0 0 0 1px` morado.
- **Bordes:** 1 px `--niebla` en tarjetas y tablas sobre blanco; 1 px `--grafito` en encabezado y pie; franjas de 4 px morado (cabecera de categoría, borde inferior del menú móvil); borde izquierdo de 6 px (morado en `.callout`, amarillo en `.pedido`).
- **Botones:** `.btn` alto mínimo 56 px (`.btn--sm` 48 px), padding 0 28 px, borde 2 px. Variantes: `.btn--primary` (amarillo), `.btn--ghost` (contorno blanco, para fondos oscuros), `.btn--ghost-dark` (contorno negro, para fondos blancos).
- **Transiciones:** .15s–.2s. Con `prefers-reduced-motion: reduce` se desactivan.

## 5. Componentes

Los fragmentos son versiones mínimas del HTML real. **Las páginas de categoría y producto y las tarjetas de categoría del inicio las escribe el generador**: para cambiarlas, edita `data/catalogo.json` o la plantilla en `scripts/generar_catalogo.py` (ver sección 8).

### Encabezado y menú (`index.html`, copiado a todas las páginas)

```html
<header id="encabezado" class="header">
  <div class="wrap header__row">
    <a class="header__logo" href="#inicio"><img src="img/logos/Logo_Secundario_Blanco.svg" alt="Logo de BlankSquid" width="180" height="70"></a>
    <nav class="nav" id="nav" aria-label="Secciones del inicio">
      <ul class="nav__list"><li><a href="#catalogo">Catálogo</a></li><!-- … --></ul>
      <a class="btn btn--primary btn--sm nav__cta" href="https://ig.me/m/blanksquid.tats" rel="noopener">Cotiza por DM</a>
    </nav>
    <button class="menu-btn" type="button" aria-expanded="false" aria-controls="nav" aria-label="Abrir menú"><span></span><span></span><span></span></button>
  </div>
</header>
```
Logo del encabezado: 180 px de ancho (mínimo del kit). Menú móvil: `js/menu.js` agrega `.is-open` al encabezado.

### Cuadrícula de categorías (inicio, entre `<!-- catalogo:inicio -->` y `<!-- catalogo:fin -->`)

```html
<ul class="cats">
  <li class="cat" data-id="tintas">
    <div class="cat__head"><span class="cat__icon"><!-- SVG en línea, class="cat__svg" --></span>
      <h3 class="cat__t"><a class="cat__link" href="categoria/tintas/">Tintas</a></h3></div>
    <p class="cat__d">Negro, gris, blanco y color para armar tu paleta.</p>
    <span class="cat__go" aria-hidden="true">Ver productos (7) →</span>
  </li>
</ul>
```
Tarjeta blanca con borde superior morado de 4 px y placa de ícono amarilla. Algunas categorías llevan una fila `<ul class="cat__icons">`.

### Tarjeta de producto (página de categoría)

```html
<ul class="prods">
  <li class="prod"><a class="prod__a" href="../../producto/tinta-negra-dynamic/">
    <span class="prod__img"><img class="prod__foto" src="../../img/productos/mini/tinta-negra-dynamic.webp" alt="…" width="400" height="400" loading="lazy" decoding="async"></span>
    <span class="prod__n">Dynamic Black Tattoo Ink</span><span class="prod__m">Dynamic Color</span>
    <span class="prod__btn">Ver producto</span></a></li>
</ul>
```
Sin foto, el recuadro muestra `<span class="ph">` con el ícono de la categoría. El botón de la tarjeta dice «Ver producto» (negro, pasa a morado al pasar el cursor). La página de categoría cierra con `.pag-pie`: «Cotiza por DM» (`.btn--primary`) y «Ver todas las categorías» (`.btn--ghost-dark`).

### Página de producto (`body.pg-producto`)

Orden real: migas de pan (`.migas`) → pestañas → galería + datos + compra → anterior/siguiente → «Comprados juntos habitualmente» → «Lo más destacado» con acordeones → «Cómo hacer tu pedido» → «Opiniones de clientes» → «Productos similares» → botón «← Ver todos los de …».

**Pestañas** (fijas bajo el encabezado):
```html
<nav class="tabs" aria-label="Secciones del producto"><div class="wrap tabs__row">
  <a class="tabs__a" href="#explorar">Explorar</a><a class="tabs__a" href="#detalles">Detalles</a>
  <a class="tabs__a" href="#opiniones">Opiniones</a>
  <a class="tabs__a tabs__arriba" href="#arriba" aria-label="Volver arriba">↑ Arriba</a>
</div></nav>
```

**Galería y tarjetas de variante con miniatura** (las variantes van justo debajo de la foto principal):
```html
<div class="pp" id="explorar" data-estado="parcial">
  <div class="pp-galeria" data-galeria>
    <div class="pp__img" data-principal><img class="prod__foto" src="…" alt="…" width="1200" height="1200" fetchpriority="high"></div>
    <ul class="pp-galeria__mini" hidden></ul><!-- reservado para más fotos; hoy va vacío -->
    <fieldset class="sel vsel" data-sel>
      <legend class="sel__l">Color: <strong data-sel-nombre>elige una opción</strong> <span class="sel__n">(8 opciones)</span></legend>
      <p class="sel__inc" data-sel-incluye hidden></p>
      <div class="vcards"><div class="vcards__g" role="presentation">
        <label class="vcard"><input type="radio" name="opcion" value="Lining Black" data-src="…" data-w="1200" data-h="1200" data-chica="0" data-alt="…">
          <span class="vcard__img"><img class="vcard__foto" src="…/mini/lining-black.webp" alt="" width="160" height="160" loading="lazy"></span>
          <span class="vcard__n">Lining Black</span></label>
        <!-- … -->
      </div></div>
    </fieldset>
  </div>
  <div class="pp__info"> … </div>
</div>
```
En celular las tarjetas de variante se deslizan en horizontal; desde 768 px se acomodan en varias filas. La seleccionada lleva borde morado de 3 px. Al elegir una, `js/producto.js` cambia la foto principal.

**Datos, cantidad y botón de pedido:**
```html
<div class="pp__info">
  <p class="pp__cat"><a href="../../categoria/tintas/">Tintas</a> <span class="pp__tipo">· Tintas de color</span></p>
  <h1 class="pp__h1">Colores sueltos Eternal Ink</h1>
  <p class="pp__marca"><span>Marca:</span> Eternal Ink</p>
  <p class="pp__desc">…</p>
  <form class="compra" data-compra data-nombre="…" data-marca="…" data-etiqueta="Color" data-indica="…" onsubmit="return false">
    <fieldset class="cant"><legend class="sel__l">Cantidad</legend>
      <div class="cant__ops">
        <label class="chip"><input type="radio" name="cantidad" value="1" checked><span>1</span></label>
        <label class="chip"><input type="radio" name="cantidad" value="2"><span>2</span></label>
        <label class="chip"><input type="radio" name="cantidad" value="3+"><span>3+</span></label>
        <label class="cant__num"><span class="sr">Cantidad exacta</span><input type="number" name="cantidad_num" min="3" max="999" value="3"></label>
      </div></fieldset>
    <a class="btn btn--primary btn-ig pp__cta" href="https://ig.me/m/blanksquid.tats" rel="noopener" data-pedido>Pedir por Instagram</a>
    <p class="toast" role="status" aria-live="polite" data-toast hidden></p>
    <details class="texto-pedido" data-texto-wrap><summary>Ver el texto del pedido</summary><textarea readonly rows="6" data-texto aria-label="Texto del pedido">…</textarea></details>
  </form>
</div>
```
«Pedir por Instagram» copia el texto del pedido, muestra «Texto copiado, pégalo en el chat» y abre el DM. Debajo va «Agregar a mi cotización» (`.btn--ghost-dark .btn-ig`, `data-agregar`), que guarda producto, opción y cantidad en la lista de cotización. No cambies los atributos `data-*`: el JS depende de ellos.

### Lista de cotización (`cotizacion/index.html`, la escribe el generador)

Enlace «Mi cotización» en el menú (`.nav__cot`, con contador `[data-cot-n]`). La página usa `.pag-cab`, `.cot` (lista con cantidad editable y «Quitar»), «Pedir cotización por Instagram» (`.btn--primary .btn-ig`), «Vaciar lista» (`.btn--ghost-dark`), `.toast`, `.texto-pedido` y el bloque `.pedido` con los pasos. Toda la lógica está en `js/cotizacion.js`, que se carga en todas las páginas.

**Anterior / siguiente:**
```html
<nav class="prevsig" aria-label="Otros productos de Tintas">
  <a class="prevsig__a" href="…" rel="prev"><span class="prevsig__f" aria-hidden="true">←</span><span><span class="prevsig__l">Anterior</span><span class="prevsig__n">…</span></span></a>
  <a class="prevsig__a prevsig__a--sig" href="…" rel="next"><span><span class="prevsig__l">Siguiente</span><span class="prevsig__n">…</span></span><span class="prevsig__f" aria-hidden="true">→</span></a>
</nav>
```

**Comprados juntos** (máximo 2 complementos, más el producto actual):
```html
<section class="bloque" aria-labelledby="juntos-t">
  <h2 id="juntos-t" class="bloque__t">Comprados juntos habitualmente</h2>
  <div class="juntos"><a class="mini" href="…"><span class="mini__eti">Este producto</span><span class="mini__img">…</span><span class="mini__n">…</span><span class="mini__m">…</span></a>
    <span class="juntos__mas" aria-hidden="true">+</span><a class="mini" href="…">…</a></div>
  <ul class="juntos__razones"><li><strong>Ink caps:</strong> …</li></ul>
  <a class="btn btn--primary btn-ig" href="https://ig.me/m/blanksquid.tats" rel="noopener" data-pedido-combo="… | …">Pedir los 3 por Instagram</a>
</section>
```

**Lo más destacado, acordeones y fuente:**
```html
<section class="bloque" id="detalles" aria-labelledby="destacado-t">
  <h2 id="destacado-t" class="bloque__t">Lo más destacado</h2>
  <table class="tabla tabla--dest"><tbody><tr><th scope="row">Marca</th><td>Eternal Ink</td></tr><!-- … --></tbody></table>
  <h3 class="pp__sub">Acerca de este producto</h3><ul class="pp__lista"><li>…</li></ul>
  <details class="acor"><summary>Especificaciones del producto</summary><div class="acor__c"><table class="tabla">…</table></div></details>
  <details class="acor"><summary>Detalles adicionales</summary><div class="acor__c">…</div></details>
  <p class="fuente">Fuente: … Consultado el …</p>
</section>
```
Si falta un dato, se muestra `<span class="pregunta">Pregunta por detalles</span>`. No lo rellenes con datos inventados.

**Cómo hacer tu pedido:** `<section class="pedido">` con `<h2 class="pedido__t">` y `<ol class="pedido__pasos">`.

**Opiniones** (vacías a propósito hasta que haya opiniones reales):
```html
<section class="bloque" id="opiniones" aria-labelledby="opiniones-t">
  <h2 id="opiniones-t" class="bloque__t">Opiniones de clientes</h2>
  <div class="opiniones">
    <p class="opiniones__est"><!-- 5 × --><span class="estrella" aria-hidden="true">★</span><span class="sr">Sin calificaciones todavía</span></p>
    <p class="opiniones__t">Aún no hay opiniones</p>
    <p class="opiniones__d">Cuando haya opiniones reales de clientes, aparecerán aquí.</p>
  </div>
</section>
```

**Productos similares:** `<section class="bloque">` con `<h2 class="bloque__t">Productos similares</h2>` y `<ul class="tira">` de `<li>` con tarjetas `.mini` (tira horizontal con scroll).

### Pie (copiado de `index.html`)

```html
<footer class="footer dark">
  <div class="wrap footer__grid">
    <img class="footer__logo" src="img/logos/Logo_Principal_Blanco.svg" width="300" height="274" loading="lazy" alt="…">
    <div class="footer__info">
      <p class="footer__brand">BlankSquid · The Artists' Toy Shop</p>
      <p class="footer__place">Monterrey, N.L.</p>
      <a class="btn btn--primary" href="https://ig.me/m/blanksquid.tats" rel="noopener">Cotiza por DM</a>
    </div>
    <ul class="footer__social"><li><a href="https://www.instagram.com/blanksquid.tats/" rel="me noopener">Instagram</a></li><!-- Facebook, TikTok --><li class="footer__handle">@blanksquid.tats</li></ul>
  </div>
  <div class="wrap footer__bottom"><div class="footer__bar"><p class="copy">© BlankSquid, 2026</p></div></div>
</footer>
```
Logo del pie: 300 px (mínimo del kit), con `max-width: 100%`.

## 6. Imágenes

- **Formato:** las fotos de producto son `.webp`. El generador acepta en `foto` rutas `img/productos/…` con `.webp`, `.jpg`, `.jpeg` o `.png`; las fotos de variante solo `.webp`. Logos en SVG; íconos de categoría en SVG (`img/iconos/` e `img/iconos/nuevos/`).
- **Carpetas y tamaños reales:**
  - `img/productos/<slug>.webp`: foto principal. Cuadrada; la mayoría mide 1200×1200 o 1000×1000 (hay otras medidas).
  - `img/productos/mini/<slug>.webp`: miniatura para tarjetas, 400 px de ancho.
  - `img/productos/variantes/<slug>/<variante>.webp`: foto de cada variante, 1200×1200.
  - `img/productos/variantes/<slug>/mini/<variante>.webp`: miniatura de la tarjeta de variante, 160×160.
- **Registro obligatorio:** toda foto de producto debe estar en `data/fotos_fuentes.json` (clave `fotos`, con `archivo`, `mini`, medidas y fuente); si no, `--check` falla. Las fotos de variante van en la clave `variantes` (por slug y nombre de opción). Ojo: si una opción trae el campo `foto`, el generador la usa aunque no esté registrada; aun así, regístrala siempre con su fuente.
- Las fotos vienen de sitios de marca o distribuidores y **solo están autorizadas para el borrador**; antes de producción hay que pedir permiso a cada proveedor.
- **Alt:** el generador pone «nombre + marca» del producto. Las miniaturas de variante llevan `alt=""` porque el nombre va al lado. Mantén ese criterio.
- Usa siempre `width` y `height`, `decoding="async"`, `loading="lazy"` salvo la foto principal del producto (`fetchpriority="high"`).
- No agregues logos de marcas: las marcas van solo como texto.

## 7. Tono y contenido

- Español mexicano informal, de tú, directo.
- **Precios:** Diego aprobó (12-dic-2026) que el sitio lleve precios. Muestra **solo precios que Diego dé o apruebe**; **nunca inventes ni estimes precios**. Mientras un precio no exista, no lo pongas. Nota técnica: hoy `scripts/generar_catalogo.py` todavía rechaza precios (`--check` falla si hay un campo `precio` o un texto con `$`, MXN o USD); para mostrar precios primero hay que ajustar el generador, y eso no se hace sin encargo.
- **Sin SKU.** Sin «Comprar ahora», sin pagos en línea ni checkout (los pagos en línea siguen sin aprobar).
- **Lista de cotización (Diego, 13-dic-2026).** Diego pidió poder «añadir al carrito» para que el cliente pida la cotización de varios productos a la vez. Se hizo como **lista de cotización**, no como tienda: botón «Agregar al carrito» en cada producto, ícono de Blank manejando un carrito en el menú (en lugar de «Mi cotización»; dibujo de Diego, `img/iconos/carrito-blank.webp`) y página `cotizacion/` («Mi carrito») que copia la lista y abre el mismo DM de Instagram. Sin precios (hasta que Diego los dé), sin pagos y sin checkout. Diego pidió el 13-dic-2026 usar la palabra «carrito»; «Comprar ahora» sigue prohibido. La lista se guarda solo en el navegador del cliente (`localStorage`, clave `bsCotizacion`); no usa cookies ni manda datos a ningún servidor.
- **Sin afirmaciones de salud, seguridad sanitaria ni regulatorias** sobre insumos de tatuaje (estéril, certificado, hipoalergénico, no tóxico, FDA, REACH, etc.).
- **No inventes** especificaciones, reseñas, calificaciones, contactos, zonas de entrega ni textos legales. Si falta un dato: «Pregunta por detalles». La sección de opiniones se queda vacía.
- **«Vegan» solo en productos Spirit** (como nombre de versión).
- Nada de «World Famous», «tentativo/a» ni marcadores internos como `[DUDA…]`.
- **Pedidos por Instagram:** el botón «Pedir por Instagram» (y «Cotiza por DM») apunta a `https://ig.me/m/blanksquid.tats`. El botón copia el texto del pedido (producto, marca, variante, cantidad) y abre el chat.
- Datos personales de Diego: no se publican salvo que él los indique como contacto del negocio.

## 8. Flujo de trabajo

1. **Qué se genera y qué no (verificado en el código):**
   - `scripts/generar_catalogo.py` escribe el bloque del inicio entre `<!-- catalogo:inicio -->` y `<!-- catalogo:fin -->`, todas las páginas `categoria/<slug>/index.html` y `producto/<slug>/index.html`, la página `cotizacion/index.html`, y borra las páginas que ya no tienen datos. **No edites ese HTML a mano:** se pierde al regenerar y `--check` lo marca como desfasado.
   - **No se generan:** el resto de `index.html` (encabezado, hero, secciones, pie), `blink/index.html` y `404.html`. Esos sí se editan a mano, con cuidado. El encabezado y el pie de todas las páginas se copian de `index.html`, así que un cambio ahí se propaga al regenerar.
2. Para cambiar productos, textos de ficha, variantes o complementos: edita `data/catalogo.json` (campos permitidos: ver el encabezado del generador). Para cambiar la estructura o el marcado: edita la plantilla en el generador. Para estilos: `css/estilos.css`.
3. Regenera: `python3 scripts/generar_catalogo.py`.
4. **Antes de proponer cualquier cambio:** `python3 scripts/generar_catalogo.py --check` debe terminar en «OK». Revisa en local con `python3 -m http.server` a 390 px y 1440 px.
5. Haz commits pequeños y describe qué cambiaste.
6. **Nunca publiques.** No ejecutes `netlify deploy` (ni con `--prod` ni sin él), no corras `scripts/preview.sh`, no cambies `netlify.toml`, configuración, dominios ni variables de Netlify. Publicar el borrador o producción requiere el OK explícito de Diego.
7. No abras ni copies archivos de credenciales (`.env`, tokens, configuración de Netlify).
