# AGENTS.md · BlankSquid

Lee primero **`GUIA_ESTILO.md`**: ahí están la paleta, tipografía, componentes, imágenes, reglas de contenido y flujo completos.

Reglas de oro:
- Reusa las clases y variables CSS existentes. Nada de fuentes, colores, frameworks, build ni CDN externos.
- Sin analítica, píxeles, cookies ni scripts de terceros.
- Mobile first; prueba a 390 px y 1440 px.
- No edites a mano el HTML generado (bloque del catálogo en `index.html`, `categoria/`, `producto/`): edita `data/catalogo.json` o `scripts/generar_catalogo.py` y regenera.
- Corre `python3 scripts/generar_catalogo.py --check` antes de proponer un cambio; debe dar «OK».
- Precios: el sitio puede llevar precios (aprobado por Diego el 12-dic-2026), pero solo los que Diego dé o apruebe; nunca inventes ni estimes precios. Sin SKU, «Comprar ahora», pagos en línea ni checkout (los pagos en línea siguen sin aprobar). Desde el 13-dic-2026 (pedido de Diego) sí hay **lista de cotización** (`js/cotizacion.js`): junta varios productos y los manda en un solo DM de Instagram. Desde el 13-dic-2026 (Diego) en el sitio se llama «carrito»: botón «Agregar al carrito» e ícono de Blank en un carrito en el menú (`img/iconos/carrito-blank.webp`, dibujo de Diego). Sigue sin ser tienda: no lleva precios ni pagos y vive solo en el navegador (localStorage). Sin afirmaciones de salud ni datos inventados.
- Colores: morado #8B3DFF y amarillo #FFD400 aprobados por Diego (12-dic-2026); el lila #B07CFF sigue pendiente de confirmar. No cambies los colores.
- Nunca publiques ni toques Netlify (`netlify deploy`, `scripts/preview.sh`, `netlify.toml`). Eso requiere el OK de Diego.
- No abras archivos de credenciales.
