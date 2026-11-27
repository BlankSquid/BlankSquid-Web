# Pendientes — BlankSquid web

Ninguno de estos marcadores se muestra en el sitio: viven solo aquí (y en comentarios del código).

## Esperan el sí de Diego (vía Mate)

| Pendiente | Dueño | Notas |
| --- | --- | --- |
| Crear/ligar el sitio en Netlify (`init` / `sites:create` / `link`) | Diego (sí explícito) | $0 MXN, plan Free, equipo BlankSquid.co. Se borra desde el panel de Netlify → Site configuration → Delete site. |
| Subir la primera vista previa | Diego (sí explícito) | `./scripts/preview.sh` (borrador, 0 créditos, sin `--prod`, sin dominio). |
| Publicar como producción, quitar `noindex` / `Disallow` | Diego, un sí aparte cada vez | Hoy el sitio es borrador no indexable. |
| [PENDIENTE: confirmar el acento #8B3DFF / #B07CFF] | Diego | En uso «por ahora». |
| [PENDIENTE: OK para usar las poses de Blank v2 de Skin en la web] | Diego | No son del kit oficial. Si no, se quitan las 2 imágenes (`img/ilustraciones/`) y las secciones «Qué es» y «Redes» quedan solo con texto, o con la mascota oficial en negro sobre blanco. |

## Datos que faltan

| Pendiente | Dueño | Notas |
| --- | --- | --- |
| [PENDIENTE: número de WhatsApp] | Diego | Hoy todos los CTA van al DM de Instagram (`https://ig.me/m/blanksquid.tats`). Cuando haya número: ver README (4 `href` + etiquetas, con copy de Echo). |
| [PENDIENTE: verificar los enlaces de Facebook y TikTok] | Echo / Mate / Dexter | **No verificados.** `https://www.facebook.com/BlankSquid.tats` (Mate; Echo/Skin tenían `blanksquid.tats`) y `https://www.tiktok.com/@blanksquid.tats` son las formas convencionales; Echo no pudo abrir los perfiles vivos (13–26 nov). |
| [PENDIENTE: verificar el DM `https://ig.me/m/blanksquid.tats`] | Echo / Diego | Formato estándar de Instagram, no probado en una sesión logueada. Instagram `instagram.com/blanksquid.tats` tiene handle confirmado (17-nov). |
| [PENDIENTE: og:url y og:image absoluta] | Dexter (tras el preview) | `og:image` es relativo (`og-image.png`) y no hay `og:url`. Los scrapers de redes necesitan URL absoluta: se ajusta con la URL del preview o del dominio. |
| [PENDIENTE: dirección, horarios, razón social, teléfono, correo, zona de entrega] | Diego | No hay fuente; el pie solo dice «Monterrey, N.L.» (Echo §2.7). |
| [PENDIENTE: lista de 15–20 desechables] | Sumi + Diego | El adelanto solo trae las 12 categorías generales. |
| [PENDIENTE: fotos de categorías y de producto] | Skin / Diego | No hay fotos reales; las tarjetas van sin imagen (diseño de Skin). `imagen` en `data/catalogo.json` está reservado y sin uso. |
| [PENDIENTE: dominio propio] | Diego | Fuera de alcance, siguiente fase. |
| [PROPUESTA: original y sellado de fábrica] | Diego | Frase propuesta en `docs/dexter.md`; el copy aprobado de Echo **no** la incluye ni dice que Diego la aprobara. **No aparece en el sitio.** |

## Calidad

| Pendiente | Dueño | Notas |
| --- | --- | --- |
| Mate: QA de la implementación con las capturas | Mate | `capturas/2026-11-26_inicio_390.png` y `_1280.png`. |
| Lighthouse real sobre la URL del preview | Dexter | Los números de DECISIONES son de `localhost`; repetir cuando haya preview. |
| Prueba en celular real | Diego / Mate | Solo se probó con Chrome headless. |

## Fuera de alcance (siguiente fase)

Catálogo completo como página propia, ficha de producto, contacto, aviso de privacidad, blog, tienda, dominio propio, publicar como producción, conectar HubSpot CRM (contenedor `#hubspot-placeholder` ya listo; sin script), formulario y analítica.
