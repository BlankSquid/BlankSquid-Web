# Pendientes — BlankSquid web

Ninguno de estos marcadores se muestra en el sitio: viven solo aquí (y en comentarios del código).

## Esperan el sí de Diego (vía Mate)

| Pendiente | Dueño | Notas |
| --- | --- | --- |
| Publicar como producción, quitar `noindex` / `Disallow` | Diego, un sí aparte cada vez | Hoy el sitio es borrador no indexable. |
| [PENDIENTE: confirmar paleta e íconos] | Diego | Morado, lila, Amarillo Flash #FFD400, Amarillo profundo #F5B800 y el set de 12 íconos de Skin son propuesta (no están en el PDF del kit). |

## Resuelto el 2026-11-27

- Ajuste v2 (amarillo + íconos) subido al mismo alias https://borrador--blanksquid.netlify.app (deploy `6b09208b8520177332ba8d64`, sin producción), con sí de Diego vía Mate.
- Lighthouse en el alias (v2): móvil 95/100/100/66, escritorio 100/100/100/66. SEO 66 por `noindex`.

## Resuelto el 2026-11-26

- Sitio `blanksquid` creado en BlankSquid.co y borrador en https://borrador--blanksquid.netlify.app (sin producción).
- Protección de visitante (SSO de equipo) quitada en el sitio `blanksquid` con sí de Diego (vía Mate). El borrador es público. Ver DECISIONES.md.
- Lighthouse sobre https://borrador--blanksquid.netlify.app/: móvil 99/100/100/66, escritorio 100/100/100/66. SEO 66 por `noindex` (intencional).

- Sí de Diego (vía Mate) para crear el sitio y subir el borrador: ver DECISIONES.md.
- Acento #8B3DFF / #B07CFF y poses de Blank de Skin: Diego dijo «Usen ambos».
- CTA «Cotiza por DM» confirmado por Mate; Facebook en minúsculas.

## Datos que faltan

| Pendiente | Dueño | Notas |
| --- | --- | --- |
| [PENDIENTE: número de WhatsApp] | Diego | Hoy todos los CTA van al DM de Instagram (`https://ig.me/m/blanksquid.tats`). Cuando haya número: ver README (4 `href` + etiquetas, con copy de Echo). |
| [PENDIENTE: verificar los perfiles vivos de Facebook y TikTok] | Echo / Mate | Mate aprobó `https://www.facebook.com/blanksquid.tats` y `https://www.tiktok.com/@blanksquid.tats`, pero nadie ha abierto los perfiles vivos (Echo no pudo, 13–26 nov). |
| [PENDIENTE: verificar el DM `https://ig.me/m/blanksquid.tats`] | Echo / Diego | Formato estándar de Instagram, no probado en una sesión logueada. Instagram `instagram.com/blanksquid.tats` tiene handle confirmado (17-nov). |
| [PENDIENTE: og:url y og:image a la URL final] | Dexter | Hoy apuntan al alias del borrador `https://borrador--blanksquid.netlify.app`. Cambiar al publicar. |
| [PENDIENTE: dirección, horarios, razón social, teléfono, correo, zona de entrega] | Diego | No hay fuente; el pie solo dice «Monterrey, N.L.» (Echo §2.7). |
| [PENDIENTE: lista de 15–20 desechables] | Sumi + Diego | El adelanto solo trae las 12 categorías generales. |
| [PENDIENTE: fotos de categorías y de producto] | Skin / Diego | No hay fotos reales; las tarjetas van sin imagen (diseño de Skin). `imagen` en `data/catalogo.json` está reservado y sin uso. |
| [PENDIENTE: dominio propio] | Diego | Fuera de alcance, siguiente fase. |
| [PROPUESTA: original y sellado de fábrica] | Diego | Frase propuesta en `docs/dexter.md`; el copy aprobado de Echo **no** la incluye ni dice que Diego la aprobara. **No aparece en el sitio.** |

## Calidad

| Pendiente | Dueño | Notas |
| --- | --- | --- |
| Mate: QA de la implementación con las capturas | Mate | `capturas/2026-11-26_inicio_390.png` y `_1280.png`. El borrador ya es público: https://borrador--blanksquid.netlify.app |
| Prueba en celular real | Diego / Mate | Solo se probó con Chrome headless. |

## Fuera de alcance (siguiente fase)

Catálogo completo como página propia, ficha de producto, contacto, aviso de privacidad, blog, tienda, dominio propio, publicar como producción, conectar HubSpot CRM (contenedor `#hubspot-placeholder` ya listo; sin script), formulario y analítica.

## Catálogo v4 (2026-12-11, solo local)

| Pendiente | Dueño | Notas |
| --- | --- | --- |
| [PENDIENTE: ¿se muestran las marcas?] | Diego | Sumi transmitió que sí; Mate, que no. Las marcas están en `data/catalogo.json`. Para mostrarlas: `"mostrar_marcas": true` y correr `python3 scripts/generar_catalogo.py`. Hoy `index.html` está sin marcas. |
| [PENDIENTE: aftercare.svg nuevo de Skin] | Skin | Skin lo está rehaciendo con el mismo nombre en `img/iconos/nuevos/`. Cuando llegue, volver a correr el generador. |
| [PENDIENTE: subir el catálogo v4 al borrador] | Diego (sí explícito) | Solo local. El borrador se sube cuando Diego lo apruebe; producción nunca sin su «sí» aparte. |
| [PENDIENTE: aprobar listas de productos tentativos] | Diego | Incluye «Agujas de barra (por confirmar)» y «Máquinas PMU» (opcional). |

