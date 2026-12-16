---
name: Curso de Deep Learning, Andrés Cardona
description: Simuladores de clase con fondo ciruela oscuro, donde cada fórmula tiene al lado un laboratorio que la ejecuta.
colors:
  plum-night: "oklch(19.2% 0.035 315)"
  plum-band: "oklch(21.6% 0.047 309)"
  plum-well: "oklch(21% 0.042 313)"
  plum-panel: "oklch(25.1% 0.051 313)"
  plum-control: "oklch(28.3% 0.055 313)"
  plum-row: "oklch(30.2% 0.063 315)"
  plum-line: "oklch(32.7% 0.055 312)"
  plum-pressed: "oklch(35.5% 0.075 314)"
  chalk: "oklch(100% 0 0)"
  mist: "oklch(82.1% 0.033 310)"
  signal-rose: "oklch(77.5% 0.136 9)"
  lilac: "oklch(75.8% 0.071 303)"
  dusk: "oklch(61.6% 0.072 305)"
  mint: "oklch(84.8% 0.109 157)"
typography:
  display:
    fontFamily: "Inter Tight, Inter, system-ui, sans-serif"
    fontSize: "clamp(36px, 6vw, 68px)"
    fontWeight: 300
    lineHeight: 1.05
  headline:
    fontFamily: "Inter Tight, Inter, system-ui, sans-serif"
    fontSize: "clamp(30px, 4.2vw, 46px)"
    fontWeight: 300
    lineHeight: 1.05
  metric:
    fontFamily: "Inter Tight, Inter, system-ui, sans-serif"
    fontSize: "clamp(26px, 3vw, 36px)"
    fontWeight: 300
    lineHeight: 1.1
    fontFeature: "tnum"
  title:
    fontFamily: "Inter Tight, Inter, system-ui, sans-serif"
    fontSize: "19px"
    fontWeight: 600
    lineHeight: 1.3
  body:
    fontFamily: "Inter, system-ui, sans-serif"
    fontSize: "16px"
    fontWeight: 400
    lineHeight: 1.6
  small:
    fontFamily: "Inter, system-ui, sans-serif"
    fontSize: "14px"
    fontWeight: 400
    lineHeight: 1.5
  label:
    fontFamily: "Inter, system-ui, sans-serif"
    fontSize: "13px"
    fontWeight: 500
    lineHeight: 1.3
    letterSpacing: "0.03em"
  eyebrow:
    fontFamily: "Inter, system-ui, sans-serif"
    fontSize: "14px"
    fontWeight: 400
    letterSpacing: "0.06em"
rounded:
  xs: "3px"
  sm: "8px"
  md: "10px"
  lg: "14px"
  pill: "999px"
spacing:
  "1": "4px"
  "2": "8px"
  "3": "12px"
  "4": "16px"
  "5": "24px"
  "6": "32px"
  "7": "48px"
  "8": "64px"
components:
  button:
    backgroundColor: "{colors.plum-control}"
    textColor: "{colors.chalk}"
    rounded: "{rounded.sm}"
    padding: "0 14px"
    height: "44px"
  button-primary:
    backgroundColor: "{colors.signal-rose}"
    textColor: "{colors.plum-night}"
    rounded: "{rounded.sm}"
    padding: "0 14px"
    height: "44px"
  button-pressed:
    backgroundColor: "{colors.plum-pressed}"
    textColor: "{colors.chalk}"
  lab-panel:
    backgroundColor: "{colors.plum-panel}"
    rounded: "{rounded.lg}"
    padding: "clamp(14px, 2vw, 24px)"
  equation:
    backgroundColor: "{colors.plum-panel}"
    rounded: "{rounded.md}"
    padding: "4px 14px"
  readout:
    backgroundColor: "{colors.plum-well}"
    textColor: "{colors.chalk}"
    typography: "{typography.small}"
    rounded: "{rounded.sm}"
    padding: "10px 12px"
  plane:
    backgroundColor: "{colors.plum-well}"
    rounded: "{rounded.md}"
    width: "min(100%, 420px)"
  question-card:
    backgroundColor: "{colors.plum-band}"
    rounded: "{rounded.md}"
    padding: "12px 14px"
  topic-row-open:
    backgroundColor: "{colors.plum-panel}"
    rounded: "{rounded.lg}"
    padding: "18px clamp(14px, 2vw, 24px)"
  progress-panel:
    backgroundColor: "{colors.plum-panel}"
    rounded: "{rounded.lg}"
    padding: "clamp(16px, 2vw, 24px)"
  material-link:
    textColor: "{colors.chalk}"
    typography: "{typography.small}"
    rounded: "{rounded.pill}"
    padding: "0 12px"
    height: "36px"
  chip:
    textColor: "{colors.lilac}"
    typography: "{typography.label}"
    rounded: "{rounded.pill}"
    padding: "0 8px"
