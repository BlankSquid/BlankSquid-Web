# Pendientes — BlankSquid web

## Bloquean un preview o la página final

| Marcador | Dueño | Notas |
| --- | --- | --- |
| [PENDIENTE: número WhatsApp] | Diego, vía Mate | Hoy los botones apuntan a `#`. El sitio no se publica a producción sin el número real; un borrador sí podría, con el sí de Diego. |
| [PENDIENTE: textos del inicio — Echo] | Echo, luego QA de Mate | Hero, SEO final y alts cuando existan imágenes. |
| [PENDIENTE: diseño del inicio — Skin] | Skin, luego QA de Mate | Dexter programa la página final solo después del OK de Mate. |
| [PENDIENTE: archivo oficial del Brand Kit] | Skin / Diego | PDF, ZIP y PNG están en la biblioteca de ChatGPT, no en el box. `/workspace/knowledge/skin/marca/` no existe. No redibujar el logo. |
| [PENDIENTE: Diego confirma el acento] | Diego, vía Mate | Valor por defecto del prompt: Morado Calamar #8B3DFF. |
| [PENDIENTE: confirmar URL exacta de Instagram, Facebook y TikTok] | Dexter, cuando se puedan abrir los perfiles | Handle documentado: @blanksquid.tats. Instagram usa la URL convencional, no verificada en este turno. Facebook y TikTok van sin enlace. |
| Crear el sitio en Netlify (`init` / `sites:create` / `link`) | Diego (sí explícito) | Costo $0 MXN, plan Free, equipo BlankSquid.co si sigue vigente. Cómo se borra: panel de Netlify → Site configuration → Delete site. |
| Subir la primera vista previa | Diego (sí explícito) | Comando: `./scripts/preview.sh` (ver README). 0 créditos. Sin `--prod` y sin dominio. |

## Contenido y datos

| Marcador | Dueño | Notas |
| --- | --- | --- |
| [PENDIENTE: lista de 15–20 desechables cuando Sumi y Diego la elijan] | Sumi + Diego | El adelanto de ahora solo trae categorías generales. |
| [PENDIENTE: dirección, horarios, razón social y teléfono — no hay fuente] | Diego, vía Mate | El pie solo dice «Monterrey, N.L.» y las redes. |
| [PENDIENTE: correo de contacto público del negocio] | Diego, vía Mate | Lista de `docs/dexter.md` §13. |
| [PENDIENTE: zona de entrega] | Diego, vía Mate | Idem. |
| [PENDIENTE: propuesta de valor en una frase y texto de «Nosotros»] | Echo / Mate | «Nosotros» es siguiente fase como página; la frase sí va en el inicio cuando Echo la escriba. |
| [PENDIENTE: Barlow Condensed y Montserrat autoalojadas] | Dexter, cuando Skin entregue la licencia y los archivos | Hoy: pila del sistema, sin Google Fonts. |
| [PENDIENTE: imágenes de categorías, favicon e imagen Open Graph] | Skin | Las tarjetas muestran un hueco. |
| [PROPUESTA: original y sellado de fábrica] | Diego | Frase de `docs/dexter.md`; **no** aparece como copia publicada. |

## Fuera de alcance (siguiente fase)

- Catálogo completo como página propia, ficha de producto, contacto, aviso de privacidad, blog, tienda.
- Dominio propio o decidir el subdominio `*.netlify.app`.
- Publicar como producción (`--prod`) y quitar `noindex`.
- Conectar HubSpot CRM (el hueco `#hubspot-placeholder` ya está, inerte).
- Formulario y cookies/analítica de terceros (no van en la v1).
