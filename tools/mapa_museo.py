"""Mapa esquemático del New York Hall of Science en una ventana emergente (dialog).

Redibujado a partir de los planos de "NYSCI Special Events" (pp. 16-18), simplificado y con los
colores de la marca. Se usa en index.html (sección Preguntas) y en guia.html (Cómo llegar).
"""

ROJO = '#BA1721'
ROJO_SUAVE = '#F6D9DB'
NEGRO = '#020202'
GRIS = '#E4DFDF'
GRIS_MEDIO = '#CBC4C4'
TINTA = '#5E5656'


def _t(x, y, texto, clase='mp-l', extra=''):
    return f'<text x="{x}" y="{y}" class="{clase}" {extra}>{texto}</text>'


def _hex(cx, cy, r):
    import math
    pts = []
    for i in range(6):
        a = math.radians(60 * i)
        pts.append(f'{cx + r * math.cos(a):.0f},{cy + r * math.sin(a):.0f}')
    return ' '.join(pts)


NORTE = (f'<g class="mp-norte" transform="translate(850 50)"><circle r="20" fill="none" stroke="{NEGRO}" stroke-width="1.5"/>'
         f'<path d="M0 -14 L6 6 L0 2 L-6 6 Z" fill="{NEGRO}" transform="rotate(-40)"/>'
         f'<text y="40" class="mp-s" text-anchor="middle">Norte</text></g>')

CALLE = f'''
<svg viewBox="0 0 900 600" role="img" aria-labelledby="mp-t-calle">
  <title id="mp-t-calle">Nivel de calle: ala norte, atrio, pabellón central, galería Volk, rotonda, tienda y café</title>
  <polygon points="{_hex(690, 250, 230)}" fill="{GRIS}" opacity=".55"/>
  <ellipse cx="290" cy="95" rx="95" ry="68" fill="{GRIS}"/>
  <rect x="40" y="200" width="330" height="66" rx="6" fill="#fff" stroke="{NEGRO}" stroke-width="2"/>
  {_t(205, 240, 'Ala norte inferior', 'mp-l', 'text-anchor="middle"')}
  <rect x="370" y="200" width="110" height="66" fill="#fff" stroke="{NEGRO}" stroke-width="2"/>
  {_t(425, 240, 'Atrio', 'mp-l', 'text-anchor="middle"')}
  <polygon points="{_hex(700, 240, 175)}" fill="{ROJO_SUAVE}" stroke="{ROJO}" stroke-width="2.5"/>
  <polygon points="{_hex(700, 240, 100)}" fill="{ROJO}"/>
  {_t(700, 236, 'Pabellón', 'mp-l mp-l--claro', 'text-anchor="middle"')}
  {_t(700, 258, 'central', 'mp-l mp-l--claro', 'text-anchor="middle"')}
  <polygon points="410,266 450,266 520,452 480,462" fill="#fff" stroke="{NEGRO}" stroke-width="2"/>
  {_t(468, 360, 'Galería Volk', 'mp-s', 'text-anchor="middle" transform="rotate(69 468 360)"')}
  <circle cx="480" cy="510" r="62" fill="#fff" stroke="{NEGRO}" stroke-width="2"/>
  {_t(480, 515, 'Rotonda', 'mp-l', 'text-anchor="middle"')}
  <polygon points="545,480 605,470 615,560 555,570" fill="#fff" stroke="{NEGRO}" stroke-width="2"/>
  {_t(580, 524, 'Tienda', 'mp-s', 'text-anchor="middle"')}
  <ellipse cx="715" cy="505" rx="92" ry="58" fill="#fff" stroke="{NEGRO}" stroke-width="2"/>
  {_t(715, 510, 'Café', 'mp-l', 'text-anchor="middle"')}
  {NORTE}
</svg>'''