## Catálogo v5 (2026-12-11, solo local, esperando capturas y OK de Diego)

| Pendiente | Dueño | Notas |
| --- | --- | --- |
| Revisar las 74 descripciones y los nombres de producto | Sumi o Diego | Son textos cortos y neutros hechos desde `catalogo_productos.md`; nadie con conocimiento del producto los ha validado. |
| Fotos de producto | Diego / Skin | Hoy todos los recuadros llevan el ícono de la categoría. Para agregar una: poner el archivo en `img/productos/` y llenar `foto` en el JSON. |
| Confirmar si se llevan «Agujas de barra» | Diego | Antes iban «por confirmar»; en la v5 salen como producto normal (Kingpin, Dragonhawk) porque Diego pidió quitar lo tentativo. |
| Confirmar «Máquinas PMU» (Microbeau, Bronc PMU) y las mesas y camillas (TATSoul, Comfort Soul) | Diego | Venían como opcionales o «bajo pedido». |
| Subir la v5 al borrador | Diego (sí explícito) | No se ha subido. Producción, con «sí» aparte. |
| Texto de introducción del catálogo («Un adelanto de lo que cotizamos…») | Echo / Mate | Sigue el texto aprobado; con catálogo completo quizá convenga cambiar «adelanto». |
| Datos de pago y entrega | Diego | El pedido hoy es solo por DM de Instagram; no hay WhatsApp, pago ni entrega publicados. |

## Sección BlInk (2026-12-11, solo local)

| Pendiente | Dueño | Notas |
| --- | --- | --- |
| Subir BlInk al borrador | Diego (sí directo) | No se subió. Además falta decidir la columna Piel. |
| Columna Piel: publicar o no el texto de higiene y seguridad | Diego | Hoy dice «Columna en revisión.». |
| ~~Cambiar los marcadores por las imágenes de Nex~~ | Dexter | Hecho en local el 2026-12-11: `img/blink/ed01-tira-p1.webp`, `ed01-tira-p2.webp`, `ed01-tira-p3.webp`, `ed01-meme.webp` (1:1) y `ed01-meme-4x5.webp` (celular, vía `<picture>`). Falta el QA de Skin y el OK de Diego sobre las imágenes. |
| Medir el crema real | Skin / Diego | Se usa `#F2EBDD`. |
| URL de La Lista (Línea fina) | Echo | No se enlazó. |
| Aviso de privacidad, herramienta de correo y enlace de WhatsApp | Diego | Sin ellos el formulario no puede enviar. |
| Validación del Tatuador de Línea fina (y de Piel) | Sumi | El copy la marca pendiente. |



## Pendientes v10 (2026-12-12)
- Permiso de cada proveedor para sus fotos antes de producción.
- Fichas «sin verificar» (14) y [DUDA]: Sumi o Diego (Empire, Clean Cosmetics, Saferly, Metrex, Second Skin, Bishop, fuente Cheyenne, mixing Eternal, grip Kwadron, guantes Adenna).
- Kuro Sumi: confirmar si se vende Outlining Ink o Fine Line Black. Alcohol: tipo y concentración.
- Producción: necesita el «sí» de Diego.

## Pendientes v13 (2026-12-13)
- Fotos que faltan (siguen con el ícono de la categoría): green soap Clean Cosmetics, Metrex CaviCide, Metrex CaviWipes, MadaCide-FD, película Second Skin, fuente de poder Cheyenne, y los genéricos sin marca (cubrebocas, alcohol, contenedor RPBI, vaselina). Para los genéricos no hay foto de marca: Diego decide si se usa foto propia.
- Estaciones de trabajo: la categoría «Camillas y estaciones» solo tiene las 2 camillas; faltan productos de estación (mesas de trabajo, carritos, lámparas) con fuente de marca.
- Ink caps: falta foto de los tamaños #11 y #16 (hoy usan la foto del #9) y confirmar qué tamaños se van a surtir.
- Redirecciones de `categoria/agujas/` y `categoria/cartuchos/` a `categoria/agujas-y-cartuchos/`: no se hicieron porque tocan la configuración de Netlify.


## Pendientes v15 (13-dic-2026)

- Sección «En Monterrey» del inicio: salió del menú, pero la sección sigue; falta que Diego diga si también se quita.
- Página de Notion «Guía de estilo y reglas — Sitio web BlankSquid»: actualizar que ya se usa «carrito».

## Pendientes v14 (13-dic-2026)

- Camillas y estaciones: Notion marca las 2 camillas como «Sale»; siguen en el sitio hasta que Diego decida si la sección se queda.
- Fotos por variante para las demás categorías (como Tintas): falta quién las consiga.
- Las fotos de los 28 productos que salieron siguen en img/productos/ y en data/fotos_fuentes.json; se pueden borrar después.
