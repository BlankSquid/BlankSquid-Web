# AGENTS.md · BlankSquid

Lee primero **`GUIA_ESTILO.md`**: ahí están la paleta, tipografía, componentes, imágenes, reglas de contenido y flujo completos.

Reglas de oro:
- Reusa las clases y variables CSS existentes. Nada de fuentes, colores, frameworks, build ni CDN externos.
- Sin analítica, píxeles, cookies ni scripts de terceros.
- Mobile first; prueba a 390 px y 1440 px.
- No edites a mano el HTML generado (bloque del catálogo en `index.html`, `categoria/`, `producto/`): edita `data/catalogo.json` o `scripts/generar_catalogo.py` y regenera.
- Corre `python3 scripts/generar_catalogo.py --check` antes de proponer un cambio; debe dar «OK».
- Sin precios, SKU, carrito, «Comprar ahora», afirmaciones de salud ni datos inventados.
- Nunca publiques ni toques Netlify (`netlify deploy`, `scripts/preview.sh`, `netlify.toml`). Eso requiere el OK de Diego.
- No abras archivos de credenciales.