SUPERIOR = f'''
<svg viewBox="0 0 900 600" role="img" aria-labelledby="mp-t-sup">
  <title id="mp-t-sup">Nivel superior: galería Viscusi, Great Hall, Stellarium, rotonda superior y teatro</title>
  <polygon points="{_hex(700, 240, 175)}" fill="none" stroke="{GRIS_MEDIO}" stroke-width="1.5" stroke-dasharray="6 6"/>
  <rect x="40" y="200" width="440" height="66" rx="6" fill="#fff" stroke="{NEGRO}" stroke-width="2"/>
  {_t(70, 240, 'Galería Dubin', 'mp-s')}
  <ellipse cx="300" cy="105" rx="98" ry="78" fill="{GRIS_MEDIO}" stroke="{NEGRO}" stroke-width="2"/>
  {_t(300, 110, 'Galería Viscusi', 'mp-l', 'text-anchor="middle"')}
  <path d="M600 170 C 620 120, 680 140, 700 160 C 730 120, 800 130, 805 180 C 860 190, 860 260, 820 270
           C 830 320, 760 330, 730 300 C 700 340, 630 330, 625 290 C 580 280, 575 210, 600 170 Z"
        fill="{ROJO}" />
  {_t(715, 240, 'Great Hall', 'mp-l mp-l--claro', 'text-anchor="middle"')}
  <polygon points="480,266 520,266 575,452 535,462" fill="#fff" stroke="{NEGRO}" stroke-width="2"/>
  {_t(528, 365, 'Galería Lecroy', 'mp-s', 'text-anchor="middle" transform="rotate(73 528 365)"')}
  <circle cx="640" cy="390" r="46" fill="#fff" stroke="{NEGRO}" stroke-width="2"/>
  {_t(640, 395, 'Stellarium', 'mp-s', 'text-anchor="middle"')}
  <circle cx="530" cy="520" r="62" fill="#fff" stroke="{NEGRO}" stroke-width="2"/>
  <circle cx="530" cy="520" r="30" fill="{GRIS_MEDIO}"/>
  {_t(530, 600, 'Rotonda superior', 'mp-s', 'text-anchor="middle" dy="-4"')}
  <ellipse cx="715" cy="515" rx="100" ry="62" fill="{NEGRO}"/>
  {_t(715, 520, 'Teatro', 'mp-l mp-l--claro', 'text-anchor="middle"')}
  {NORTE}
</svg>'''

INFERIOR = f'''
<svg viewBox="0 0 900 600" role="img" aria-labelledby="mp-t-inf">
  <title id="mp-t-inf">Nivel inferior: pabellón central con área de demostraciones y dos salas de reuniones</title>
  <polygon points="{_hex(450, 320, 270)}" fill="{GRIS}" opacity=".6"/>
  <rect x="425" y="20" width="60" height="90" fill="#fff" stroke="{NEGRO}" stroke-width="2"/>
  {_t(455, 70, 'Salida', 'mp-s', 'text-anchor="middle"')}
  <polygon points="330,140 560,120 650,230 640,420 470,470 300,440 280,250" fill="{ROJO_SUAVE}" stroke="{ROJO}" stroke-width="2.5"/>
  <circle cx="460" cy="300" r="22" fill="{ROJO}"/>
  {_t(460, 350, 'Pabellón central', 'mp-l', 'text-anchor="middle"')}
  {_t(330, 220, 'Área demo', 'mp-s')}
  <polygon points="600,330 660,300 690,320 650,470 590,460" fill="{NEGRO}"/>
  {_t(640, 395, 'Sala', 'mp-l mp-l--claro', 'text-anchor="middle"')}
  <polygon points="380,450 500,445 505,505 375,510" fill="{NEGRO}"/>
  {_t(440, 483, 'Sala', 'mp-l mp-l--claro', 'text-anchor="middle"')}
  {NORTE}
</svg>'''

EXTERIOR = f'''
<svg viewBox="0 0 900 600" role="img" aria-labelledby="mp-t-ext">
  <title id="mp-t-ext">Exteriores: Grand Central Parkway al norte, área de festival, estacionamiento, Rocket Park y terraza</title>
  <path d="M0 40 C 250 20, 600 10, 900 20" fill="none" stroke="{GRIS_MEDIO}" stroke-width="22" stroke-linecap="round"/>
  {_t(330, 30, 'Grand Central Parkway', 'mp-s', 'transform="rotate(-2 330 30)"')}
  <path d="M250 110 C 300 70, 820 60, 860 80 L 860 230 L 330 250 C 250 240, 220 160, 250 110 Z" fill="{GRIS}"/>
  {_t(560, 170, 'Área de festival', 'mp-l', 'text-anchor="middle"')}
  <circle cx="330" cy="280" r="30" fill="none" stroke="{GRIS_MEDIO}" stroke-width="10"/>
  <circle cx="830" cy="280" r="30" fill="none" stroke="{GRIS_MEDIO}" stroke-width="10"/>
  <rect x="30" y="250" width="200" height="320" rx="10" fill="#fff" stroke="{NEGRO}" stroke-width="2"/>
  <g stroke="{GRIS_MEDIO}" stroke-width="2">
    {''.join(f'<line x1="{x}" y1="{y}" x2="{x + 40}" y2="{y}"/>' for x in (50, 115, 175) for y in range(275, 555, 22))}
  </g>
  <rect x="60" y="395" width="140" height="44" rx="6" fill="{NEGRO}"/>
  {_t(130, 422, 'Estacionamiento', 'mp-s mp-l--claro', 'text-anchor="middle"')}
  <ellipse cx="450" cy="420" rx="120" ry="70" fill="{GRIS_MEDIO}"/>
  {_t(430, 425, 'Rocket Park', 'mp-l', 'text-anchor="middle"')}
  <rect x="440" y="320" width="170" height="40" fill="#fff" stroke="{NEGRO}" stroke-width="2" transform="rotate(-8 525 340)"/>
  <circle cx="530" cy="300" r="34" fill="#fff" stroke="{NEGRO}" stroke-width="2"/>
  <polygon points="{_hex(680, 380, 95)}" fill="{ROJO}"/>
  {_t(680, 385, 'Terraza', 'mp-l mp-l--claro', 'text-anchor="middle"')}
  <circle cx="600" cy="490" r="42" fill="#fff" stroke="{NEGRO}" stroke-width="2"/>
  {_t(525, 345, 'Museo', 'mp-s', 'text-anchor="middle" transform="rotate(-8 525 345)"')}
  {NORTE.replace('translate(850 50)', 'translate(850 500)')}
</svg>'''

