#!/usr/bin/env python3
"""Rastreador local: parte de la portada y revisa que cada enlace y recurso interno
(href y src) responda 200. Uso:
  python3 -m http.server 8767 &      # en la carpeta del sitio
  python3 scripts/revisar_enlaces.py http://127.0.0.1:8767/
Solo hace GET a la URL que le pases; no sale a internet (ignora http/https externos)."""
import sys
import urllib.error
import urllib.request
from html.parser import HTMLParser
from urllib.parse import urljoin, urlparse, urldefrag

base = (sys.argv[1] if len(sys.argv) > 1 else "http://127.0.0.1:8767/").rstrip("/") + "/"
host = urlparse(base).netloc


class P(HTMLParser):
    def __init__(self):
        super().__init__()
        self.refs = []

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        for k in ("href", "src"):
            if a.get(k):
                self.refs.append(a[k])


def get(url):
    try:
        with urllib.request.urlopen(url, timeout=15) as r:
            return r.status, r.headers.get("Content-Type", ""), r.read()
    except urllib.error.HTTPError as ex:
        return ex.code, "", b""
    except Exception as ex:  # noqa: BLE001
        return 0, str(ex), b""


vistos, cola, malos, paginas = set(), [base], [], 0
while cola:
    url = cola.pop()
    url, _ = urldefrag(url)
    if url in vistos:
        continue
    vistos.add(url)
    st, ct, cuerpo = get(url)
    if st != 200:
        malos.append((st, url))
        continue
    if "text/html" in ct:
        paginas += 1
        p = P()
        p.feed(cuerpo.decode("utf-8", "replace"))
        for ref in p.refs:
            if ref.startswith(("mailto:", "tel:", "data:", "#")):
                continue
            destino = urljoin(url, ref)
            if urlparse(destino).netloc != host:
                continue
            cola.append(destino)
print(f"Páginas HTML revisadas: {paginas}; URLs internas revisadas: {len(vistos)}; con error: {len(malos)}")
for st, u in malos[:20]:
    print(f"  {st} {u}")
sys.exit(1 if malos else 0)