---

# Design System: Curso de Deep Learning, Andrés Cardona

## Overview

**Creative North Star: «El pizarrón de noche»**

Es un aula a oscuras con un proyector: el fondo ciruela desaparece, y solo brillan el número que cambia, la recta que se mueve y la fórmula que lo explica. El rosa es la tiza del profesor, el lila la nota al margen y el menta la marca de visto bueno. Todo lo demás es ciruela en distintos tonos, para que la vista vaya directo al dato.

La página se lee de izquierda a derecha: teoría con fórmulas a la izquierda y laboratorio a la derecha. En pantallas angostas el laboratorio queda justo debajo de su teoría. Cada laboratorio aísla una pieza del mecanismo, tiene un control principal y muestra el resultado en números reales. El adorno no tiene lugar: si algo se mueve, es porque cambió un valor.

Se rechaza el estilo de «panel de control SaaS» (tarjetas con sombra, degradados e íconos decorativos) y el de libro de texto escaneado (párrafos largos sin nada que tocar).

**Key Characteristics:**
- Fondo oscuro de tono ciruela, sin negro puro.
- Un solo acento cálido (rosa) para lo activo; lila para lo secundario.
- Titulares ligeros (300) y grandes; datos en cifras tabulares.
- Sin sombras: la profundidad viene del tono.
- Cada fórmula tiene al lado algo que se puede manipular.

## Colors

Una gama ciruela casi monocroma, con un acento rosa, un lila de apoyo y un menta reservado para «correcto».

### Primary
- **Signal Rose** (`oklch(77.5% 0.136 9)`, `--rose`): lo que el estudiante mueve o lo que acaba de cambiar. Botón principal, deslizadores (`accent-color`), anillo de foco, enlaces, la clase 1 en los planos, pesos positivos y errores.

### Secondary
- **Lilac** (`oklch(75.8% 0.071 303)`, `--lav`): rótulos de apoyo, años, chips de tipo («libro», «informe»), la clase 0 (círculo hueco), pesos negativos.
- **Dusk** (`oklch(61.6% 0.072 305)`, `--dusk`): bordes al pasar el ratón, barras inactivas, fantasmas de estados anteriores (la recta antes de actualizarse).

### Tertiary
- **Mint** (`oklch(84.8% 0.109 157)`, `--ok`): solo para «correcto», «converge» o «listo». Nunca decorativo.

