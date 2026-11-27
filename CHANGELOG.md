# Changelog

Formato [Keep a Changelog](https://keepachangelog.com/es-ES/1.1.0/).
Las versiones publicadas a producción (cuando existan) irán aquí; cada una equivale a 15 créditos en el plan Free. **Hasta ahora solo hay borradores en Netlify; ningún deploy de producción.**

## [Unreleased]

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
