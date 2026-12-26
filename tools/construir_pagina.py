"""Construye index.html de Despierta al Capital a partir de la plantilla Cut Short de 8B (licencia MIT).

Uso: python3 tools/construir_pagina.py RUTA/plantilla/index.html
Conserva el CSS, las animaciones y los scripts de la plantilla; reemplaza el contenido,
los colores de acento por los de la marca y las fotos por fotos de Nueva York en 4K.
"""
import re
import sys

PLANTILLA = sys.argv[1] if len(sys.argv) > 1 else 'plantilla.html'
s = open(PLANTILLA, encoding='utf-8').read()


def ny(photo_id, w=3840, h=None):
    """Foto de Nueva York desde Unsplash en 4K (3840 px de ancho, o 3840 px de alto si es vertical)."""
    size = f'&w={w}' + (f'&h={h}' if h else '')
    return f'https://images.unsplash.com/photo-{photo_id}?auto=format&fit=crop{size}&q=80'


# Solo fotos de día o de amanecer: el evento habla de despertar.
EMPIRE_SOL = '1786305898152-5f0b46a3d581'  # Empire State con luz dorada (Theresia Hent)
RAYO = '1480714378408-67cf0d13bc1b'        # rayo de sol entre los edificios (ben o'bro)
PASEO = '1643589077029-19657f3654bd'       # persona caminando junto al río en la mañana (Brian Link)
TORRES = '1610468821995-01ac3640a3a5'      # rascacielos con sol de mañana (Jason Pischke)
CALLE = '1440330033336-7dcff4630cef'       # calle de Manhattan de día con el Chrysler (Robert Bye)
AEREA = '1508700759590-0153aa32e79f'       # Manhattan desde arriba al amanecer (Johannes Hurtig)
AVENIDA = '1500916434205-0c77489c6cf7'     # avenida con árboles de día (Robert Bye)
PEATONES = '1570589512625-62f8d9a077a8'    # personas caminando de día (Francisco Delgado)
WTC = '1518235506717-e1ed3306a89b'         # skyline con luz dorada desde Hoboken (Mike Chavarri)
# Foto del museo: Ajay Suresh, CC BY 2.0, vía Wikimedia Commons (requiere dar crédito)
NYSCI_FOTO = 'https://upload.wikimedia.org/wikipedia/commons/thumb/d/d2/New_York_Hall_of_Science_%2848613180593%29.jpg/3840px-New_York_Hall_of_Science_%2848613180593%29.jpg'
TREN = '1761069234574-3b62f48b7192'        # estación elevada del tren en Queens (Bradley Andrews)
QUEENS = '1600402132684-0ada3eba296a'      # vista de la ciudad de día (James)
MIAMI = '1506966953602-c20cc11f75e3'       # Miami desde el aire, de día (Ryan Parker)
RD = '1615305211793-2b62059b8f27'          # calle peatonal de la Zona Colonial, Santo Domingo (Ruddy Corporan)

EMAIL = 'ndiaz@rehobott.com'
TEL = '+16314010564'
TEL_TXT = '(631) 401-0564'
PATROCINIO = 'https://dac-2-lilac.vercel.app/'
MAPA = 'https://www.google.com/maps/search/?api=1&query=New+York+Hall+of+Science+47-01+111th+St+Queens'


def mail(asunto):
    from urllib.parse import quote
    return f'mailto:{EMAIL}?subject={quote(asunto)}'


# ---------------------------------------------------------------- cabecera
cabecera_nueva = f'''<!doctype html>
<!--
  Despierta al Capital 2027 · Rehobot Strategy Corp. / Capital Path
  Diseño basado en la plantilla gratuita "Cut Short" de 8B: https://8b.com/templates/cut-short/
  Source: https://github.com/8bsite/film-festival-website-template
  MIT License (code) https://8b.com/ · Photos: Unsplash License, see CREDITS.md · Fonts: Google Fonts (OFL)
  One HTML file, no build step. Scroll motion: CSS scroll-driven animations and an inline script, no libraries.
-->
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Despierta al Capital 2027: 6 y 7 de marzo en Queens, Nueva York</title>
<meta name="description" content="Dos días en Nueva York para entender tu crédito, ordenar tu negocio y salir con un plan para llegar al capital. Sábado 6 y domingo 7 de marzo de 2027, New York Hall of Science, Queens.">
<meta name="generator" content="8B Templates">
<meta property="og:type" content="website">
<meta property="og:title" content="Despierta al Capital 2027">
<meta property="og:description" content="Dos días en Nueva York para pasar del crédito al capital. 6 y 7 de marzo de 2027, Queens, NY.">
<meta property="og:image" content="{ny(EMPIRE_SOL, 1200, 630)}">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#ffffff">
<link rel="icon" href="data:image/svg+xml,%3Csvg%20xmlns%3D'http%3A%2F%2Fwww.w3.org%2F2000%2Fsvg'%20viewBox%3D'0%200%2064%2064'%3E%3Crect%20width%3D'64'%20height%3D'64'%20rx%3D'14'%20fill%3D'%23000000'%2F%3E%3Ctext%20x%3D'32'%20y%3D'45'%20font-family%3D'Arial%2CHelvetica%2Csans-serif'%20font-size%3D'38'%20font-weight%3D'700'%20text-anchor%3D'middle'%20fill%3D'%23BA1721'%3ED%3C%2Ftext%3E%3C%2Fsvg%3E">
<link rel="preconnect" href="https://images.unsplash.com">
'''
i_pre = s.find('<link rel="preconnect" href="https://fonts.gstatic.com"')
assert i_pre > 0
s = cabecera_nueva + s[i_pre:]

# Tema claro con los colores de la marca (Manual de Identidad Capital Path):
# base blanca, texto negro, rojo institucional #BA1721 como acento; el negro queda para toques.
TOKENS_VIEJOS = '''  --color-1: #000000;
  --color-2: #ffffff;
  --color-3: #0f0f0f;
  --color-4: #a8a8a8;
  --color-5: #4f4f4f;
  --color-6: #272727;
  --color-7: #ff5b1f;'''
TOKENS_NUEVOS = '''  --color-1: #ffffff;
  --color-2: #020202;
  --color-3: #f3f1f1;
  --color-4: #5e5656;
  --color-5: #cbc4c4;
  --color-6: #e4dfdf;
  --color-7: #BA1721;'''
