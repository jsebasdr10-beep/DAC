"""Construye guia.html (Guía del evento) reutilizando la cabecera, los estilos y los scripts base de index.html.

Uso: python3 tools/construir_guia.py   (después de construir index.html)
Contenido tomado de la Guía Oficial y la Guía de Restaurantes de Despierta al Capital,
actualizado al 6 y 7 de marzo de 2027 y verificado en noviembre de 2026.
"""
import re
import mapa_museo

idx = open('index.html', encoding='utf-8').read()

# Cabecera y estilos de la página principal
head = idx[:idx.index('</head>')]
head = re.sub(r'<title>.*?</title>', '<title>Guía del evento: Despierta al Capital 2027</title>', head, flags=re.S)
head = re.sub(r'<meta name="description" content="[^"]*">',
              '<meta name="description" content="Guía para asistentes de Despierta al Capital 2027: cómo llegar, dónde hospedarte, qué traer, clima de marzo, dónde comer y preguntas frecuentes.">', head)

# Scripts base (barra de navegación y animaciones genéricas); sin las escenas de la portada
def parte(nombre):
    m = re.search(r'<script data-8b-part="' + re.escape(nombre) + r'">.*?</script>', idx, re.S)
    return m.group(0) if m else ''
scripts = parte('section-script:site-nav') + '\n' + parte('motion-kit')
nav = re.search(r'<header id="site-nav".*?</header>', idx, re.S).group(0)
for a, b in [('href="#manifesto"', 'href="index.html#manifesto"'), ('href="#selection"', 'href="index.html#selection"'),
             ('href="#jury"', 'href="index.html#jury"'), ('href="#venues"', 'href="#llegar"'), ('href="#faq"', 'href="#preguntas"'),
             ('href="#passes"', 'href="index.html#passes"'), ('href="#opening"', 'href="index.html"')]:
    nav = nav.replace(a, b)
nav = nav.replace('>El lugar</a>', '>Cómo llegar</a>')
footer = re.search(r'<footer id="site-footer".*?</footer>', idx, re.S).group(0)
for a, b in [('href="#selection"', 'href="index.html#selection"'), ('href="#jury"', 'href="index.html#jury"'),
             ('href="#passes"', 'href="index.html#passes"'), ('href="#contact"', 'href="index.html#contact"')]:
    footer = footer.replace(a, b)