### Neutral
- **Plum Night** (`oklch(19.2% 0.035 315)`, `--bg`): fondo de página.
- **Plum Band** (`oklch(21.6% 0.047 309)`, `--bg2`): secciones alternas (`.sec.alt`) y tarjetas de pregunta.
- **Plum Well** (`oklch(21% 0.042 313)`, `--well`): fondos hundidos: planos, lecturas de cálculo y bloques de prueba.
- **Plum Panel** (`oklch(25.1% 0.051 313)`, `--panel`): el panel del laboratorio y las ecuaciones.
- **Plum Control** (`oklch(28.3% 0.055 313)`, `--control`): botones, selects y campos.
- **Plum Row** (`oklch(30.2% 0.063 315)`, `--row`): la fila actual de una tabla.
- **Plum Line** (`oklch(32.7% 0.055 312)`, `--line`): bordes de 1 px y separadores.
- **Plum Pressed** (`oklch(35.5% 0.075 314)`, `--pressed`): botón activo (`aria-pressed=true`).
- **Chalk** (`oklch(100% 0 0)`, `--ink`): texto principal y cifras.
- **Mist** (`oklch(82.1% 0.033 310)`, `--mute`): texto secundario, leyendas y pies de figura.

### Named Rules

**The One Chalk Rule.** Solo una cosa es rosa por laboratorio a la vez: lo que se está moviendo o lo que acaba de cambiar. Si hay dos rosas compitiendo, uno pasa a lila.

**The Sign Rule.** En diagramas de red, el color de una arista dice el signo del peso (rosa positivo, lila negativo) y el grosor dice su magnitud (`|w|`). El signo también se escribe (`+0.8`, `−0.8`), porque el color nunca va solo.

**The Two Classes Rule.** En todo plano, la clase 1 es un disco rosa relleno y la clase 0 es un círculo lila hueco. La forma basta para distinguirlas sin color.

## Typography

**Display Font:** Inter Tight (300, 500, 600), con Inter y system-ui de respaldo. Es estrecha y ligera, buena para titulares grandes en proyector.
**Body Font:** Inter (400, 500, 600). Neutral y legible a 16 px; las cifras usan `font-variant-numeric: tabular-nums`.
**Math:** KaTeX en todas las fórmulas, con `\mathrm{}` para nombres de función.

### Hierarchy
- **Display** (300, clamp(36px, 6vw, 68px), 1.05): solo el `h1` del hero.
- **Headline** (300, clamp(30px, 4.2vw, 46px), 1.05): el `h2` de cada laboratorio; `text-wrap: balance`.
- **Metric** (300, clamp(26px, 3vw, 36px), 1.1, tabular): cifras grandes de lectura rápida (`.kv b`): z, ŷ, pérdida, errores.
- **Title** (600, 19px, 1.3): `h3` dentro de la teoría o del laboratorio.
- **Body** (400, 16px, 1.6, medida de 68ch): párrafos; `text-wrap: pretty`.
- **Small** (400, 14px): leyendas, pies, lecturas de cálculo, líneas de fuente.
- **Label** (500, 13px, 0.03em): chips y rótulos sobre diagramas.
- **Eyebrow** (400, 14px, 0.06em, mayúsculas, lila): la línea sobre el `h1`.

### Named Rules

**The Classroom Scale Rule.** En el modo presentación, toda la escala sube un 25 % (`font-size` raíz × 1.25) y la medida baja a 56ch. Nada de texto por debajo de 16 px en pantalla proyectada.

## Layout

- Contenedor de `clamp(1240px, 84vw, 1680px)`: 1240 px en pantallas comunes y hasta 1680 px en monitores anchos, con margen lateral `max(5vw, 16px)`. Las franjas de sección ocupan todo el ancho de la ventana. Las bandas de sección usan `padding-block: clamp(28px, 4vw, 64px)`.
- **Teoría | laboratorio:** dos columnas `minmax(0,5fr) minmax(0,7fr)` con gap `clamp(24px, 4vw, 56px)`. Por debajo de 980 px pasa a una sola columna, con el laboratorio después de su teoría.
- Dentro del laboratorio: controles en una fila flexible (`gap: 10px`) arriba, la figura en el medio y las lecturas debajo. En pantallas angostas los pares lado a lado (`.two`) se apilan por debajo de 560 px.
- El ritmo de espaciado sigue la escala 4·8·12·16·24·32·48·64.
- Ancho mínimo soportado: 360 px, sin desbordamiento horizontal. Las tablas y fórmulas anchas se desplazan dentro de su caja (`overflow-x: auto`).
- La navegación superior es fija (`sticky`) en escritorio y estática por debajo de 900 px; se desplaza horizontalmente.