assert TOKENS_VIEJOS in s, 'no se encontraron los colores de la plantilla'
s = s.replace(TOKENS_VIEJOS, TOKENS_NUEVOS)

AJUSTES_CSS = '''
.fq__mapa { margin: 18px 0 8px; }
.gb { padding-block: clamp(48px, 8vw, 110px); }
.gb__card { display: grid; gap: 14px; justify-items: start; padding: clamp(28px, 5vw, 64px); border-radius: var(--radius-1);
  background: linear-gradient(120deg, #940B15 0%, #BA1721 100%); color: #fff; text-decoration: none; }
.gb__kicker { opacity: .85; }
.gb__title { font-family: var(--font-1); font-weight: 600; letter-spacing: -0.045em; line-height: .95; font-size: clamp(44px, 9vw, 128px); }
.gb__text { max-width: 36em; }
.gb__btn { margin-top: 8px; display: inline-block; padding: 14px 26px; border-radius: 999px; background: #fff; color: #020202;
  font-family: var(--font-3); font-size: 13px; letter-spacing: .06em; text-transform: uppercase; transition: transform .2s; }
.gb__card:hover .gb__btn, .gb__card:focus-visible .gb__btn { transform: translateX(4px); }
.gb__card:focus-visible { outline: 3px solid #020202; outline-offset: 4px; }

/* ===== Despierta al Capital: ajustes sobre la plantilla ===== */
/* Zonas oscuras (toques de negro): mismas variables, en negro */
.op__second, .st__panel, .ps__ticket--negro, .ft {
  --color-1: #020202; --color-2: #ffffff; --color-3: #0f0d0d; --color-4: #bdb4b4; --color-5: #5a5050; --color-6: #2c2525;
  color: var(--color-2);
}
.st__panel { background: #020202; }
.ft { background: #020202; padding-top: var(--space-2); }
/* Toques de rojo de la marca */
.op__card { background: linear-gradient(120deg, #940B15 0%, #BA1721 100%); --color-4: #f6d4d6; }
.op__card .m-icon { background: #ffffff; color: #020202; }
.ct__panel { --color-2: #ffffff; --color-4: #f6d4d6; --color-6: rgba(255,255,255,.28); --color-1: #940B15; background: linear-gradient(120deg, #940B15 0%, #BA1721 100%); color: #ffffff; }
.ct__panel .m-link { color: #ffffff; }
/* La foto se ve a través de "Capital" sobre fondo claro */
.op-window__word { mix-blend-mode: lighten; }
.op__title { color: #020202; }
.m-btn:hover .m-btn__label { color: #ffffff; transition: color .3s; }
.nav__logo img { display: block; height: 30px; width: auto; }
.jr__grid--5 { grid-template-columns: repeat(5, 1fr); gap: 24px 16px; }
@media (max-width: 1100px) { .jr__grid--5 { grid-template-columns: repeat(3, 1fr); } }
@media (max-width: 760px) { .jr__grid--5 { grid-template-columns: 1fr 1fr; } .jr__grid--5 > .jr__card:first-child { grid-column: 1 / -1; } }
.jr__photo--lugar { position: relative; }
.jr__lugar { white-space: nowrap; position: absolute; left: 10px; bottom: 10px; padding: 6px 10px; border-radius: 999px; background: #ffffff; color: #020202; line-height: 1; }
.jr__photo--sorpresa { position: relative; }
.jr__photo--sorpresa::after { content: "?"; position: absolute; inset: 0; display: grid; place-items: center; font-family: var(--font-1); font-weight: 600; font-size: clamp(90px, 12vw, 180px); color: #ffffff; letter-spacing: -0.05em; text-shadow: 0 6px 40px rgba(0,0,0,.55); pointer-events: none; }
.jr__photo--sorpresa img { filter: brightness(.55) saturate(.8); }
.vn__map { display: inline-block; margin-top: 10px; }
.ft__aviso { max-width: 78ch; margin: 0 0 18px; color: var(--color-4); font-size: 13px; line-height: 1.5; text-transform: none; letter-spacing: 0; font-family: var(--font-2); }
.ps__price span { white-space: nowrap; }
.ps__antes { margin: 0 0 -6px; color: var(--color-4); }
.ps__eb { margin: 0; display: inline-block; justify-self: start; align-self: start; padding: 6px 12px; border-radius: 999px; background: #BA1721; color: #fff; white-space: nowrap; }
[data-eb][hidden], [data-reg][hidden] { display: none !important; }
.ps__antes s { font-size: 1.35em; text-decoration-color: #BA1721; text-decoration-thickness: 2px; margin-left: 4px; }
.ps__ticket--negro .ps__antes { color: #bdb4b4; }
/* Celular: El lugar en columna (sin deslizamiento lateral), para que cada foto se vea completa */
@media (max-width: 760px) {
  [data-8b-live] #venues .vn__stage { position: static; min-height: 0; padding-block: 0; }
  [data-8b-live] #venues .vn-stage-room > .vn-stage-room-space { height: 0; }
  [data-8b-live] #venues .vn__track { display: grid; grid-template-columns: 1fr; gap: 32px; width: auto; animation: none; transform: none; }
  [data-8b-live] #venues .vn__panel { width: auto; }
  [data-8b-live] #venues .vn__track > .vn__panel > .vn__photo > img { animation: none; transform: none; scale: 1; }
  #venues .vn__photo img { transform: none; }
}
'''
i_style_end = s.find('</style>')
s = s[:i_style_end] + AJUSTES_CSS + s[i_style_end:]

# ---------------------------------------------------------------- cuerpo
SVG_FLECHA = re.search(r'<p class="op__where m-text-3"><span>Glasgow</span>(<svg.*?</svg>)', s, re.S).group(1)
SVG_ICONO = re.search(r'<a class="m-icon" href="#submit" aria-label="How to submit a film">(<svg.*?</svg>)</a>', s, re.S).group(1)

