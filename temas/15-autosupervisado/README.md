# Tema 15: Aprendizaje autosupervisado y modelos fundacionales

**Módulo:** Generativos y autosupervisado · **Semana:** 15 · **Estado:** 🚧 En construcción

SimCLR, DINO y MAE.

## Simulador

Pares positivos y negativos con InfoNCE y temperatura.

**Vista 3D.** Embeddings normalizados sobre la esfera S²: los pares positivos se acercan (alineamiento) y el conjunto se reparte por la esfera (uniformidad), como en Wang e Isola (2020). Con su alternativa 2D y las reglas de [DESIGN.md](../../DESIGN.md#vistas-3d).

## Desde cero

Pérdida InfoNCE.

## Casos aplicados

| | Caso |
| --- | --- |
| Salud | Modelos fundacionales de patología preentrenados con millones de parches sin etiqueta. |
| Industria | Preentrenamiento con imágenes satelitales o de cámaras de planta sin etiquetar. |

## Práctica en TensorTonic

— (el simulador y el notebook cubren el tema).

## Piezas del tema

- [ ] Simulador (`index.html`)
- [ ] Notebook PyTorch (`notebook.ipynb`)
- [ ] Desde cero (`desde_cero.py`)
- [ ] Pista de arquitectura (`pista/`)
- [ ] Ejercicios (`ejercicios.md`)
- [ ] Reto de depuración (`reto_depuracion.ipynb`)
- [ ] Preguntas de entrevista (`preguntas.md`)