### Portada

- Barra del sitio (`.sitio`): la marca a la izquierda y cuatro enlaces a la derecha (Temas, Proyecto, Entrevistas, GitHub). No hay antetítulo sobre el `h1`: el nombre del curso vive en la barra.
- Presentación (`.portada`): dos columnas `7fr | 5fr`, el `h1`, la entrada y las acciones a la izquierda, y el panel de avance a la derecha. Por debajo de 980 px el avance queda debajo.
- Navegación por módulos (`.modulos`): fija arriba en escritorio y estática por debajo de 900 px, con el rango de temas de cada módulo en lila.
- Índice (`.modulo`): una banda por módulo, con el nombre del módulo en una columna `1fr` (fija mientras se recorre el módulo) y la lista de temas en `3fr`. Por debajo de 980 px pasa a una columna.

## Elevation & Depth

Diseño plano con capas de tono. No hay `box-shadow` decorativas. La profundidad se expresa así: banda (`plum-band`) < panel (`plum-panel`) < control (`plum-control`), y lo hundido (planos, lecturas) va en `plum-well`.

**The No Shadow Rule.** Si una superficie necesita destacarse, sube un tono de ciruela o gana un borde de 1 px; nunca una sombra. La única excepción es `box-shadow: inset` para marcar una celda seleccionada en una cuadrícula.

## Shapes

- Radios: 3 px en celdas de cuadrícula, 8 px en controles, 10 px en planos, ecuaciones y tarjetas de pregunta, 14 px en el panel del laboratorio, y 999 px en chips y badges.
- Bordes de 1 px en `plum-line`. El borde se vuelve `dusk` al pasar el ratón y `signal-rose` cuando está activo.
- Nodos de red: círculos. Las aristas son líneas rectas, con un grosor de 1 a 8 px según `|w|`.

## Motion

- **Duraciones:** 120 ms para el estado de un control, 200–300 ms para que una figura pase de un valor al siguiente, y 600–900 ms por etapa en las animaciones narradas (un pulso que recorre el axón, la recta que pasa a fantasma).
- **Curva:** `cubic-bezier(.2,.7,.2,1)` (salida suave) para lo que llega; lineal para lo que recorre un camino.
- **Qué se anima:** solo `transform`, `opacity` y propiedades de SVG (atributos o `stroke-dashoffset`). Nunca el layout.
- **Movimiento con causa:** cada animación muestra un cálculo (un pulso, un paso de entrenamiento, un pliegue del espacio). Nada se mueve en bucle sin que el estudiante lo pida, y todo lo que se reproduce tiene pausa.
- **Reducido:** con `prefers-reduced-motion: reduce`, las transiciones se anulan y las animaciones narradas pasan a paso a paso, con un botón «Siguiente».

### Movimiento con el scroll

El scroll cinematográfico acompaña la lectura; nunca la conduce. La rueda, el teclado y el dedo mueven la página a su velocidad normal, sin pasos forzados ni secciones que retengan el scroll. Solo se anima lo que entra o sale de la pantalla.