import mapa_museo as _mm
mapa_museo_boton = _mm.BOTON
cuerpo = f'''<body>
<!-- navigation: fixed top bar: wordmark, five section links, Get a pass button; hides on scroll down; full-screen phone menu -->
<header id="site-nav" class="nav" data-8b-section="navigation">
  <a class="nav__logo" href="#opening" aria-label="Despierta al Capital, inicio"><img src="assets/web/logo-dac-claro.png" alt="Despierta al Capital" width="856" height="330"></a>
  <nav aria-label="Principal">
    <ul class="nav__list" id="nav-list">
      <li class="nav__item"><a class="m-link m-text-3" href="#manifesto">El porqué</a></li>
      <li class="nav__item"><a class="m-link m-text-3" href="#selection">Los dos días</a></li>
      <li class="nav__item"><a class="m-link m-text-3" href="#jury">Speakers</a></li>
      <li class="nav__item"><a class="m-link m-text-3" href="#venues">El lugar</a></li>
      <li class="nav__item"><a class="m-link m-text-3" href="#faq">Preguntas</a></li>
      <li class="nav__item"><a class="m-link m-text-3" href="guia.html">Guía del evento</a></li>
    </ul>
  </nav>
  <a class="m-btn nav__cta" href="#passes"><span class="m-btn__label">Reservar entrada</span></a>
  <button class="m-btn-2 nav__menu" type="button" aria-expanded="false" aria-controls="nav-list"><span class="m-btn__label" data-open-label="Cerrar">Menú</span></button>
</header>
<main>
<!-- opening: two screens: the event name with a New York photo showing through the second word, an info row and a ticket button; then the photo full screen with a statement and a card (animation: scene:opening) -->
<section id="opening" class="op" data-8b-section="opening">
  <div class="op__stage">
    <div class="op__first">
      <h1 class="op__title m-text-7" style="--len:20"><span class="op-cut"><span class="op-cut__in">Despierta al</span></span> <span class="op-window"><span class="op-window__in"><img class="op-window__film" src="{ny(EMPIRE_SOL)}" alt="" width="3840" height="2560" fetchpriority="high"><span class="op-window__word">Capital</span></span></span></h1>
      <div class="op__info">
        <p class="op__where m-text-3"><span>Queens, NY</span>{SVG_FLECHA}<span>6–7 mar 2027</span></p>
        <ul class="op__strands m-text-3" aria-label="Temas">
          <li>Tu reporte de crédito</li>
          <li>Disputa guiada en vivo</li>
          <li>Prioridades de cuentas</li>
          <li>Crédito de negocio</li>
          <li>Relación con la banca</li>
          <li>Opciones de capital</li>
        </ul>
        <div class="op__intro">
          <p class="m-text-2">Dos días en Nueva York para entender dónde estás con tu crédito, ordenar tu negocio y salir con un plan para llegar al capital.</p>
          <p class="m-text">Tu crédito cuenta una historia. Ven a escribir el siguiente capítulo.</p>
          <div class="op__actions">
            <a class="m-btn" href="#passes"><span class="m-btn__label">Reservar mi entrada</span></a>
            <a class="m-link m-text-3" href="#selection">Ver los dos días</a>
          </div>
        </div>
      </div>
    </div>
  </div>
  <div class="op__second">
    <img class="op__film" src="{ny(EMPIRE_SOL)}" alt="El Empire State y Manhattan con la luz dorada de la mañana" width="3840" height="2560">
    <div class="op__second-inner">
      <p class="op__statement m-text-5">El capital es el destino. El crédito es parte del vehículo, y la estrategia define la ruta.</p>
      <aside class="op__card" aria-label="Entradas">
        <div class="op__card-title">
          <p class="m-text-3">[Preventa abierta]</p>
          <p class="m-text-6" data-eb>Early bird: General a $399 hasta el 5 de enero</p><p class="m-text-6" data-reg hidden>Entrada General a $599.99</p>
        </div>
        <a class="m-icon" href="#passes" aria-label="Ver las entradas">{SVG_ICONO}</a>
        <p class="m-text">Los dos días completos, workbook, modelos de cartas y un calendario de 30, 60 y 90 días.</p>
      </aside>
    </div>
  </div>
</section>

<!-- manifesto: a statement lit word by word, a portrait and two short paragraphs signed by Gabriel Solís Moya (animation: scene:manifesto) -->
<section id="manifesto" class="mf wrap" data-8b-section="manifesto">
  <div class="mf__grid">
    <p class="mf__note m-text-3">[Por qué hacemos este evento]</p>
    <p class="mf__statement m-text-5" data-8b-split="words">Casi todas las personas que se sientan frente a mí traen la misma pregunta: ¿por qué el banco me dice que no? Despierta al Capital nació para esa conversación.</p>
  </div>
  <div class="mf__aside">
    <figure class="mf__photo"><img src="assets/web/gabriel-retrato.jpg" alt="Gabriel Solís Moya sentado en una silla de madera, con suéter beige" width="640" height="800" loading="lazy"></figure>
    <div class="mf__copy">
      <p class="m-text">A veces es una cuenta en colección que nadie les explicó. A veces es un negocio que factura bien pero que, en papel, no existe. No es una conferencia donde te sientas a escuchar y te vas: son dos días con tu reporte en la mano, entendiendo qué dice de ti y qué puedes mover primero.</p>
      <p class="m-text mf__sign"><span class="m-text-6">Gabriel Solís Moya</span><span class="m-text-3">Fundador y CEO, Rehobot Strategy Corp.</span></p>
    </div>
    <div class="mf__copy">
      <p class="m-text">No te voy a prometer un número ni una aprobación. Te prometo claridad, y un plan que puedas seguir el lunes.</p>
      <a class="m-link m-text-3" href="#selection">Así son los dos días</a>
    </div>
  </div>
</section>

<!-- selection: the road through the two days, four stops with label, focus, description, date and a New York photo (animation: scene:selection) -->
<section id="selection" class="sel wrap" data-8b-section="selection">
  <div class="sel__head">
    <h2 class="sel__title m-text-4" style="--len:12" data-8b-motion="cut" data-8b-enter="90%">Los dos días</h2>
    <div class="sel__headnote">
      <p class="m-text-3">[Un solo camino]</p>
      <p class="m-text">Lo pensamos como una carretera. Entras con lo que tienes, y en cada tramo vas dejando algo atrás y sumando algo nuevo.</p>
    </div>
  </div>
  <ol class="sel__list" data-8b-items=":scope > .sel__row">
    <li class="sel__row">
      <div class="sel__meta">
        <div class="sel__meta-top"><h3 class="m-text-6">Antes de llegar</h3><p class="sel__runtime m-text-3">Preparación</p></div>
        <p class="sel__by m-text-3">Reporte de crédito a mano · PC o tablet</p>
        <p class="sel__logline m-text">Trae tu reporte de crédito a mano y un equipo electrónico, PC o tablet. Vamos a trabajar con tu situación real, no con ejemplos de libro.</p>
        <div class="sel__bar" aria-hidden="true"><span class="sel__fill"></span></div>
        <p class="sel__when m-text-3">[Antes del 6 de marzo]</p>
      </div>
      <figure class="sel__frame"><img src="{ny(PASEO)}" alt="Una persona camina por un paseo junto al río con Manhattan al fondo en la mañana" width="3840" height="2560" loading="lazy"></figure>
    </li>
    <li class="sel__row">
      <div class="sel__meta">
        <div class="sel__meta-top"><h3 class="m-text-6">Día 1: Despierta</h3><p class="sel__runtime m-text-3">Crédito personal</p></div>
        <p class="sel__by m-text-3">Lectura guiada · Disputa en vivo · Prioridades</p>
        <p class="sel__logline m-text">El primer día es para ver con claridad y actuar. Leemos el reporte juntos, cuenta por cuenta, y decidimos qué atender primero. Luego hacemos la disputa guiada en vivo con la estrategia que aplica Rehobot: identificamos la información inexacta, preparas una carta para cada buró (Equifax, Experian y TransUnion), revisamos qué consultas vale la pena disputar y sales con tus cartas listas para enviar por correo certificado, con el calendario de las siguientes rondas. También miramos tu estructura personal y la de tu negocio, porque una afecta a la otra más de lo que parece.</p>
        <div class="sel__bar" aria-hidden="true"><span class="sel__fill"></span></div>
        <p class="sel__when m-text-3">[Sábado 6 de marzo · New York Hall of Science]</p>
      </div>
      <figure class="sel__frame"><img src="{ny(RAYO)}" alt="Un rayo de sol entra entre los edificios de Manhattan al amanecer" width="3840" height="2560" loading="lazy"></figure>
    </li>
    <li class="sel__row">
      <div class="sel__meta">
        <div class="sel__meta-top"><h3 class="m-text-6">Día 2: Avanza</h3><p class="sel__runtime m-text-3">Crédito de negocio</p></div>
        <p class="sel__by m-text-3">Banca · Opciones de capital · Casos reales</p>
        <p class="sel__logline m-text">El segundo día pasa de entender a actuar. Hablamos del crédito de negocio, de cómo se organiza una empresa frente al banco, de las distintas formas de llegar al capital y de casos reales. Cerramos armando tu plan.</p>
        <div class="sel__bar" aria-hidden="true"><span class="sel__fill"></span></div>
        <p class="sel__when m-text-3">[Domingo 7 de marzo · New York Hall of Science]</p>
      </div>
      <figure class="sel__frame"><img src="{ny(TORRES)}" alt="Rascacielos de Manhattan iluminados por el sol de la mañana" width="3840" height="2560" loading="lazy"></figure>
    </li>
    <li class="sel__row">
      <div class="sel__meta">
        <div class="sel__meta-top"><h3 class="m-text-6">El lunes: empiezas</h3><p class="sel__runtime m-text-3">30 · 60 · 90 días</p></div>
        <p class="sel__by m-text-3">Con tu plan y con comunidad</p>
        <p class="sel__logline m-text">Sales con tu workbook, modelos de cartas, un calendario de 30, 60 y 90 días y una sesión grupal de seguimiento. Y con gente que sigue el camino contigo.</p>
        <div class="sel__bar" aria-hidden="true"><span class="sel__fill"></span></div>
        <p class="sel__when m-text-3">[Desde el lunes 8 de marzo]</p>
      </div>
      <figure class="sel__frame"><img src="{ny(CALLE)}" alt="Una calle de Manhattan de día, con el edificio Chrysler al fondo" width="3840" height="2560" loading="lazy"></figure>
    </li>
  </ol>
</section>

<!-- strands: a panel with eight topics as large names with their day in brackets (animation: scene:strands) -->
<section id="strands" class="st wrap" data-8b-section="strands">
  <div class="st__panel m-surface">
    <div class="st__head">
      <h2 class="st__title m-text-3">Temas</h2>
      <p class="st__lead m-text-2">Nueve conversaciones en dos días, todas con tu propia información sobre la mesa.</p>
      <p class="st__note m-text-3">[Lo que vamos a trabajar]</p>
    </div>
    <ul class="st__list" data-8b-items=":scope > .st__item" data-8b-fixed="9">
      <li class="st__item"><span class="st__cut"><span class="st__name">Lectura guiada del reporte</span></span><span class="st__days m-text-3">[Día 1]</span></li>
      <li class="st__item"><span class="st__cut"><span class="st__name">Disputa guiada en vivo</span></span><span class="st__days m-text-3">[Día 1]</span></li>
      <li class="st__item"><span class="st__cut"><span class="st__name">Prioridades de cuentas</span></span><span class="st__days m-text-3">[Día 1]</span></li>
      <li class="st__item"><span class="st__cut"><span class="st__name">Estructura personal</span></span><span class="st__days m-text-3">[Día 1]</span></li>
      <li class="st__item"><span class="st__cut"><span class="st__name">Conexiones con la industria</span></span><span class="st__days m-text-3">[Día 1]</span></li>
      <li class="st__item"><span class="st__cut"><span class="st__name">Crédito de negocio</span></span><span class="st__days m-text-3">[Día 2]</span></li>
      <li class="st__item"><span class="st__cut"><span class="st__name">Relación con la banca</span></span><span class="st__days m-text-3">[Día 2]</span></li>
      <li class="st__item"><span class="st__cut"><span class="st__name">Opciones de capital</span></span><span class="st__days m-text-3">[Día 2]</span></li>
      <li class="st__item"><span class="st__cut"><span class="st__name">Tu plan de acción</span></span><span class="st__days m-text-3">[Día 2]</span></li>
    </ul>
  </div>
</section>

<!-- premiere: the event as a pinned screen: a small pill of a New York photo widens to the full frame while the words Nueva and York travel to the edges, then the details (animation: scene:premiere) -->
<section id="premiere" class="pr" data-8b-section="premiere">
  <div class="pr__stage wrap">
    <div class="pr__screen">
      <h2 class="pr__title"><span class="pr__word pr__word--a">Nueva</span> <span class="pr__word pr__word--b">York</span></h2>
      <figure class="pr__frame"><img src="{ny(AEREA)}" alt="Manhattan visto desde arriba al amanecer" width="3840" height="2560" loading="lazy"></figure>
    </div>
    <div class="pr__info">
      <p class="pr__when m-text-3">[6 y 7 de marzo de 2027 · Queens, NY]</p>
      <div class="pr__film">
        <p class="m-text-6">Despierta al Capital 2027</p>
        <p class="m-text">Dos días en el New York Hall of Science, con tu reporte en la mano y con gente que ha estado del otro lado del escritorio del banco. Sales sabiendo qué hacer primero, qué después y cómo se ve un negocio que está listo para pedir capital.</p>
      </div>
      <a class="m-btn" href="#passes"><span class="m-btn__label">Reservar mi entrada</span></a>
    </div>
  </div>
</section>

<!-- jury: the speakers as portraits with name, role and a line each; portraits develop from negative to positive (animation: scene:jury) -->
<section id="jury" class="jr wrap" data-8b-section="jury">
  <div class="jr__head">
    <h2 class="jr__title m-text-4" style="--len:8" data-8b-motion="cut" data-8b-enter="90%">Speakers</h2>
    <p class="jr__lead m-text-2">Gente que ha estado del otro lado del escritorio del banco, y que habla claro. Llegan invitados desde Nueva York, Florida y República Dominicana, y uno más que se anuncia muy pronto.</p>
  </div>
  <ul class="jr__grid jr__grid--5" data-8b-items=":scope > .jr__card">
    <li class="jr__card">
      <figure class="jr__photo"><img src="assets/web/gabriel-speaker.jpg" alt="Gabriel Solís Moya de pie, con chaqueta oscura" width="640" height="800" loading="lazy"></figure>
      <p class="m-text-6">Gabriel Solís Moya</p>
      <p class="jr__role m-text-3">Fundador y CEO · Rehobot Strategy Corp.</p>
      <p class="jr__quote m-text">Administrador de empresas, especialista en sistemas de calidad y en crédito. Es la voz detrás de Capital Path.</p>
    </li>
    <li class="jr__card">
      <figure class="jr__photo jr__photo--lugar"><img src="{ny(CALLE, 2880, 3840)}" alt="Una calle de Manhattan de día" width="2880" height="3840" loading="lazy"><figcaption class="jr__lugar m-text-3">Nueva York</figcaption></figure>
      <p class="m-text-6">Invitado especial</p>
      <p class="jr__role m-text-3">Desde Nueva York</p>
      <p class="jr__quote m-text">Lo presentamos muy pronto en nuestras redes.</p>
    </li>
    <li class="jr__card">
      <figure class="jr__photo jr__photo--lugar"><img src="{ny(MIAMI, 2880, 3840)}" alt="Miami desde el aire, de día" width="2880" height="3840" loading="lazy"><figcaption class="jr__lugar m-text-3">Florida</figcaption></figure>
      <p class="m-text-6">Invitado especial</p>
      <p class="jr__role m-text-3">Desde Florida</p>
      <p class="jr__quote m-text">Lo presentamos muy pronto en nuestras redes.</p>
    </li>
    <li class="jr__card">
      <figure class="jr__photo jr__photo--lugar"><img src="{ny(RD, 2880, 3840)}" alt="Una calle peatonal de la Zona Colonial de Santo Domingo, de día" width="2880" height="3840" loading="lazy"><figcaption class="jr__lugar m-text-3">RD</figcaption></figure>
      <p class="m-text-6">Invitado especial</p>
      <p class="jr__role m-text-3">Desde República Dominicana</p>
      <p class="jr__quote m-text">Lo presentamos muy pronto en nuestras redes.</p>
    </li>
    <li class="jr__card">
      <figure class="jr__photo jr__photo--sorpresa"><img src="{ny(AVENIDA, 2880, 3840)}" alt="" width="2880" height="3840" loading="lazy"></figure>
      <p class="m-text-6">Invitado sorpresa</p>
      <p class="jr__role m-text-3">Se anuncia muy pronto</p>
      <p class="jr__quote m-text">Una pista: sabe mucho de crédito de negocio y de bancos.</p>
    </li>
  </ul>
</section>

<!-- submit: who it is for: statement, situations, a button, a photo and three numbered steps -->
<section id="submit" class="sb wrap" data-8b-section="submit">
  <div class="sb__grid">
    <div class="sb__lead">
      <h2 class="sb__title m-text-5" data-8b-motion="cut" data-8b-enter="90%">¿Revisaste tu score y no sabes qué hacer con ese número? Esto es para ti.</h2>
      <p class="m-text">No importa cómo esté tu crédito hoy. Una bancarrota, un foreclosure, préstamos estudiantiles atrasados, deudas médicas en colección o cuentas que ni siquiera son tuyas: todo eso tiene un orden para trabajarse. Y si tienes un negocio, o la idea de uno, aquí aprendes a que los bancos lo tomen en serio.</p>
      <a class="m-btn" href="#passes"><span class="m-btn__label">Reservar mi entrada</span></a>
    </div>
    <figure class="sb__photo" data-8b-motion="gate"><img src="{ny(WTC)}" alt="El skyline del Bajo Manhattan con la luz dorada de la mañana" width="3840" height="2560" loading="lazy"></figure>
  </div>
  <ol class="sb__steps" data-8b-items=":scope > .sb__step">
    <li class="sb__step ruled" data-8b-motion="rule" data-8b-enter="95%">
      <p class="sb__num m-text-3">Paso 1 · Hoy</p>
      <h3 class="m-text-6">Reserva tu entrada</h3>
      <p class="m-text">Elige General o VIP. La preventa tiene el mejor precio.</p>
    </li>
    <li class="sb__step ruled" data-8b-motion="rule" data-8b-enter="95%">
      <p class="sb__num m-text-3">Paso 2 · Antes del 6 de marzo</p>
      <h3 class="m-text-6">Prepara tu reporte</h3>
      <p class="m-text">Ten a mano tu reporte de crédito, trae tu PC o tablet y, si tienes negocio, la información básica de la empresa.</p>
    </li>
    <li class="sb__step ruled" data-8b-motion="rule" data-8b-enter="95%">
      <p class="sb__num m-text-3">Paso 3 · 6 y 7 de marzo</p>
      <h3 class="m-text-6">Despierta y avanza</h3>
      <p class="m-text">Dos días de trabajo real. Sales con tu plan, tu workbook y tu calendario de 30, 60 y 90 días.</p>
    </li>
  </ol>
</section>

<!-- venues: three panels about the place and how to get there; a pinned row that slides sideways (animation: scene:venues) -->
<section id="venues" class="vn" data-8b-section="venues">
  <div class="vn__stage">
    <div class="vn__head wrap">
      <h2 class="vn__title m-text-4" style="--len:8" data-8b-motion="cut" data-8b-enter="90%">El lugar</h2>
      <p class="vn__lead m-text-2">Dos días en Queens, en el New York Hall of Science, junto al Flushing Meadows Corona Park. ¿Vienes de lejos? <a class="m-link" href="guia.html">Mira la guía del evento</a>.</p>
    </div>
    <ul class="vn__track" data-8b-items=":scope > .vn__panel">
      <li class="vn__panel">
        <figure class="vn__photo"><img src="{NYSCI_FOTO}" alt="Fachada y entrada del New York Hall of Science en Queens, en un día soleado" width="3840" height="2880" loading="lazy"></figure>
        <div class="vn__text">
          <h3 class="m-text-6">New York Hall of Science</h3>
          <p class="m-text-3">47-01 111th St, Queens, NY 11368</p>
          <p class="m-text">Aquí vivimos los dos días. El horario exacto te lo confirmamos por correo junto con tu entrada.</p>
          <a class="m-link m-text-3 vn__map" href="{MAPA}" target="_blank" rel="noopener">Abrir en Google Maps</a>
        </div>
      </li>
      <li class="vn__panel">
        <figure class="vn__photo"><img src="{ny(TREN)}" alt="Una estación elevada del tren en Queens" width="3840" height="2560" loading="lazy"></figure>
        <div class="vn__text">
          <h3 class="m-text-6">En tren desde Manhattan</h3>
          <p class="m-text-3">Línea 7 · estación 111 St</p>
          <p class="m-text">Toma la línea 7 hasta la estación 111 St. De ahí son unos minutos caminando hasta la entrada.</p>
        </div>
      </li>
      <li class="vn__panel">
        <figure class="vn__photo"><img src="{ny(QUEENS)}" alt="Vista de la ciudad de día desde lo alto" width="3840" height="2560" loading="lazy"></figure>
        <div class="vn__text">
          <h3 class="m-text-6">En carro</h3>
          <p class="m-text-3">Flushing Meadows, Queens</p>
          <p class="m-text">Antes del evento te enviamos las indicaciones para llegar en carro junto con la confirmación de tu entrada.</p>
        </div>
      </li>
    </ul>
  </div>
</section>

<!-- guía: acceso destacado a la guía del evento -->
<section id="guia" class="gb wrap" aria-labelledby="gb-titulo">
  <a class="gb__card" href="guia.html">
    <span class="gb__kicker m-text-3">Para quienes vienen de lejos</span>
    <span id="gb-titulo" class="gb__title">Guía del evento</span>
    <span class="gb__text m-text">Aeropuertos, hoteles cerca del lugar, cómo llegar, qué traer, el clima de marzo y dónde comer en Queens. Todo en una ruta paso a paso.</span>
    <span class="gb__btn">Abrir la guía</span>
  </a>
</section>

<!-- faq: questions in native details elements -->
<section id="faq" class="fq wrap" data-8b-section="faq">
  <h2 class="fq__title m-text-4" style="--len:9" data-8b-motion="cut" data-8b-enter="90%">Preguntas</h2>
  <div class="fq__body">
    <p class="fq__note m-text-3">[Antes de reservar]</p>
    <p class="fq__mapa">{mapa_museo_boton}</p>
    <div class="fq__list" data-8b-items=":scope > .fq__item">
      <details class="fq__item ruled" data-8b-motion="rule" data-8b-enter="95%">
        <summary class="fq__q"><span class="m-text-6">¿Necesito tener buen crédito para ir?</span></summary>
        <p class="fq__a m-text">No. El evento está pensado justamente para quien quiere entender su crédito y trabajarlo, esté como esté.</p>
      </details>
      <details class="fq__item ruled" data-8b-motion="rule" data-8b-enter="95%">
        <summary class="fq__q"><span class="m-text-6">¿Esto es un servicio de credit repair?</span></summary>
        <p class="fq__a m-text">No. Es un entrenamiento en vivo de cómo disputar, organizar y estructurar cualquier anomalía en tu reporte de crédito con las leyes del consumidor y las estrategias que te mueven a un mejor lugar.</p>
      </details>
      <details class="fq__item ruled" data-8b-motion="rule" data-8b-enter="95%">
        <summary class="fq__q"><span class="m-text-6">¿Me garantizan que suba mi score o que me aprueben un préstamo?</span></summary>
        <p class="fq__a m-text">No. Nadie honesto puede garantizar eso. Lo que sí te llevas es claridad sobre tu situación y un orden para actuar.</p>
      </details>
      <details class="fq__item ruled" data-8b-motion="rule" data-8b-enter="95%">
        <summary class="fq__q"><span class="m-text-6">¿Qué debo llevar?</span></summary>
        <p class="fq__a m-text">Tu reporte de crédito, tu computadora o tablet. La disposición de cambiar tu crédito a mejor.</p>
      </details>
      <details class="fq__item ruled" data-8b-motion="rule" data-8b-enter="95%">
        <summary class="fq__q"><span class="m-text-6">¿No tengo computadora, qué hago?</span></summary>
        <p class="fq__a m-text">Escríbenos antes del evento a <a class="m-link" href="mailto:ndiaz@rehobott.com">ndiaz@rehobott.com</a> y te orientamos.</p>
      </details>
      <details class="fq__item ruled" data-8b-motion="rule" data-8b-enter="95%">
        <summary class="fq__q"><span class="m-text-6">¿Qué necesito para entrar?</span></summary>
        <p class="fq__a m-text">Tu boleto digital con código QR y una identificación vigente con foto, con el mismo nombre de tu registro. Llega 45 minutos antes para registro y orientación.</p>
      </details>
      <details class="fq__item ruled" data-8b-motion="rule" data-8b-enter="95%">
        <summary class="fq__q"><span class="m-text-6">¿En qué idioma es?</span></summary>
        <p class="fq__a m-text">La programación principal es en español, con participación bilingüe según el segmento.</p>
      </details>
      <details class="fq__item ruled" data-8b-motion="rule" data-8b-enter="95%">
        <summary class="fq__q"><span class="m-text-6">¿Hay estacionamiento?</span></summary>
        <p class="fq__a m-text">Sí. El museo cobra $15 por carro en su lote, sujeto a cambios y disponibilidad durante eventos. También llegas en el tren 7 hasta 111 St.</p>
      </details>
      <details class="fq__item ruled" data-8b-motion="rule" data-8b-enter="95%">
        <summary class="fq__q"><span class="m-text-6">¿Puedo transferir mi entrada o llevar invitados?</span></summary>
        <p class="fq__a m-text">Cada persona necesita su propia entrada. Los cambios dependen de los términos del boleto y se solicitan antes del evento; el QR no se comparte.</p>
      </details>
      <details class="fq__item ruled" data-8b-motion="rule" data-8b-enter="95%">
        <summary class="fq__q"><span class="m-text-6">¿Qué pasa si llego tarde?</span></summary>
        <p class="fq__a m-text">Puede haber pausas de acceso para no interrumpir las sesiones. Sal con tiempo: el sábado 6 y el domingo 7 de marzo de 2027 se empieza puntual.</p>
      </details>
      <details class="fq__item ruled" data-8b-motion="rule" data-8b-enter="95%">
        <summary class="fq__q"><span class="m-text-6">¿Cómo me ubico dentro del museo?</span></summary>
        <p class="fq__a m-text">El New York Hall of Science tiene tres niveles y áreas exteriores. Aquí tienes el mapa, y el día del evento la señalización te lleva a las salas. </p><p class="fq__a">{mapa_museo_boton}</p>
      </details>
      <details class="fq__item ruled" data-8b-motion="rule" data-8b-enter="95%">
        <summary class="fq__q"><span class="m-text-6">Vengo de fuera de Nueva York, ¿dónde me quedo y dónde como?</span></summary>
        <p class="fq__a m-text">Preparamos una guía del evento con aeropuertos, hoteles cerca del lugar, cómo llegar, clima de marzo y restaurantes en Queens. <a class="m-link" href="guia.html">Abrir la guía del evento</a>.</p>
      </details>
      <details class="fq__item ruled" data-8b-motion="rule" data-8b-enter="95%">
        <summary class="fq__q"><span class="m-text-6">¿Puedo ir solo a un día?</span></summary>
        <p class="fq__a m-text">Las entradas son para los dos días. El segundo día se apoya en lo que trabajamos el primero.</p>
      </details>
      <details class="fq__item ruled" data-8b-motion="rule" data-8b-enter="95%">
        <summary class="fq__q"><span class="m-text-6">¿Cuál es la diferencia entre General y VIP?</span></summary>
        <p class="fq__a m-text">El contenido es el mismo. La VIP suma asientos preferenciales, zona VIP, networking con los speakers y acceso prioritario a las mesas privadas del domingo.</p>
      </details>
      <details class="fq__item ruled" data-8b-motion="rule" data-8b-enter="95%">
        <summary class="fq__q"><span class="m-text-6">¿Cuál es la política de cancelación?</span></summary>
        <p class="fq__a m-text">La encuentras en los Términos y Condiciones. Si tienes un caso particular, escríbenos y lo vemos.</p>
      </details>
    </div>
  </div>
</section>

<!-- passes: two ticket cards (General, VIP) with a presale / regular price switch (animation: scene:passes) -->
<section id="passes" class="ps wrap" data-8b-section="passes">
  <div class="ps__head">
    <h2 class="ps__title m-text-4" style="--len:8" data-8b-motion="cut" data-8b-enter="90%">Entradas</h2>
    <div class="ps__side">
      <p class="ps__lead m-text">Las dos entradas incluyen ambos días completos y todo el material. <span data-eb>Precio early bird hasta el 5 de enero de 2027.</span> Los impuestos de venta se suman al pagar.</p>
    </div>
  </div>
  <ul class="ps__list" data-8b-items=":scope > .ps__ticket">
    <li class="ps__ticket">
      <div class="ps__body m-surface">
        <p class="ps__span m-text-3">[Sábado y domingo]</p>
        <h3 class="m-text-6">General</h3>
        <ul class="ps__incl m-text">
          <li>Acceso a los dos días</li>
          <li>Workbook, mapa de trabajo y modelos de cartas</li>
          <li>Calendario de 30, 60 y 90 días</li>
          <li>Comunidad, sesión grupal de seguimiento y grabaciones</li>
        </ul>
      </div>
      <div class="ps__stub m-surface">
        <p class="ps__eb m-text-3" data-eb>Early bird · hasta el 5 de enero</p>
        <p class="ps__antes m-text-3" data-eb>Precio regular <s>$599.99</s></p>
        <p class="ps__price"><span data-eb>$399</span><span data-reg hidden>$599.99</span></p>
        <a class="m-btn" href="https://buy.stripe.com/dRmbJ2goXbtQ4P59TVa7C0v" data-href-reg="https://buy.stripe.com/9B6cN60pZapMepF5DFa7C0x" target="_blank" rel="noopener"><span class="m-btn__label">Reservar General</span></a>
      </div>
    </li>
    <li class="ps__ticket ps__ticket--negro">
      <div class="ps__body m-surface">
        <p class="ps__span m-text-3">[Todo lo de General, y más]</p>
        <h3 class="m-text-6">VIP</h3>
        <ul class="ps__incl m-text">
          <li>Asientos preferenciales y zona VIP</li>
          <li>Networking con los speakers y el equipo</li>
          <li>Acceso prioritario a las mesas privadas del día 2</li>
          <li>Todo lo que incluye la entrada General</li>
        </ul>
      </div>
      <div class="ps__stub m-surface">
        <p class="ps__eb m-text-3" data-eb>Early bird · hasta el 5 de enero</p>
        <p class="ps__antes m-text-3" data-eb>Precio regular <s>$999.99</s></p>
        <p class="ps__price"><span data-eb>$699</span><span data-reg hidden>$999.99</span></p>
        <a class="m-btn" href="https://buy.stripe.com/bJe8wQegP8hEgxNfefa7C0w" data-href-reg="https://buy.stripe.com/eVq14o1u38hE5T9d67a7C0y" target="_blank" rel="noopener"><span class="m-btn__label">Reservar VIP</span></a>
      </div>
    </li>
  </ul>
</section>

<!-- contact: a panel with four contact lines -->
<section id="contact" class="ct wrap" data-8b-section="contact">
  <div class="ct__panel m-surface" data-8b-motion="gate">
    <h2 class="ct__title m-text-4" style="--len:10" data-8b-motion="cut" data-8b-enter="90%">Escríbenos</h2>
    <div class="ct__grid">
      <p class="ct__line m-text-2">¿Tienes una pregunta antes de reservar? Te respondemos directamente.</p>
      <dl class="ct__list">
        <div><dt class="m-text-3">Entradas y dudas</dt><dd><a class="m-link" href="mailto:{EMAIL}">{EMAIL}</a></dd></div>
        <div><dt class="m-text-3">Teléfono</dt><dd><a class="m-link" href="tel:{TEL}">{TEL_TXT}</a></dd></div>
        <div><dt class="m-text-3">Capital Path</dt><dd><a class="m-link" href="https://www.rehobott.com/capitalpath" target="_blank" rel="noopener">rehobott.com/capitalpath</a></dd></div>
        <div><dt class="m-text-3">Patrocinio</dt><dd><a class="m-link" href="{PATROCINIO}" target="_blank" rel="noopener">Ver la propuesta para patrocinadores</a></dd></div>
      </dl>
    </div>
  </div>
</section>
</main>
<!-- footer: wordmark across the width, a closing line with the main email, footer links, social links and the copyright line -->
<footer id="site-footer" class="ft" data-8b-section="footer">
  <div class="ft__top">
    <p class="ft__mark m-text-7" style="--len:20" data-8b-motion="gate">Despierta al Capital</p>
    <div>
      <p class="ft__line m-text-2">Nos vemos en Queens.</p>
      <a class="ft__mail m-link" href="mailto:{EMAIL}">{EMAIL}</a>
    </div>
    <nav class="ft__nav" aria-label="Pie de página">
      <ul class="m-text-3">
        <li class="ruled" data-8b-motion="rule" data-8b-enter="95%"><a href="#selection" class="m-link">Los dos días</a></li>
        <li class="ruled" data-8b-motion="rule" data-8b-enter="95%"><a href="#jury" class="m-link">Speakers</a></li>
        <li class="ruled" data-8b-motion="rule" data-8b-enter="95%"><a href="#passes" class="m-link">Entradas</a></li>
        <li class="ruled" data-8b-motion="rule" data-8b-enter="95%"><a href="#contact" class="m-link">Contacto</a></li>
      </ul>
    </nav>
  </div>
  <div class="ft__bottom m-text-3">
    <p class="ft__aviso">Despierta al Capital es una experiencia de desarrollo empresarial y acceso al capital. No ofrecemos asesoría legal, financiera ni de inversión, y no garantizamos cambios en tu puntaje de crédito ni la aprobación de financiamiento.</p>
    <ul class="ft__social">
      <li><a class="m-link" href="https://www.rehobott.com/capitalpath" target="_blank" rel="noopener">Capital Path</a></li>
      <li><a class="m-link" href="{PATROCINIO}" target="_blank" rel="noopener">Patrocinio</a></li>
    </ul>
    <p>© 2027 Rehobot Strategy Corp. · Fotos: Unsplash; New York Hall of Science: <a href="https://commons.wikimedia.org/wiki/File:New_York_Hall_of_Science_(48613180593).jpg" style="color:inherit" target="_blank" rel="noopener">Ajay Suresh</a>, <a href="https://creativecommons.org/licenses/by/2.0/" style="color:inherit" target="_blank" rel="noopener">CC BY 2.0</a> · Design: <a href="https://8b.com/" style="color:inherit" data-8b-credit>8B</a></p>
  </div>
</footer>
'''