CSS = '''
<style>
/* ===== Guía del evento ===== */
.gd { padding-top: 120px; }
.gd-hero { padding-bottom: clamp(48px, 7vw, 96px); }
.gd-hero__kicker { color: var(--color-7); margin: 0 0 18px; }
.gd-hero__title { font-family: var(--font-1); font-weight: 600; letter-spacing: -0.045em; line-height: .9; margin: 0 0 28px;
  font-size: min(15vw, calc((100vw - 2 * var(--space-1)) / (var(--len) * 0.5))); }
.gd-hero__lead { max-width: 34em; margin: 0 0 36px; }
.gd-facts { display: grid; grid-template-columns: repeat(3, 1fr); gap: 1px; background: var(--color-6); border: 1px solid var(--color-6); border-radius: var(--radius-1); overflow: hidden; }
.gd-facts > div { background: var(--color-1); padding: 18px 20px; display: grid; gap: 6px; align-content: start; }
.gd-facts dt { color: var(--color-4); }
.gd-facts dd { margin: 0; }
.gd-tip { margin-top: 18px; padding: 16px 20px; border-radius: var(--radius-1); background: linear-gradient(120deg, #940B15 0%, #BA1721 100%); color: #fff; display: flex; gap: 14px; align-items: baseline; flex-wrap: wrap; }
.gd-tip strong { font-family: var(--font-3); font-size: 12.5px; letter-spacing: .06em; text-transform: uppercase; font-weight: 500; }

.gd-indice { display: flex; flex-wrap: wrap; gap: 8px; margin: 28px 0 0; padding: 0; list-style: none; }
.gd-indice a { display: inline-block; padding: 9px 14px; border: 1px solid var(--color-6); border-radius: 999px; text-decoration: none; color: var(--color-2); }
.gd-indice a:hover { border-color: var(--color-2); }

.ruta { list-style: none; margin: 0; padding: 0; position: relative; counter-reset: parada; }
.ruta::before { content: ""; position: absolute; left: 21px; top: 0; bottom: 0; width: 2px; background: repeating-linear-gradient(var(--color-7) 0 18px, transparent 18px 32px); }
.parada { position: relative; padding: 0 0 clamp(64px, 9vw, 120px) 76px; counter-increment: parada; scroll-margin-top: 90px; }
.parada::before { content: counter(parada, decimal-leading-zero); position: absolute; left: 0; top: 0; width: 44px; height: 44px; border-radius: 50%; display: grid; place-items: center;
  background: var(--color-2); color: var(--color-1); font-family: var(--font-3); font-size: 13px; letter-spacing: .04em; }
.parada__eyebrow { color: var(--color-4); margin: 10px 0 10px; }
.parada__title { font-family: var(--font-1); font-weight: 600; letter-spacing: -0.035em; line-height: 1; margin: 0 0 18px; font-size: clamp(34px, 5.4vw, 68px); }
.parada__lead { max-width: 40em; margin: 0 0 30px; }

.gd-grid { display: grid; gap: 14px; grid-template-columns: repeat(var(--cols, 3), 1fr); }
.gd-card { border-radius: var(--radius-1); background: var(--color-3); padding: 20px; display: grid; gap: 8px; align-content: start; }
.gd-card--negro { background: #020202; color: #fff; --color-4: #bdb4b4; }
.gd-card__tag { color: var(--color-7); }
.gd-card--negro .gd-card__tag { color: #f0a3a7; }
.gd-card h3 { font-family: var(--font-1); font-weight: 500; font-size: 22px; letter-spacing: -0.02em; line-height: 1.1; margin: 0; }
.gd-card p { margin: 0; }
.gd-card .m-text { color: var(--color-4); }
.gd-nota { margin-top: 18px; padding: 16px 20px; border-left: 3px solid var(--color-7); background: var(--color-3); border-radius: 0 var(--radius-1) var(--radius-1) 0; max-width: 52em; }
.gd-nota strong { display: block; font-family: var(--font-3); font-size: 12.5px; letter-spacing: .06em; text-transform: uppercase; font-weight: 500; margin-bottom: 4px; }

.gd-lista { list-style: none; margin: 0; padding: 0; border-top: 1px solid var(--color-6); }
.gd-lista li { display: grid; grid-template-columns: minmax(140px, 26%) 1fr; gap: 6px 24px; padding: 18px 0; border-bottom: 1px solid var(--color-6); }
.gd-lista li > :first-child { font-family: var(--font-1); font-weight: 500; font-size: 20px; letter-spacing: -0.02em; }
.gd-lista .m-text { color: var(--color-4); margin: 4px 0 0; }

.gd-clima { display: grid; grid-template-columns: repeat(2, 1fr); gap: 14px; margin-bottom: 14px; }
.gd-clima__num { font-family: var(--font-1); font-weight: 600; letter-spacing: -0.05em; line-height: 1; font-size: clamp(56px, 8vw, 96px); }
.gd-clima__num small { font-size: .35em; letter-spacing: 0; color: var(--color-4); margin-left: 6px; }

.gd-mesa { display: grid; grid-template-columns: repeat(2, 1fr); gap: 14px; }
.gd-mesa .gd-card h3 { font-size: 20px; }
.gd-sub { font-family: var(--font-1); font-weight: 500; font-size: 26px; letter-spacing: -0.02em; margin: 36px 0 14px; }

.gd-faq details { border-bottom: 1px solid var(--color-6); }
.gd-faq summary { cursor: pointer; list-style: none; padding: 18px 36px 18px 0; position: relative; font-family: var(--font-1); font-weight: 500; font-size: 21px; letter-spacing: -0.02em; }
.gd-faq summary::-webkit-details-marker { display: none; }
.gd-faq summary::after { content: "+"; position: absolute; right: 4px; top: 14px; font-size: 26px; color: var(--color-7); transition: transform .2s; }
.gd-faq details[open] summary::after { transform: rotate(45deg); }
.gd-faq details p { margin: 0 0 18px; color: var(--color-4); max-width: 46em; }

.gd-fuentes { font-size: 14px; color: var(--color-4); }
.gd-fuentes ol { padding-left: 1.2em; display: grid; gap: 6px; }
.gd-fuentes a { color: inherit; }

@media (max-width: 900px) { .gd-grid { --cols: 2 !important; } }
@media (max-width: 760px) {
  .gd { padding-top: 96px; }
  .gd-facts { grid-template-columns: 1fr 1fr; }
  .ruta::before { left: 15px; }
  .parada { padding-left: 50px; }
  .parada::before { width: 32px; height: 32px; font-size: 11px; }
  .gd-grid, .gd-mesa { grid-template-columns: 1fr; --cols: 1 !important; }
  .gd-lista li { grid-template-columns: 1fr; }
  .gd-clima { grid-template-columns: 1fr; }
  .gd-grid > *, .gd-mesa > *, .gd-clima > * { min-width: 0; }
}
@media (max-width: 420px) { .gd-facts { grid-template-columns: 1fr; } }
</style>
'''