- **Dónde:** solo en las partes narrativas. En el tema 0: la línea de tiempo, el año y el título de cada época, «Promesa y realidad» (las dos columnas) y «Después del XOR». En el portal: el título, la cabecera de cada módulo y las filas de tema. **Nunca dentro de un laboratorio**: lo que se manipula se queda quieto, y tampoco se mueven la autoevaluación, la pista ni las referencias.
- **Coreografía:** una época entra así: el título sube 24 px desde transparente y el año llega desde la izquierda, un poco después. En la línea de tiempo, los dos carriles se trazan de 1940 a hoy y los hitos aparecen en orden cronológico, y las tarjetas del carrusel llegan desde la derecha al desplazarlo. En «Promesa y realidad», «Lo que se anunció» llega primero y «Lo que podía hacer» después. En «Después del XOR», una línea rosa cruza cada hito y se apaga (así sigue habiendo una sola cosa rosa a la vez). El título de la portada se adelanta y se apaga al salir por arriba; el párrafo de entrada se queda.
- **Ritmo:** cada entrada termina cuando el elemento acaba de entrar en pantalla (rango `entry`), con la curva de salida suave del curso. Lo que ya está a la vista al cargar la página se ve completo, sin animación de carga.
- **Barra de progreso:** riel fijo de 3 px arriba de la página en el portal y en cada tema (`.progreso` y `assets/progreso.js`). El relleno rosa avanza con el scroll y el riel está partido en tramos, uno por parte (épocas en el tema 0, módulos en el portal, secciones en el tema 5), como los capítulos de un video.
- **Técnica:** CSS nativo, `animation-timeline: scroll()` para la barra y `view()` para las entradas, sin bibliotecas. Todo va dentro de `@supports` (con `animation-range`), así que sin soporte la página se ve completa y estática y la barra no aparece. Solo se animan `transform` y `opacity`; nada mueve el layout (CLS) ni escucha el scroll desde JavaScript (INP).
- **Apagado:** con `prefers-reduced-motion: reduce` todo queda estático y sin barra. En el modo presentación se apaga todo el scroll cinematográfico, y se avanza por secciones con las flechas, como siempre.

## Components

### Botones
Bloques sobrios que no compiten con la figura.
- Por defecto: fondo `plum-control`, borde de 1 px `plum-line`, radio 8 px, alto mínimo de 44 px, 16 px de texto.
- Principal (`.pri`): fondo `signal-rose` con texto `plum-night` y peso 600. Hay uno por laboratorio como máximo (el paso principal).
- Conmutador (`aria-pressed`): activo con fondo `plum-pressed` y borde rosa.
- Pasar el ratón: el borde pasa a `dusk`. Foco: contorno rosa de 2 px con desplazamiento de 2 px. Desactivado: opacidad 0.45 y cursor `not-allowed`.

### Deslizadores
Nativos (`input type=range`) con `accent-color: signal-rose` y ancho completo. Van siempre dentro de un `label` con el nombre del parámetro y el valor actual en cifras tabulares (`w₁ = 0.80`). Las flechas mueven un paso y AvPág/RePág diez.

### Planos 2D
Un cuadrado (`aspect-ratio: 1`, máximo 420 px) en `plum-well` con radio 10 px. Lleva una cuadrícula tenue en `plum-line`, los ejes en `dusk` y la región positiva con un tinte rosa al 18 %. Los puntos siguen la regla de las dos clases. Los manejadores que se arrastran son focusables y se mueven con las flechas. Lo anterior queda como «fantasma» en `dusk` discontinuo.

### Diagramas de red
SVG con nodos circulares: entradas en `plum-control` con borde `plum-line`, y la neurona con borde rosa. Las aristas siguen la regla del signo. Sobre cada arista va escrito el producto `wᵢ·xᵢ` en 13 px. Cada parte es focusable: al pasar el ratón o el foco se resalta en rosa y su explicación aparece en una caja de lectura fija junto al diagrama, no en un tooltip flotante.

### Tablas de verdad y registros
`table.tt`: cifras tabulares centradas, bordes inferiores en `plum-line`, encabezados en `mist` a 14 px. La fila actual va en `plum-row`. Lo correcto se marca en menta y lo incorrecto en rosa, con un signo (✓ o ✗) además del color.

### Lecturas de cálculo
`.calc`: caja `plum-well` con 14–15 px de cifras tabulares donde se escribe la cuenta con números reales (`z = 0.8·1 + (−0.5)·0 + 0.2 = 1.0`). Si se actualiza en vivo, la caja lleva `aria-live="polite"`.