# Sin corchetes en los textos (pedido del cliente)
cuerpo = re.sub(r'>\[([^\]<]*)\]<', r'>\1<', cuerpo)

i_body = s.find('<body')
i_foot = s.find('</footer>') + len('</footer>')
assert i_body > 0 and i_foot > i_body
s = s[:i_body] + cuerpo + s[i_foot:]

# Textos que quedan en los scripts de la plantilla (etiquetas del menú, etc.)
s = s.replace('aria-label="Main"', 'aria-label="Principal"')

import mapa_museo
s = s.replace('</head>', mapa_museo.CSS + '</head>', 1)
PRECIO_JS = '''<script>
(() => {
  // Early bird hasta el 5 de enero de 2027 (hora de Nueva York). Desde el 6 se muestra el precio regular.
  if (Date.now() < new Date('2027-01-06T00:00:00-05:00').getTime()) return;
  document.querySelectorAll('[data-eb]').forEach(e => { e.hidden = true; });
  document.querySelectorAll('[data-reg]').forEach(e => { e.hidden = false; });
  document.querySelectorAll('[data-href-reg]').forEach(a => { a.href = a.dataset.hrefReg; });
})();
</script>
'''
s = s.replace('</body>', mapa_museo.HTML + mapa_museo.JS + PRECIO_JS + '</body>', 1)

restos = [w for w in ['Cut Short', 'Glasgow', 'cutshort.example', 'data-8b-placeholder'] if w in s]
if restos:
    print('AVISO: quedan restos de la plantilla:', restos)
open('index.html', 'w', encoding='utf-8').write(s)
print('index.html escrito:', len(s), 'caracteres')
