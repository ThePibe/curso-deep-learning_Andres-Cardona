# Tema 2: Pérdidas y descenso de gradiente

**Módulo:** Fundamentos · **Semana:** 2 · **Estado:** 🚧 En construcción

MSE, entropía cruzada, SGD, momento, RMSProp, Adam y tasa de aprendizaje.

## Simulador

Paisaje de pérdida 2D con la trayectoria de cada optimizador.

**Vista 3D.** El mismo paisaje como superficie, con un punto de silla y un valle estrecho, junto a sus curvas de nivel: dónde se frena el descenso y por qué el momento cruza los valles. Con su alternativa 2D y las reglas de [DESIGN.md](../../DESIGN.md#vistas-3d).

## Desde cero

Softmax con entropía cruzada estable; SGD, momento y Adam.

## Casos aplicados

| | Caso |
| --- | --- |
| Salud | Enfermedad poco frecuente: pérdida ponderada y focal frente a clases desbalanceadas. |
| Industria | Fraude con tarjeta de crédito, con menos del 0,2 % de transacciones fraudulentas (Credit Card Fraud Detection). |

## Práctica en TensorTonic

Funciones de pérdida; optimización («Adam Optimizer Step»).

## Piezas del tema

- [ ] Simulador (`index.html`)
- [ ] Notebook PyTorch (`notebook.ipynb`)
- [ ] Desde cero (`desde_cero.py`)
- [ ] Pista de arquitectura (`pista/`)
- [ ] Ejercicios (`ejercicios.md`)
- [ ] Reto de depuración (`reto_depuracion.ipynb`)
- [ ] Preguntas de entrevista (`preguntas.md`)