### Tarjetas de pregunta
`details.check`: borde de 1 px, fondo `plum-band` y radio 10 px. El `summary` lleva la pregunta y el rótulo «Pregunta para la clase» en lila a 13 px. La respuesta va en `mist`. Las preguntas de autoevaluación con opciones usan botones de opción nativos, y la retroalimentación aparece en la misma tarjeta (menta si es correcta, rosa con la explicación si no lo es).

### Chips y líneas de fuente
`.kind`: píldora con borde de 1 px y texto lila a 12–13 px para «libro», «informe», «tesis» y «anuncio». `.src`: línea en `mist` a 14 px bajo el `h2`, con los enlaces a los papers.

### Estado de un tema
`.estado`: texto de 13 px precedido por una forma de 10 px. **Listo**: círculo menta relleno. **Simulador listo**: círculo menta lleno a la mitad. **En construcción**: círculo discontinuo en `dusk` y texto en `mist`. La forma basta para leer el estado sin color, y el texto siempre acompaña. Es el mismo vocabulario que usan los README.

### Avance del curso
`.avance`: panel `plum-panel` con la cifra «N de 17» (escala Metric) y un mapa de 17 casillas agrupadas por módulo, con los rangos de temas debajo. Las casillas siguen las formas del estado: rellena (listo), mitad inferior rellena (simulador listo) y borde discontinuo (en construcción). Es una imagen con `aria-label` que dice las tres cuentas; la leyenda debajo las repite en texto.

### Fila de tema
`.tema`: número del tema en Inter Tight 300 a 28 px, título, estado a la derecha y, debajo, la descripción y la línea «Simulador.». Un tema en construcción es una fila abierta, sin fondo, separada por un borde de 1 px, con el título en `mist` y sin enlace: dice qué vendrá sin prometer una página vacía. Un tema con simulador (`.tema.abierto`) sube a `plum-panel` con radio 14 px, su número pasa a rosa, el título enlaza al simulador y debajo van sus materiales.

### Materiales
`.materiales`: píldoras de 36 px de alto con borde `plum-line` que enlazan a lo que existe del tema: Simulador (borde rosa, el principal), Guía del tema, Desde cero, Pista, Ejercicios y Preguntas. Solo se listan los materiales que ya están en el repositorio.

### Navegación de un tema
`nav.top`: barra fija en escritorio (estática por debajo de 900 px) con «← Curso» primero y un enlace por laboratorio. El pie del tema (`.pie-tema`) lleva dos enlaces grandes, «Tema anterior» y «Tema siguiente», con el título de cada uno.

## Sistema compartido

`assets/tema.css` contiene todo lo anterior, ordenado en capas (`@layer tokens, base, componentes, portal`). Los estilos que escribe cada tema en su propio `<style>` van sin capa y por eso siempre ganan: un tema ajusta una pieza sin tocar el archivo compartido. Un tema nuevo empieza copiando `assets/plantilla-tema.html`, que ya trae la navegación, la banda de inicio, un laboratorio de ejemplo con teoría, ecuación, controles, plano, lecturas y pregunta, las referencias y el pie con anterior y siguiente. Los colores se usan siempre por su variable (`--panel`, `--well`, `--control`…), nunca en hex escrito a mano.

## Vistas 3D

Three.js entra solo donde la tercera dimensión enseña algo que el plano no muestra: una superficie de salida, un cuenco de error, un punto levantado por una característica nueva, el volumen de una convolución. Si el 3D solo decora, no va. La lista por tema está en el README raíz, «Vistas 3D por tema».

**Carga**
- Three.js con versión fija (hoy 0.187.0), como módulo ES desde jsDelivr con un `importmap` en el `<head>` de la página. El mapa apunta `three` a `build/three.module.min.js`, `three/addons/` a `examples/jsm/` y redirige `build/three.core.js` a `three.core.min.js`, para no bajar la versión sin minificar. Subir de versión es un cambio explícito en el importmap de cada tema.
- `assets/vista3d.js` no importa Three.js al cargar: lo pide cuando la vista o su sección queda a 400 px de la pantalla.

