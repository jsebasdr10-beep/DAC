"""Prueba local de la política de seguridad (CSP) de vercel.json, sin tocar producción.
Uso: python3 tools/probar_csp.py   (requiere Playwright y Google Chrome)
1) Carga index.html y guia.html con las cabeceras reales y cuenta violaciones y errores.
2) Inyecta un script y una imagen ajenos y comprueba que el navegador los bloquea."""
import json
from playwright.sync_api import sync_playwright
H = {h['key']: h['value'] for h in json.load(open('vercel.json'))['headers'][0]['headers']}
def servir(html_extra=''):
    def h(route, req):
        if not req.url.startswith('https://sitio.test/'): return route.abort()
        path = req.url.split('https://sitio.test/')[1].split('?')[0] or 'index.html'
        try: body = open(path, 'rb').read()
        except FileNotFoundError: return route.fulfill(status=404, body='')
        if path.endswith('.html') and html_extra: body = body.decode().replace('</body>', html_extra + '</body>').encode()
        route.fulfill(status=200, body=body, headers={**H, 'Content-Type': 'text/html; charset=utf-8' if path.endswith('.html') else 'application/octet-stream'})
    return h
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome')
    for pag in ['index.html', 'guia.html']:
        for w in (390, 1440):
            pg = b.new_page(viewport={'width': w, 'height': 900}); v = []; e = []
            pg.on('console', lambda m: v.append(m.text) if 'Content Security Policy' in m.text else None)
            pg.on('pageerror', lambda x: e.append(str(x)))
            pg.route('**/*', servir()); pg.goto('https://sitio.test/' + pag); pg.wait_for_timeout(1000); pg.mouse.wheel(0, 3000); pg.wait_for_timeout(500)
            print(f'{pag} {w}px: violaciones CSP={len(v)} errores JS={len(e)}')
    pg = b.new_page(); v = []
    pg.on('console', lambda m: v.append(m.text) if 'Content Security Policy' in m.text else None)
    pg.route('**/*', servir('<script>window.__x=1</script><img src="https://atacante.example/x.png">'))
    pg.goto('https://sitio.test/'); pg.wait_for_timeout(800)
    print('script ajeno ejecutado:', pg.evaluate('window.__x === 1'), '| bloqueos:', len(v))
    b.close()