NIVELES = [
    ('calle', 'Nivel de calle', CALLE,
     [(ROJO, 'Pabellón central'), (NEGRO, 'Ala norte, atrio, rotonda y café')]),
    ('superior', 'Nivel superior', SUPERIOR,
     [(ROJO, 'Great Hall'), (NEGRO, 'Teatro'), (GRIS_MEDIO, 'Galería Viscusi')]),
    ('inferior', 'Nivel inferior', INFERIOR,
     [(ROJO, 'Pabellón central'), (NEGRO, 'Salas de reuniones')]),
    ('exterior', 'Exteriores', EXTERIOR,
     [(ROJO, 'Terraza'), (GRIS_MEDIO, 'Rocket Park'), (NEGRO, 'Estacionamiento')]),
]


def _panel(i, clave, nombre, svg, leyenda):
    items = ''.join(f'<li><span style="background:{c}"></span>{t}</li>' for c, t in leyenda)
    return (f'<div class="mp__panel" id="mp-p-{clave}" role="tabpanel" aria-labelledby="mp-tab-{clave}"{"" if i == 0 else " hidden"}>'
            f'<div class="mp__plano">{svg}</div><ul class="mp__leyenda m-text-3">{items}</ul></div>')


BOTON = ('<button type="button" class="mp-abrir" data-abrir-mapa>'
         '<svg viewBox="0 0 24 24" width="18" height="18" aria-hidden="true"><path d="M9 4 3 6v14l6-2 6 2 6-2V4l-6 2-6-2Zm0 0v14m6-12v14" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round"/></svg>'
         '<span>Ver el mapa del museo</span></button>')

HTML = ('<dialog id="mapa-museo" class="mp" aria-labelledby="mp-titulo">'
        '<div class="mp__caja">'
        '<header class="mp__cabeza"><div><p class="mp__kicker m-text-3">New York Hall of Science</p>'
        '<h2 id="mp-titulo" class="mp__titulo">Mapa del museo</h2></div>'
        '<button type="button" class="mp__cerrar" data-cerrar-mapa aria-label="Cerrar el mapa">×</button></header>'
        '<div class="mp__tabs" role="tablist" aria-label="Niveles del museo">'
        + ''.join(f'<button type="button" role="tab" id="mp-tab-{k}" aria-controls="mp-p-{k}" aria-selected="{"true" if i == 0 else "false"}"'
                  f'{"" if i == 0 else " tabindex=\"-1\""}>{n}</button>' for i, (k, n, _, _) in enumerate(NIVELES))
        + '</div>'
        + ''.join(_panel(i, *nv) for i, nv in enumerate(NIVELES))
        + '<p class="mp__nota m-text">Plano de referencia, simplificado a partir de los planos del museo. El día del evento, la señalización te indica las salas que usamos.</p>'
        '</div></dialog>')

