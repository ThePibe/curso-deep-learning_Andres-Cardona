"""Paso 4 de 4 · XOR con dos capas a mano · Dificultad: media

Enunciado
---------
Implementa una red 2-2-1 con escalón en todas las neuronas y elige sus
pesos para que calcule XOR como AND(OR, NAND):

    h = [W1 x + b1 > 0]        (h₁ = OR, h₂ = NAND)
    y = [w2·h + b2 > 0]        (y = AND(h₁, h₂))

Firma
-----
    xor_dos_capas(X, W1, b1, w2, b2) -> np.ndarray

- ``X``: forma (m, 2). ``W1``: (2, 2), una fila por neurona oculta.
  ``b1``: (2,). ``w2``: (2,). ``b2``: escalar.
- Devuelve enteros 0 o 1, de forma (m,).
- Además, completa ``PESOS_XOR`` con un diccionario {W1, b1, w2, b2} que
  haga que la red calcule XOR.

Restricciones
-------------
- Reutiliza la neurona del paso 2; nada de ``if`` sobre los valores de x.

Ejemplos
--------
1. Con PESOS_XOR, X = las cuatro filas de dos bits → [0, 1, 1, 0].
   La capa oculta da h = (0,1), (1,1), (1,1), (1,0): en ese espacio, una
   recta separa (1,1) de los otros dos puntos.
2. W1 = [[1,1],[1,1]], b1 = [-0.5,-1.5], w2 = [1,-1], b2 = -0.5 → también XOR
   (OR menos AND).
3. Todos los pesos y sesgos en cero → [0, 0, 0, 0].

Pistas
------
1. OR: pesos (1, 1), sesgo −0.5. NAND es OR de las negaciones.
2. AND de dos bits: pesos (1, 1), sesgo −1.5.
3. Escribe primero la tabla de verdad de h₁ y h₂; después la salida.
"""
import numpy as np

try:
    from _comun import verificar
except ImportError:
    from ._comun import verificar  # type: ignore

PESOS_XOR = {"W1": None, "b1": None, "w2": None, "b2": None}


def xor_dos_capas(X, W1, b1, w2, b2):
    raise NotImplementedError("Escribe aquí tu solución")


_LOTE = np.array([[0, 0], [0, 1], [1, 0], [1, 1]], dtype=float)

CASOS = [
    {"entrada": {"X": _LOTE, "W1": np.array([[1.0, 1.0], [-1.0, -1.0]]), "b1": np.array([-0.5, 1.5]), "w2": np.array([1.0, 1.0]), "b2": -1.5}, "salida": np.array([0, 1, 1, 0])},
    {"entrada": {"X": _LOTE, "W1": np.array([[1.0, 1.0], [1.0, 1.0]]), "b1": np.array([-0.5, -1.5]), "w2": np.array([1.0, -1.0]), "b2": -0.5}, "salida": np.array([0, 1, 1, 0])},
    {"entrada": {"X": _LOTE, "W1": np.zeros((2, 2)), "b1": np.zeros(2), "w2": np.zeros(2), "b2": 0.0}, "salida": np.array([0, 0, 0, 0])},
]

if __name__ == "__main__":
    verificar(xor_dos_capas, CASOS)
    if PESOS_XOR["W1"] is not None:
        print("PESOS_XOR:", xor_dos_capas(_LOTE, **PESOS_XOR))
