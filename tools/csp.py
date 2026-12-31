"""Genera vercel.json con las cabeceras de seguridad del sitio.

La política de contenido (CSP) solo permite los scripts que están dentro de las páginas,
identificados por su huella SHA-256. Si cambia cualquier script (por ejemplo al reconstruir
index.html o guia.html), hay que volver a ejecutar este archivo:

    python3 tools/construir_pagina.py tools/plantilla/cut-short-ebc5b7e.html
    python3 tools/construir_guia.py
    python3 tools/csp.py

Sin este paso, el navegador bloquearía los scripts nuevos y las animaciones dejarían de funcionar.
"""
import base64
import hashlib
import json
import re
import sys

PAGINAS = ['index.html', 'guia.html']
huellas = []
for p in PAGINAS:
    html = open(p, encoding='utf-8').read()
    if re.search(r'\son[a-z]+\s*=\s*"', html):
        sys.exit(f'{p}: tiene manejadores de eventos en línea (onclick=...), que la CSP bloquearía.')
    for m in re.finditer(r'<script(?![^>]*\bsrc=)[^>]*>(.*?)</script>', html, re.S):
        h = "'sha256-" + base64.b64encode(hashlib.sha256(m.group(1).encode('utf-8')).digest()).decode() + "'"
        if h not in huellas:
            huellas.append(h)

csp = '; '.join([
    "default-src 'self'",
    "script-src 'self' " + ' '.join(huellas),
    "style-src 'self' 'unsafe-inline'",
    "img-src 'self' data: https://images.unsplash.com https://upload.wikimedia.org",
    "font-src 'self' https://fonts.gstatic.com",
    "connect-src 'self'",
    "frame-src 'none'",
    "frame-ancestors 'none'",
    "base-uri 'self'",
    "form-action 'self'",
    "object-src 'none'",
    "upgrade-insecure-requests",
])

config = {
    "cleanUrls": False,
    "headers": [
        {
            "source": "/(.*)",
            "headers": [
                {"key": "Content-Security-Policy", "value": csp},
                {"key": "Strict-Transport-Security", "value": "max-age=63072000; includeSubDomains; preload"},
                {"key": "X-Content-Type-Options", "value": "nosniff"},
                {"key": "X-Frame-Options", "value": "DENY"},
                {"key": "Referrer-Policy", "value": "strict-origin-when-cross-origin"},
                {"key": "Permissions-Policy", "value": "camera=(), microphone=(), geolocation=(), payment=(), usb=()"},
                {"key": "Cross-Origin-Opener-Policy", "value": "same-origin"},
            ],
        },
        {
            "source": "/assets/(.*)",
            "headers": [{"key": "Cache-Control", "value": "public, max-age=86400, stale-while-revalidate=604800"}],
        },
    ],
}
open('vercel.json', 'w', encoding='utf-8').write(json.dumps(config, ensure_ascii=False, indent=2) + '\n')
print(f'vercel.json escrito: {len(huellas)} scripts autorizados por huella')
