# Product

<!-- impeccable:product-schema 1 -->

## Platform

web

## Users

- **Estudiantes de posgrado** de una maestría, que estudian Deep Learning en español. Llegan con cálculo, álgebra lineal y algo de Python. Usan el curso en el portátil, en casa o en el laboratorio, y a veces en el teléfono para repasar. Su tarea: entender cada mecanismo manipulándolo, antes de verlo en código.
- **El profesor (Andrés Cardona)**, en dos escenas: dando clase con el simulador proyectado, y dando una clase muestra en una entrevista. Su tarea: avanzar laboratorio por laboratorio, mover un control y que toda la sala vea qué cambió.

## Product Purpose

Un curso de Deep Learning de maestría, en español, publicado con GitHub Pages. Tiene 17 temas (0 a 16). Cada tema enseña un mecanismo con un simulador interactivo y lo respalda con código desde cero en NumPy, una pista de arquitectura con pruebas, ejercicios, preguntas de entrevista y referencias a los papers originales.

El éxito es que el estudiante pueda explicar qué hace cada parte de un mecanismo y predecir qué pasa al cambiarla, porque ya la movió con sus manos.

## Positioning

Cada fórmula tiene al lado un laboratorio que la ejecuta con números reales. El simulador calcula lo mismo que `desde_cero.py`, y unas pruebas lo verifican. Teoría y práctica no se separan en dos páginas.

## Operating Context

- Navegador de escritorio (clase y estudio) y teléfono de 360 px o más (repaso).
- Proyector en el aula: letra grande, alto contraste y avance con el teclado.
- Uso sin conexión a un servidor propio: páginas estáticas en GitHub Pages.
- Se acompaña de notebooks en PyTorch, `desde_cero.py`, `pista/paso_NN.py` y `pytest`.

## Capabilities and Constraints

- HTML, CSS y JS sin framework ni compilación. Las dependencias externas son KaTeX, servida desde cdnjs, y Three.js con versión fija desde jsDelivr, solo en las vistas 3D que enseñan algo que el 2D no muestra (ver DESIGN.md, «Vistas 3D»). Las fuentes vienen de Google Fonts.
- Idioma: español, con el término en inglés la primera vez que aparece.
- Cada tema: `index.html` (simulador), `notebook.ipynb`, `desde_cero.py`, `pista/`, `ejercicios.md`, `reto_depuracion.ipynb`, `preguntas.md` y la sección «Referencias».
- Compatibilidad: Baseline Widely Available, con `@supports` para lo más nuevo.
- Un tema pasa a «Listo» cuando sus pruebas pasan en CI, el simulador se verificó contra el notebook, funciona a 400 px sin errores en consola, tiene sus dos casos aplicados y sus referencias.

## Brand Commitments

- Nombre: «Curso de Deep Learning, Andrés Cardona».
- Voz: directa, de profesor que explica en clase. Frases cortas. Nada de lenguaje de marketing.

## Evidence on Hand

- Simuladores terminados: `temas/05-cnn/` (referencia visual) y `temas/00-historia/`.
- Datos: todos los ejemplos son sintéticos o públicos y van descritos en cada tema. No se inventan cifras de rendimiento ni resultados de estudios.
- Referencias: solo enlaces verificados (DOI, arXiv o página oficial). `tests/test_referencias.py` lo comprueba.

## Product Principles

1. **Manipular antes que leer.** Cada idea se toca: un control, un clic o un paso.
2. **Los números son reales.** Lo que muestra la página es lo que calcula el código, y se puede verificar a mano.
3. **Una parte a la vez.** Cada laboratorio aísla una pieza y deja claro qué cambió y por qué.
4. **Sirve en el aula.** Todo se puede proyectar y manejar con el teclado.
5. **Con fuentes.** Cada idea cita el trabajo original que la propuso.

## Accessibility & Inclusion

- WCAG 2.2 AA: contraste, foco visible y objetivos táctiles de 44 px.
- Todo laboratorio se maneja con teclado. Lo que se arrastra también se mueve con las flechas.
- `prefers-reduced-motion`: las animaciones pasan a cambios instantáneos o a paso a paso.
- Lo que dice el color se dice también con forma, texto o signo (por ejemplo, el signo de un peso).
