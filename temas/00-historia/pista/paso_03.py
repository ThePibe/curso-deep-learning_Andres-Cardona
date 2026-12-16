"""Paso 3 de 4 · Regla del perceptrón · Dificultad: media

Enunciado
---------
Implementa una actualización de la regla de Rosenblatt sobre un ejemplo
(x, y), con y en {0, 1}:

    ŷ = [w·x + b > 0]
    w ← w + η (y − ŷ) x
    b ← b + η (y − ŷ)

Si el ejemplo está bien clasificado, nada cambia.

Firma
-----
    perceptron_paso(w, b, x, y, eta) -> (w_nuevo, b_nuevo, error)

- ``error`` es y − ŷ, un entero en {−1, 0, 1}.
- No modifiques ``w`` en su lugar: devuelve un array nuevo.

Restricciones
-------------
- Solo NumPy.
- Con este paso, entrenar en AND u OR (pesos en cero, η = 0.2, ejemplos en
  orden (0,0), (0,1), (1,0), (1,1)) converge; en XOR no converge nunca.
  Es el cierre de la pista: compruébalo con ``entrenar_perceptron`` de
  ``desde_cero.py`` o con el laboratorio 6 del simulador.

Ejemplos
--------
1. w = [0, 0], b = 0, x = [1, 1], y = 1, η = 0.2 → ([0.2, 0.2], 0.2, 1).
   z = 0 da ŷ = 0; el error es +1 y la recta se mueve hacia x.
2. w = [0.2, 0.2], b = 0.2, x = [0, 0], y = 0, η = 0.2 → ([0.2, 0.2], 0.0, -1).
   x = 0 solo cambia el sesgo.
3. w = [1, 1], b = -1.5, x = [1, 1], y = 1, η = 0.5 → ([1, 1], -1.5, 0).

Pistas
------
1. Calcula primero ŷ con la función del paso 2.
2. El error es la diferencia de dos enteros; conviértelos con ``int``.
3. ``w + eta * error * x`` ya devuelve un array nuevo.
"""
import numpy as np

try:
    from _comun import verificar
except ImportError:
    from ._comun import verificar  # type: ignore


def perceptron_paso(w, b, x, y, eta):
    raise NotImplementedError("Escribe aquí tu solución")


CASOS = [
    {"entrada": {"w": np.zeros(2), "b": 0.0, "x": np.array([1.0, 1.0]), "y": 1, "eta": 0.2}, "salida": (np.array([0.2, 0.2]), 0.2, 1)},
    {"entrada": {"w": np.array([0.2, 0.2]), "b": 0.2, "x": np.array([0.0, 0.0]), "y": 0, "eta": 0.2}, "salida": (np.array([0.2, 0.2]), 0.0, -1)},
    {"entrada": {"w": np.array([1.0, 1.0]), "b": -1.5, "x": np.array([1.0, 1.0]), "y": 1, "eta": 0.5}, "salida": (np.array([1.0, 1.0]), -1.5, 0)},
]

if __name__ == "__main__":
    verificar(perceptron_paso, CASOS)