def card(tag, titulo, texto, negro=False):
    return (f'<div class="gd-card{" gd-card--negro" if negro else ""}">'
            + (f'<p class="gd-card__tag m-text-3">{tag}</p>' if tag else '')
            + f'<h3>{titulo}</h3><p class="m-text">{texto}</p></div>')


def resto(n, nombre, zona, precio, texto, nota):
    return (f'<div class="gd-card"><p class="gd-card__tag m-text-3">{zona} · {precio}</p>'
            f'<h3>{nombre}</h3><p class="m-text">{texto}</p><p class="m-text-3">{nota}</p></div>')


cuerpo = f'''
<main class="gd wrap">

  <section class="gd-hero" aria-labelledby="gd-titulo">
    <p class="gd-hero__kicker m-text-3">Guía del evento</p>
    <h1 id="gd-titulo" class="gd-hero__title" style="--len:10" data-8b-motion="cut" data-8b-enter="95%">Tu ruta a Despierta al Capital</h1>
    <p class="gd-hero__lead m-text-2">Todo lo que necesitas para llegar, quedarte y aprovechar los dos días en Nueva York. Guarda esta página en tu teléfono y compártela con quien va contigo.</p>
    <dl class="gd-facts">
      <div><dt class="m-text-3">Fecha</dt><dd class="m-text">Sábado 6 y domingo 7 de marzo de 2027</dd></div>
      <div><dt class="m-text-3">Lugar</dt><dd class="m-text">New York Hall of Science, 47-01 111th St, Corona, Queens, NY 11368</dd></div>
      <div><dt class="m-text-3">Formato</dt><dd class="m-text">Entrenamiento en vivo, disputa guiada, paneles, conexiones y activaciones de marcas</dd></div>
      <div><dt class="m-text-3">Para quién</dt><dd class="m-text">Emprendedores, profesionales, inversionistas, realtors, dealers, multiservices y sector financiero</dd></div>
      <div><dt class="m-text-3">Idioma</dt><dd class="m-text">Programación principal en español, con participación bilingüe según el segmento</dd></div>
      <div><dt class="m-text-3">Acceso</dt><dd class="m-text">Tu boleto digital con código QR y una identificación vigente con foto</dd></div>
    </dl>
    <p class="gd-tip"><strong>Recomendación</strong><span class="m-text">Llega 45 minutos antes para registro, seguridad y orientación.</span></p>
    <ul class="gd-indice m-text-3" aria-label="Paradas de la ruta">
      <li><a href="#viajar">Antes de viajar</a></li>
      <li><a href="#aeropuertos">Llegada</a></li>
      <li><a href="#hospedaje">Hospedaje</a></li>
      <li><a href="#llegar">Cómo llegar</a></li>
      <li><a href="#traer">Qué traer</a></li>
      <li><a href="#clima">Clima y vestimenta</a></li>
      <li><a href="#dias">Los dos días</a></li>
      <li><a href="#comer">Dónde comer</a></li>
      <li><a href="#queens">Descubre Queens</a></li>
      <li><a href="#preguntas">Preguntas</a></li>
    </ul>
  </section>

  <ol class="ruta">

    <li class="parada" id="viajar">
      <p class="parada__eyebrow m-text-3">Pagos y presupuesto</p>
      <h2 class="parada__title">Antes de viajar</h2>
      <p class="parada__lead m-text">En Nueva York tu teléfono también es tu billetera. La moneda es el dólar estadounidense (USD) y casi todos los comercios aceptan tarjeta y pagos móviles, pero conviene llevar un poco de efectivo. Antes de viajar, avisa a tu banco si aplica, revisa los cargos por transacciones internacionales y confirma que tu tarjeta permita pagos sin contacto.</p>
      <div class="gd-grid" style="--cols:4">
        {card('01', 'Tap to pay', 'Tarjeta sin contacto, Apple Pay o Google Pay funcionan casi en todas partes, incluido el metro.')}
        {card('02', 'Impuestos', 'El precio que ves puede no incluir el sales tax. Deja un margen en tu presupuesto.')}
        {card('03', 'Propinas', 'En restaurantes con servicio, revisa si la propina ya está incluida antes de añadirla.')}
        {card('04', 'Seguridad', 'No pierdas de vista tus tarjetas y activa las alertas instantáneas de tu banco.')}
      </div>
    </li>

    <li class="parada" id="aeropuertos">
      <p class="parada__eyebrow m-text-3">Llegada a Nueva York</p>
      <h2 class="parada__title">Tres aeropuertos, un destino</h2>
      <p class="parada__lead m-text">LaGuardia suele ser la llegada más cercana a Queens. JFK concentra las conexiones internacionales. Newark puede convenir, pero exige cruzar desde New Jersey.</p>
      <div class="gd-grid" style="--cols:3">
        {card('LGA · El más cercano', 'LaGuardia', 'El bus Q70, gratuito, te lleva a Jackson Heights para conectar con el metro. También hay taxi y rideshare oficial.', True)}
        {card('JFK · Internacional', 'John F. Kennedy', 'Toma el AirTrain hacia Jamaica o Howard Beach para conectar con el LIRR o el metro.')}
        {card('EWR · Alternativa', 'Newark', 'Suma tiempo para el cruce desde New Jersey, los peajes y las posibles conexiones.')}
      </div>
      <p class="gd-nota m-text"><strong>Decisión inteligente</strong>Compara vuelo, traslado y tiempo total. El precio del boleto de avión no es el costo completo.</p>
    </li>

    <li class="parada" id="hospedaje">
      <p class="parada__eyebrow m-text-3">Dónde hospedarte</p>
      <h2 class="parada__title">Quédate cerca de la experiencia</h2>
      <p class="parada__lead m-text">Flushing y la zona de LaGuardia reducen el traslado al New York Hall of Science y te dejan cerca del tren 7, de restaurantes y de las conexiones a Manhattan. Las tarifas y la disponibilidad cambian: reserva directamente con el hotel y confirma sus políticas.</p>
      <ul class="gd-lista">
        <li><span>Premium</span><div><p class="m-text-6">Renaissance New York Flushing Hotel at Tangram</p><p class="m-text">133-36 37th Ave, Flushing. Cerca del tren 7 y de restaurantes; shuttle a LaGuardia según disponibilidad.</p></div></li>
        <li><span>Ejecutivo</span><div><p class="m-text-6">Hyatt Place Flushing / LaGuardia Airport</p><p class="m-text">133-42 39th Ave, Flushing. Ubicación céntrica para moverte, comer y llegar a Main Street.</p></div></li>
        <li><span>Boutique</span><div><p class="m-text-6">Marco LaGuardia Hotel &amp; Suites</p><p class="m-text">137-07 Northern Blvd, Flushing. Suites cerca de LaGuardia y del centro de Flushing.</p></div></li>
        <li><span>Práctico</span><div><p class="m-text-6">Hotel Indigo Flushing – LaGuardia</p><p class="m-text">36-03 Prince St, Flushing. Opción moderna cerca del transporte y de la oferta gastronómica.</p></div></li>
      </ul>
      <p class="gd-nota m-text"><strong>Antes de reservar</strong>Confirma la distancia real, el estacionamiento, el depósito, el horario de check-in y la cancelación. Ningún hotel está incluido con la entrada, salvo anuncio oficial.</p>
    </li>

    <li class="parada" id="llegar">
      <p class="parada__eyebrow m-text-3">El lugar</p>
      <h2 class="parada__title">Cómo llegar al New York Hall of Science</h2>
      <p class="parada__lead m-text">47-01 111th St, Corona, Queens, NY 11368. Al llegar, sigue la señalización del evento para la entrada y el registro. <a class="m-link" href="https://www.google.com/maps/search/?api=1&amp;query=New+York+Hall+of+Science+47-01+111th+St+Queens" target="_blank" rel="noopener">Abrir en Google Maps</a></p>
      <p style="margin:0 0 30px">{mapa_museo.BOTON}</p>
      <div class="gd-grid" style="--cols:3">
        {card('Metro', 'Tren 7 hasta 111 St', 'Desde la estación caminas unos cuatro bloques hasta el museo.', True)}
        {card('Bus', 'Q23, Q58 y Q48', 'El Q23 y el Q58 paran en Corona Ave y 108th St; el Q48, en 111th St y Roosevelt Ave. Revisa el servicio en tiempo real antes de salir.')}
        {card('Carro', 'Estacionamiento del museo', 'El museo publica $15 por carro y $20 por vehículo de grupo. Hay una entrada para carros por la 46th Ave y 111th St, si vienes por el Grand Central Parkway. Puede cambiar durante eventos.')}
      </div>
      <p class="gd-nota m-text"><strong>Tarifa del metro y el bus</strong>$3 por viaje. Paga con OMNY tocando con tu tarjeta o teléfono, siempre con el mismo método: después de 12 viajes en siete días, el resto es gratis (tope de $35 por semana).</p>
    </li>

    <li class="parada" id="traer">
      <p class="parada__eyebrow m-text-3">Lo que necesitas</p>
      <h2 class="parada__title">Qué traer</h2>
      <p class="parada__lead m-text">Este no es un evento para mirar desde una silla. Es una experiencia de trabajo: vas a analizar tu reporte, preparar tus disputas y convertir información en decisiones.</p>
      <div class="gd-grid" style="--cols:3">
        {card('Imprescindible', 'Tu reporte de crédito', 'A mano y actualizado. Es la base de la lectura guiada y de la disputa en vivo.', True)}
        {card('Imprescindible', 'Computadora o tablet + cargador', 'Lista para trabajar: batería, actualizaciones, navegador y acceso a tu correo.', True)}
        {card('', '¿No tienes computadora?', 'Escríbenos antes del evento a ndiaz@rehobott.com y te orientamos.')}
        {card('', 'Boleto digital', 'Descárgalo antes de llegar y sube el brillo de la pantalla para escanear el QR.')}
        {card('', 'Identificación', 'Vigente, con foto y con el mismo nombre de tu registro.')}
        {card('', 'Tu contacto profesional', 'LinkedIn, Instagram o una tarjeta digital con QR para convertir contactos en relaciones.')}
      </div>
      <p class="gd-nota m-text"><strong>Y lo más importante</strong>La disposición de cambiar tu crédito a mejor. No compartas contraseñas ni datos sensibles con otros asistentes.</p>
    </li>

    <li class="parada" id="clima">
      <p class="parada__eyebrow m-text-3">Vestimenta y clima</p>
      <h2 class="parada__title">Executive smart, listo para marzo</h2>
      <p class="parada__lead m-text">A principios de marzo Nueva York todavía está fresco: los días suben poco a poco hacia la primavera, pero las mañanas y las noches son frías y puede llover. Revisa el pronóstico 48 horas antes.</p>
      <div class="gd-clima">
        <div class="gd-card"><p class="gd-card__tag m-text-3">Máxima promedio en marzo</p><p class="gd-clima__num">50°F<small>10 °C</small></p></div>
        <div class="gd-card"><p class="gd-card__tag m-text-3">Mínima promedio en marzo</p><p class="gd-clima__num">36°F<small>2 °C</small></p></div>
      </div>
      <div class="gd-grid" style="--cols:2">
        {card('Día 1 · Sábado', 'Smart business', 'Blazer, camisa o knitwear; pantalón estructurado o denim oscuro; zapatos cómodos y pulidos. Lleva capas para entrar y salir del lugar.')}
        {card('Día 2 · Domingo', 'Executive edge', 'Sube un nivel: traje relajado, vestido estructurado o un conjunto monocromático. Profesional, fotogénico y auténtico.')}
      </div>
      <ul class="gd-lista" style="margin-top:14px">
        <li><span>Abrigo</span><p class="m-text">Uno que proteja del frío y del viento; una chaqueta impermeable es buena idea.</p></li>
        <li><span>Calzado</span><p class="m-text">Cómodo para caminar y hacer networking todo el día.</p></li>
        <li><span>Accesorios</span><p class="m-text">Bufanda, guantes ligeros y un paraguas compacto.</p></li>
        <li><span>Colores</span><p class="m-text">Negro, gris, camel, blanco y acentos rojos.</p></li>
      </ul>
    </li>

    <li class="parada" id="dias">
      <p class="parada__eyebrow m-text-3">Agenda de la experiencia</p>
      <h2 class="parada__title">Dos días para cambiar la conversación</h2>
      <p class="parada__lead m-text">La secuencia final de speakers, horarios y sesiones se comunica por los canales oficiales. Esta es la arquitectura de la experiencia.</p>
      <div class="gd-grid" style="--cols:2">
        {card('Sábado 6 de marzo', 'Día 1: Despierta', 'Registro y apertura. Lectura guiada del reporte, disputa guiada en vivo con la estrategia de Rehobot, estructura personal y empresarial, panel de industria y conexiones estratégicas.', True)}
        {card('Domingo 7 de marzo', 'Día 2: Avanza', 'Crédito de negocio, ecosistema bancario, opciones de capital, estrategia de crecimiento, casos reales, tu plan de acción y cierre de la experiencia.', True)}
      </div>
      <div class="gd-grid" style="--cols:4; margin-top:14px">
        {card('1', 'Entender', 'Dónde estás y qué bloquea tu siguiente nivel.')}
        {card('2', 'Estructurar', 'Una ruta con intención, documentación y método.')}
        {card('3', 'Conectar', 'Expertos, aliados y oportunidades reales.')}
        {card('4', 'Ejecutar', 'Tres acciones concretas para los próximos 30 días.')}
      </div>
      <p class="gd-nota m-text"><strong>Tu compromiso</strong>Llega con preguntas, toma notas, preséntate a gente nueva y sal con tres acciones concretas para ejecutar en los próximos 30 días.</p>
    </li>

    <li class="parada" id="comer">
      <p class="parada__eyebrow m-text-3">Dónde comer</p>
      <h2 class="parada__title">Queens se entiende a través de su mesa</h2>
      <p class="parada__lead m-text">Cocina latina, asiática, italiana y americana: Corona, Jackson Heights y Flushing tienen una de las escenas gastronómicas más diversas de Nueva York. Para quienes vienen de lejos, aquí va una selección para seguir la conversación después del evento.</p>
      <div class="gd-grid" style="--cols:4">
        {card('Cerca del lugar', 'Corona', 'Sabores latinos y comida casual. Ideal para algo auténtico y rápido.')}
        {card('Una parada de tren', 'Jackson Heights', 'Cocina colombiana, ecuatoriana, india, nepalí y tibetana en pocas cuadras.')}
        {card('Main Street', 'Flushing', 'Dim sum, hot pot, noodles, panaderías y propuestas contemporáneas.')}
        {card('Flushing', 'Tangram', 'Complejo moderno con restaurantes, cafés, tiendas y espacios para reunirse.')}
      </div>

      <h3 class="gd-sub">Una noche especial</h3>
      <div class="gd-mesa">
        {resto(1, 'Prime Mēt', 'Flushing', '$$$–$$$$', 'Steakhouse con rooftop: vistas, cortes, cócteles y un ambiente elegante.', 'Reserva recomendada')}
        {resto(2, 'Blend on the Water', 'Long Island City', '$$$', 'Fusión latina con vista directa al skyline de Manhattan. Ceviches, paella y churrasco.', 'Reserva recomendada')}
        {resto(3, 'Park Side', 'Corona', '$$$', 'Una institución de Queens: cocina italiana clásica, muy cerca del New York Hall of Science.', 'Muy cerca del lugar')}
        {resto(4, 'The Bonnie', 'Astoria', '$$–$$$', 'Cocina americana y coctelería, con espacio para cenas en grupo y celebraciones.', 'Consulta para grupos')}
      </div>

      <h3 class="gd-sub">Sabores del mundo</h3>
      <div class="gd-mesa">
        {resto(5, 'Taverna Kyclades', 'Astoria', '$$–$$$', 'Pescados, mariscos y recetas griegas en uno de los restaurantes más reconocidos del barrio.', 'Puede haber espera')}
        {resto(6, 'When in Bangkok', 'Flushing', '$$–$$$', 'Cocina tailandesa moderna, colorida y fotogénica.', 'Confirma la reserva')}
        {resto(7, 'Haidilao Hot Pot', 'Flushing', '$$–$$$', 'Una cena interactiva alrededor de la mesa, perfecta para alargar el networking.', 'Ideal para grupos')}
        {resto(8, 'Nan Xiang Xiao Long Bao', 'Flushing', '$$', 'Famoso por sus soup dumplings y su comida reconfortante.', 'Sin reserva')}
      </div>

      <h3 class="gd-sub">Buenos y a buen precio</h3>
      <div class="gd-mesa">
        {resto(9, 'Rainhas Churrascaria', 'Corona', '$$–$$$', 'Rodizio brasileño: carnes servidas en la mesa, cómodo para grupos con buen apetito.', 'Llama antes si son grupo')}
        {resto(10, 'Pio Pio', 'Jackson Heights', '$$', 'Pollo a la brasa y platos peruanos para compartir. Casual y animado.', 'Buena opción familiar')}
        {resto(11, 'Jackson Diner', 'Jackson Heights', '$$', 'Cocina india tradicional, curries y platos para pedir al centro.', 'Comparte varios platos')}
        {resto(12, 'Tangram Food Hall', 'Flushing', '$–$$', 'La solución cuando el grupo quiere estilos distintos en un solo lugar.', 'Práctico y flexible')}
      </div>
      <p class="gd-nota m-text"><strong>Antes de reservar</strong>Confirma cuántos van, llama si son 8 o más (algunos piden depósito o consumo mínimo), pregunta la hora de la última orden, avisa alergias o restricciones y llega a tiempo. Horarios, menús y precios pueden cambiar.</p>
    </li>

    <li class="parada" id="queens">
      <p class="parada__eyebrow m-text-3">Si extiendes tu viaje</p>
      <h2 class="parada__title">Descubre Queens</h2>
      <p class="parada__lead m-text">Cerca del lugar hay ciencia, cultura, deporte y mucha historia de Nueva York.</p>
      <div class="gd-grid" style="--cols:3">
        {card('Flushing Meadows', 'Unisphere', 'El ícono de la Feria Mundial de 1964–65, dentro del Flushing Meadows Corona Park.')}
        {card('Flushing Meadows', 'Queens Museum', 'Arte, historia urbana y el famoso Panorama de la Ciudad de Nueva York.')}
        {card('Queens', 'Flushing', 'Uno de los centros gastronómicos y culturales más vivos de la ciudad.')}
        {card('Queens', 'Citi Field', 'La casa de los New York Mets, en el corredor deportivo de Queens.')}
        {card('Corona', 'Louis Armstrong House', 'La casa museo del gran músico de jazz, vecino emblemático de Corona.')}
        {card('A 40 minutos en el 7', 'Manhattan', 'Times Square, Rockefeller Center y la Quinta Avenida, al final de la línea 7.')}
      </div>
    </li>

    <li class="parada" id="preguntas">
      <p class="parada__eyebrow m-text-3">Lo esencial antes de llegar</p>
      <h2 class="parada__title">Preguntas frecuentes</h2>
      <p class="parada__lead m-text">La información puede actualizarse. Guarda tus correos de confirmación y revisa los canales oficiales.</p>
      <div class="gd-faq">
        <details><summary>¿Puedo transferir mi entrada?</summary><p>Depende de los términos del boleto. Solicita cualquier cambio antes del evento; el QR no se puede compartir.</p></details>
        <details><summary>¿Hay estacionamiento?</summary><p>Sí. El museo publica $15 por carro en su lote, sujeto a cambios y disponibilidad durante eventos.</p></details>
        <details><summary>¿Puedo llevar invitados?</summary><p>Cada persona necesita su propia entrada válida, salvo que el tipo de boleto diga lo contrario.</p></details>
        <details><summary>¿Habrá comida?</summary><p>La organización confirmará la disponibilidad. Ten opciones cercanas en mente y avisa con tiempo si tienes necesidades especiales.</p></details>
        <details><summary>¿Qué pasa si llego tarde?</summary><p>Puede haber pausas de acceso para no interrumpir las sesiones. Sal con tiempo y llega al menos 45 minutos antes.</p></details>
      </div>
      <p class="gd-nota m-text"><strong>Contacto</strong><a class="m-link" href="mailto:ndiaz@rehobott.com">ndiaz@rehobott.com</a> · <a class="m-link" href="tel:+16314010564">(631) 401-0564</a> · <a class="m-link" href="https://www.rehobott.com/capitalpath" target="_blank" rel="noopener">rehobott.com/capitalpath</a> · Instagram <a class="m-link" href="https://www.instagram.com/solismoya20/" target="_blank" rel="noopener">@solismoya20</a></p>
    </li>
  </ol>

  <section class="gd-fuentes" aria-labelledby="gd-fuentes">
    <h2 id="gd-fuentes" class="m-text-3">Fuentes, verificadas en noviembre de 2026</h2>
    <ol>
      <li><a href="https://nysci.org/visit" target="_blank" rel="noopener">New York Hall of Science: información para visitantes</a> (dirección, metro, buses y estacionamiento).</li>
      <li><a href="https://www.mta.info/press-release/mta-board-adopts-fare-and-toll-increases-take-effect-january-2026" target="_blank" rel="noopener">MTA: tarifas vigentes desde enero de 2026</a> ($3 por viaje y tope semanal de $35 con OMNY).</li>
      <li><a href="https://www.weather.gov/media/okx/Climate/Almanacs/nyc/nycmar.pdf" target="_blank" rel="noopener">National Weather Service: almanaque de marzo de Central Park</a> (promedios 1991–2020).</li>
      <li>LaGuardia, JFK, NYC Tourism y los sitios oficiales de cada hotel y restaurante. Precios, rutas, horarios y disponibilidad pueden cambiar: confirma antes de viajar.</li>
    </ol>
    <p>Esta guía es informativa. No constituye asesoría legal, financiera, migratoria ni de viaje. La agenda final, las políticas del evento y los beneficios de cada tipo de boleto prevalecen sobre este documento.</p>
  </section>
</main>
'''

doc = head + CSS + '</head>\n<body>\n' + nav + cuerpo + footer + '\n' + mapa_museo.HTML + mapa_museo.JS + scripts + '\n</body>\n</html>\n'
open('guia.html', 'w', encoding='utf-8').write(doc)
print('guia.html escrito:', len(doc), 'caracteres')