CSS = f'''
<style>
.mp-abrir {{ display: inline-flex; align-items: center; gap: 10px; padding: 14px 24px; border-radius: 999px; border: 0; cursor: pointer;
  background: {NEGRO}; color: #fff; font-family: var(--font-3); font-size: 13px; letter-spacing: .06em; text-transform: uppercase; }}
.mp-abrir:hover {{ background: {ROJO}; }}
.mp-abrir:focus-visible {{ outline: 3px solid {ROJO}; outline-offset: 3px; }}
.mp {{ padding: 0; border: 0; border-radius: 18px; width: min(980px, calc(100vw - 24px)); max-height: calc(100dvh - 24px); background: #fff; color: {NEGRO}; overflow: auto; }}
.mp::backdrop {{ background: rgba(2,2,2,.72); }}
.mp[open] {{ animation: mp-in .25s ease-out; }}
@keyframes mp-in {{ from {{ opacity: 0; transform: translateY(12px); }} }}
@media (prefers-reduced-motion: reduce) {{ .mp[open] {{ animation: none; }} }}
.mp__caja {{ padding: clamp(18px, 3vw, 32px); display: grid; gap: 16px; }}
.mp__cabeza {{ display: flex; justify-content: space-between; align-items: start; gap: 16px; }}
.mp__kicker {{ color: {ROJO}; margin: 0 0 6px; }}
.mp__titulo {{ margin: 0; font-family: var(--font-1); font-weight: 600; letter-spacing: -0.04em; line-height: 1; font-size: clamp(32px, 5vw, 56px); }}
.mp__cerrar {{ flex: none; width: 44px; height: 44px; border-radius: 50%; border: 1px solid {GRIS}; background: #fff; font-size: 26px; line-height: 1; cursor: pointer; color: {NEGRO}; }}
.mp__cerrar:hover {{ border-color: {NEGRO}; }}
.mp__tabs {{ display: flex; gap: 6px; flex-wrap: wrap; }}
.mp__tabs button {{ padding: 9px 14px; border-radius: 999px; border: 1px solid {GRIS}; background: #fff; color: {NEGRO}; cursor: pointer;
  font-family: var(--font-3); font-size: 12.5px; letter-spacing: .05em; text-transform: uppercase; }}
.mp__tabs button[aria-selected="true"] {{ background: {ROJO}; border-color: {ROJO}; color: #fff; }}
.mp__tabs button:focus-visible {{ outline: 2px solid {NEGRO}; outline-offset: 2px; }}
.mp__plano {{ background: #F3F1F1; border-radius: 12px; padding: clamp(8px, 2vw, 18px); }}
.mp__plano svg {{ display: block; width: 100%; height: auto; }}
.mp-l {{ font: 600 17px var(--font-1), Arial, sans-serif; fill: {NEGRO}; letter-spacing: -0.01em; }}
.mp-s {{ font: 500 13px var(--font-1), Arial, sans-serif; fill: {TINTA}; }}
.mp-l--claro {{ fill: #fff; }}
.mp__leyenda {{ list-style: none; margin: 12px 0 0; padding: 0; display: flex; flex-wrap: wrap; gap: 8px 18px; color: {TINTA}; }}
.mp__leyenda li {{ display: inline-flex; align-items: center; gap: 8px; }}
.mp__leyenda span {{ width: 12px; height: 12px; border-radius: 3px; display: inline-block; }}
.mp__nota {{ margin: 0; color: {TINTA}; font-size: 14px; }}
@media (max-width: 560px) {{ .mp-l {{ font-size: 28px; }} .mp-s {{ font-size: 19px; }} .mp__plano {{ padding: 4px; }} .mp__caja {{ padding: 18px 14px; }} }}
</style>
'''

JS = '''
<script>
(() => {
  const dlg = document.getElementById('mapa-museo');
  if (!dlg || typeof dlg.showModal !== 'function') return;
  document.querySelectorAll('[data-abrir-mapa]').forEach(b => b.addEventListener('click', () => dlg.showModal()));
  dlg.querySelector('[data-cerrar-mapa]').addEventListener('click', () => dlg.close());
  dlg.addEventListener('click', e => { if (e.target === dlg) dlg.close(); });
  const tabs = [...dlg.querySelectorAll('[role="tab"]')];
  const elegir = t => {
    tabs.forEach(x => { const on = x === t; x.setAttribute('aria-selected', on); x.tabIndex = on ? 0 : -1;
      document.getElementById(x.getAttribute('aria-controls')).hidden = !on; });
    t.focus();
  };
  tabs.forEach((t, i) => {
    t.addEventListener('click', () => elegir(t));
    t.addEventListener('keydown', e => {
      if (e.key === 'ArrowRight') elegir(tabs[(i + 1) % tabs.length]);
      if (e.key === 'ArrowLeft') elegir(tabs[(i - 1 + tabs.length) % tabs.length]);
    });
  });
})();
</script>
'''