**Alternativa 2D**
- Cada vista 3D tiene su versión 2D en el mismo laboratorio, con un selector (`.v3d-sel`) para pasar de una a otra.
- Cada vista 3D lleva un texto (`.v3d-desc`, enlazado con `aria-describedby`) que dice con números lo que muestra y se actualiza con el estado.
- Sin WebGL, el selector no aparece y se ve la 2D. Si Three.js no carga, la página vuelve al 2D y lo dice en una línea.

**Controles**
- Ratón: arrastrar gira y la rueda acerca. Táctil: un dedo gira y el pellizco acerca. Teclado, con el foco en la vista: flechas giran (Mayús, paso fino), + y − (o AvPág y RePág) acercan, R o Inicio reinician. Debajo, un botón «Reiniciar vista» y una línea con estas instrucciones.
- Sin desplazamiento lateral (pan) y con el ángulo vertical limitado, para que la figura no se pierda.
- Nada gira solo: no hay rotación automática ni inercia, y el reinicio es instantáneo. Con `prefers-reduced-motion`, la cámara queda fija salvo que el estudiante la mueva, y las animaciones de datos (levantar, plegar) saltan al final.

**Color y forma**
- La paleta es la de los planos 2D: clase 1 en disco rosa, clase 0 en anillo lila (también en 3D, como sprites que siempre miran a la cámara); superficies con el mismo mapa de color que su versión 2D; fondo `plum-well`; piso con cuadrícula en `plum-line`; ejes en `dusk`; fronteras y planos separadores en blanco.
- Sin luces ni sombras: materiales planos (`MeshBasicMaterial`) con una malla tenue encima, que da la profundidad. Es la regla sin sombras llevada al 3D.
- Los rótulos son texto en sprites de al menos 13 px en pantalla; en lienzos angostos crecen hasta 1.45 veces.

**Rendimiento**
- Un solo `WebGLRenderer` por página. Solo está activa la vista más visible; las demás guardan una copia fija de su último cuadro.
- Render bajo demanda: se dibuja cuando cambian la cámara o los datos. No hay bucle, así que fuera de pantalla no se gasta nada.
- Densidad de píxeles limitada a 2 y lienzo cuadrado de hasta 420 px, que a 360 px de ancho ocupa el ancho de la columna.

## Do's and Don'ts

### Do:
- **Do** poner el control principal de cada laboratorio arriba y su efecto a la vista sin desplazarse en 1280×800.
- **Do** escribir la cuenta con números reales junto a cada resultado.
- **Do** usar `signal-rose` solo para lo activo o lo que acaba de cambiar.
- **Do** dar a todo lo arrastrable una alternativa con teclado (flechas) y un nombre accesible.
- **Do** respetar `prefers-reduced-motion` con un modo paso a paso.
- **Do** citar el paper original junto a la fórmula que sale de él (`.src`).
- **Do** acompañar cada vista 3D con su versión 2D y un texto que diga lo que muestra.

### Don't:
- **Don't** usar sombras, degradados decorativos, glassmorphism ni íconos de adorno.
- **Don't** usar negro puro (#000) ni blanco como fondo.
- **Don't** comunicar con color solo: el signo, la clase y el acierto también llevan forma o texto.
- **Don't** usar tooltips flotantes para la explicación principal; va en una caja fija y visible.
- **Don't** animar en bucle ni reproducir solo al cargar la página.
- **Don't** usar texto de menos de 13 px ni objetivos táctiles de menos de 44 px.
- **Don't** usar 3D para decorar, ni hacer girar una escena sola.
- **Don't** retener ni dosificar el scroll, ni animar con el scroll nada que esté dentro de un laboratorio.
