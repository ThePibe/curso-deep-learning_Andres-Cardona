# Curso de Deep Learning con simuladores interactivos

**Andrés Cardona** · Curso de maestría en español · [Ver el sitio publicado](https://thepibe.github.io/curso-deep-learning_Andres-Cardona/)

Un curso de deep learning en 17 temas: uno de historia y 16 técnicos. Cada tema trae un **simulador** que se abre en el navegador, una **implementación desde cero** en NumPy con pruebas, un **notebook en PyTorch** con un caso aplicado y **preguntas tipo entrevista** con respuesta modelo.

Está pensado para clase: 17 sesiones (semana 0 a 16), adaptables a 8 semanas intensivas, con un proyecto integrador en tres fases.

## Temas

| Sem. | Módulo | Tema | Estado |
| --- | --- | --- | --- |
| 0 | Historia | [Historia de la IA y del deep learning](temas/00-historia/) | 🧪 Simulador listo |
| 1 | Fundamentos | [Perceptrón multicapa (MLP)](temas/01-mlp/) | 🚧 En construcción |
| 2 | Fundamentos | [Pérdidas y descenso de gradiente](temas/02-optimizacion/) | 🚧 En construcción |
| 3 | Fundamentos | [Retropropagación y diferenciación automática](temas/03-retropropagacion/) | 🚧 En construcción |
| 4 | Fundamentos | [Entrenar bien](temas/04-entrenamiento/) | 🚧 En construcción |
| 5 | Visión | [Redes convolucionales](temas/05-cnn/) | ✅ Listo |
| 6 | Visión | [Arquitecturas modernas y transfer learning](temas/06-arquitecturas/) | 🚧 En construcción |
| 7 | Visión | [Detección y segmentación](temas/07-deteccion-segmentacion/) | 🚧 En construcción |
| 8 | Visión | [Interpretabilidad, robustez y calibración](temas/08-interpretabilidad/) | 🚧 En construcción |
| 9 | Secuencias y atención | [RNN, LSTM y GRU](temas/09-rnn/) | 🚧 En construcción |
| 10 | Secuencias y atención | [Tokenización y embeddings](temas/10-tokenizacion/) | 🚧 En construcción |
| 11 | Secuencias y atención | [Atención y Transformer](temas/11-transformer/) | 🚧 En construcción |
| 12 | Secuencias y atención | [Modelos de lenguaje y ViT](temas/12-llm-vit/) | 🚧 En construcción |
| 13 | Generativos y autosupervisado | [Autoencoders y VAE](temas/13-autoencoders-vae/) | 🚧 En construcción |
| 14 | Generativos y autosupervisado | [GAN y difusión](temas/14-gan-difusion/) | 🚧 En construcción |
| 15 | Generativos y autosupervisado | [Aprendizaje autosupervisado y modelos fundacionales](temas/15-autosupervisado/) | 🚧 En construcción |
| 16 | Producción | [Del notebook a producción](temas/16-produccion/) | 🚧 En construcción |

Cada tema técnico (1 a 16) incluye un caso aplicado de **salud** y otro de **industria** (finanzas, retail, manufactura, agro, energía, telecomunicaciones o atención al cliente).

## Qué trae cada tema

Todas las carpetas de `temas/` siguen la misma plantilla:

| Pieza | Archivo | Contenido |
| --- | --- | --- |
| Simulador | `index.html` | Página interactiva sin compilación: teoría con fórmulas (KaTeX) y laboratorio en vivo |
| Notebook | `notebook.ipynb` | Uno de los dos casos aplicados resuelto en PyTorch con datos públicos |
| Desde cero | `desde_cero.py` | La pieza central en NumPy, sin autograd, verificada contra PyTorch y con diferencias finitas |
| Pista de arquitectura | `pista/paso_NN.py` | La arquitectura construida paso a paso (fácil, media, difícil), cada paso con tres pruebas |
| Ejercicios | `ejercicios.md` | Cálculo a mano, código y análisis de resultados |
| Reto de depuración | `reto_depuracion.ipynb` | Un notebook con un error sembrado para diagnosticar |
| Preguntas | `preguntas.md` | 10 a 15 preguntas tipo entrevista con respuesta modelo |
| Vista 3D (opcional) | Dentro de `index.html`, con `assets/vista3d.js` | Solo donde la tercera dimensión enseña algo que el plano no muestra. Siempre con su alternativa 2D; reglas en [DESIGN.md](DESIGN.md#vistas-3d) y decisiones en «Vistas 3D por tema» |
| Barra de progreso | Dentro de `index.html`, con `assets/progreso.js` | Riel arriba de la página, partido en un tramo por sección. Las reglas del movimiento con el scroll están en [DESIGN.md](DESIGN.md#movimiento-con-el-scroll) |
| Referencias | `README.md` e `index.html` | Los papers originales del tema, con autores, año, título, revista o congreso y enlace verificado (DOI, arXiv o página oficial). Cada uno se cita también junto a la fórmula o sección que sale de él |

Un tema pasa a **Listo** cuando sus pruebas pasan en la integración continua, el simulador se verificó contra el notebook, funciona a 400 px de ancho sin errores en consola, tiene sus dos casos aplicados y su sección «Referencias» (`tests/test_referencias.py` lo comprueba).

Para escribir o revisar los textos de un tema, sigue la [guía de voz y estilo](docs/guia-de-voz.md).

## Vistas 3D por tema

Three.js está permitido, además de KaTeX, solo donde el 3D enseñe algo que el 2D no muestra. Esta tabla registra qué se decidió para cada tema; las reglas técnicas están en [DESIGN.md](DESIGN.md#vistas-3d).

| Tema | Vista 3D | Qué aclara | Decisión |
| --- | --- | --- | --- |
| 0 · Anatomía | Superficie de salida y = f(w·x + b) sobre (x₁, x₂) | La frontera es la curva de nivel de una superficie; escalar w vuelve más empinada la rampa sin mover la recta | ✅ Hecha |
| 0 · ADALINE | Cuenco del error cuadrático sobre (w₁, w₂), con el camino de la regla delta | Convexidad: un solo fondo, al que se llega desde cualquier inicio | ✅ Hecha |
| 0 · XOR | Los cuatro puntos levantados a (x₁, x₂, x₁·x₂) con un plano separador | Una característica nueva vuelve lineal el problema; en las esquinas es la h₂ del pliegue | ✅ Hecha |
| 0 · Perceptrón | Espacio aumentado (x₁, x₂, 1) con la frontera por el origen | Por qué el sesgo es un peso más en la cota de Novikoff | No por ahora |
| 0 · Resto | Neurona biológica, McCulloch y Pitts, Hebb, compuertas, línea de tiempo, datos y cómputo | Solo decoraría | No |
| 5 · Convolución | Volumen H×W×C (con los canales RGB de la entrada), filtro k×k×Cᵢₙ y pila de mapas de salida | El filtro tiene la profundidad completa: parámetros = k·k·Cᵢₙ·Cₒᵤₜ | ⏭️ Siguiente PR |
| 5 · Campo receptivo | Pirámide de capas | La tira 2D ya lo muestra | No: queda en 2D |
| 5 · Resto | Activación, pooling, retropropagación, entrenamiento, red viva | Bloques 3D serían decoración | No |
| 1 · MLP | Capa oculta de 3 neuronas: los datos en el espacio oculto, separados por un plano | Una capa oculta transforma el espacio hasta que el problema es lineal | ✅ En el plan del tema |
| 2 · Optimización | Paisaje de pérdida con punto de silla y valle estrecho, junto a las curvas de nivel | Puntos de silla; por qué el momento cruza los valles | ✅ En el plan del tema |
| 15 · Autosupervisado | Embeddings normalizados sobre la esfera S² | Alineamiento y uniformidad viven en la esfera | ✅ En el plan del tema |
| 4 · Entrenar bien | Mínimo agudo frente a mínimo plano | Generalización (afirmación discutida) | Se decide al construir el tema |
| 6 · Arquitecturas | Paisaje de pérdida con y sin conexiones residuales | Por qué entrenan mejor las redes con atajos | Se decide al construir el tema |
| 8 · Interpretabilidad | Dirección del ataque FGSM sobre la superficie de decisión | Por qué un paso pequeño cruza la frontera | Se decide al construir el tema |
| 9 · RNN | Trayectoria de un estado oculto de 3 dimensiones | Memoria como atractor | Se decide al construir el tema |
| 10 · Embeddings | Proyección a 3D | Rara vez se lee mejor que una buena proyección 2D | Se decide al construir el tema |
| 3, 7, 11, 12, 13, 14, 16 | — | Grafos, matrices, cajas, latentes 2D y tablas se leen mejor en 2D | No |

## Estructura del repositorio

```
├── index.html            portal del curso (GitHub Pages)
├── assets/               estilo compartido y vistas 3D (vista3d.js)
├── temas/                00-historia … 16-produccion
├── proyecto/             proyecto integrador en 3 fases
├── docs/                 guía de voz y estilo
├── entrevistas/          guía de estudio, diseño de sistemas, clase muestra
├── tests/                pytest sobre las implementaciones desde cero
└── .github/workflows/    pruebas y despliegue a Pages
```

## Uso local

Los simuladores no necesitan instalación: abre cualquier `index.html` en el navegador, o sirve la carpeta:

```sh
python -m http.server 8000
# luego abre http://localhost:8000
```

Para correr las pruebas de las implementaciones desde cero:

```sh
pip install -r requirements.txt
pytest
```

## Publicación

Cada push a `main` corre las pruebas y, si pasan, publica el sitio en GitHub Pages: un gradiente mal calculado bloquea la publicación.

## Referentes

Deep Learning USTA (Maestría en Ciencia de Datos), Stanford CS231n, *Dive into Deep Learning*, UvA Deep Learning notebooks, *Neural Networks: Zero to Hero* de Andrej Karpathy, *Understanding Deep Learning* de Simon Prince y la práctica por pasos de [TensorTonic](https://www.tensortonic.com/research).

## Licencia

Código bajo [MIT](LICENSE). Textos, figuras y simuladores como material didáctico bajo [CC BY 4.0](LICENSE-contenido).
