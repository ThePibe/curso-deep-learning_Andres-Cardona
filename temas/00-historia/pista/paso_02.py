"""Paso 2 de 4 · Suma ponderada y escalón · Dificultad: fácil

Enunciado
---------
Implementa la neurona de Rosenblatt (1958): suma ponderada de entradas
reales más un sesgo, seguida de un escalón.

    z = w·x + b,     y = [z > 0]

La convención del curso es que z = 0 da 0.

Firma
-----
    neurona(X, w, b) -> np.ndarray

- ``X``: forma (m, n) o (n,). ``w``: forma (n,). ``b``: escalar.
- Devuelve enteros 0 o 1, de forma (m,) o ().

Restricciones
-------------
- Un solo producto matricial; nada de bucles.
- Debe aceptar entradas reales, no solo binarias.

Ejemplos
--------
1. OR: X = las cuatro filas de dos bits, w = [1, 1], b = -0.5 → [0, 1, 1, 1].
   La fila (0, 0) da z = -0.5, que no supera 0; las demás dan z ≥ 0.5.
2. NAND: misma X, w = [-1, -1], b = 1.5 → [1, 1, 1, 0].
3. Frontera exacta: X = [[1, 1]], w = [1, 1], b = -2 → [0], porque z = 0.

Pistas
------
1. ``X @ w`` funciona igual para una fila que para un lote.
2. El escalón es una comparación booleana convertida a entero.
3. Revisa el ejemplo 3: ``>=`` y ``>`` dan respuestas distintas en la frontera.
"""
import numpy as np

try:
    from _comun import verificar
except ImportError:
    from ._comun import verificar  # type: ignore


def neurona(X, w, b):
    raise NotImplementedError("Escribe aquí tu solución")


_LOTE = np.array([[0, 0], [0, 1], [1, 0], [1, 1]], dtype=float)

CASOS = [
    {"entrada": {"X": _LOTE, "w": np.array([1.0, 1.0]), "b": -0.5}, "salida": np.array([0, 1, 1, 1])},
    {"entrada": {"X": _LOTE, "w": np.array([-1.0, -1.0]), "b": 1.5}, "salida": np.array([1, 1, 1, 0])},
    {"entrada": {"X": np.array([[1.0, 1.0], [0.3, -2.0]]), "w": np.array([1.0, 1.0]), "b": -2.0}, "salida": np.array([0, 0])},
]

if __name__ == "__main__":
    verificar(neurona, CASOS)
