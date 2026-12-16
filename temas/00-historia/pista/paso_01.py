"""Paso 1 de 4 · Neurona de McCulloch y Pitts · Dificultad: fácil

Enunciado
---------
Implementa la neurona de McCulloch y Pitts (1943). Las entradas son
binarias. La neurona se activa si la suma de las entradas excitatorias
alcanza el umbral θ y ninguna entrada inhibitoria está activa.

    y = 1  si  Σ_{i∈E} x_i ≥ θ  y  x_j = 0 para todo j ∈ I
    y = 0  en otro caso

Firma
-----
    mcp_neurona(x, excitatorias, inhibitorias, theta) -> np.ndarray

- ``x``: array binario de forma (n,) o lote de forma (m, n).
- ``excitatorias``, ``inhibitorias``: listas de índices (pueden estar vacías).
- ``theta``: umbral entero.
- Devuelve enteros 0 o 1, de forma () o (m,).

Restricciones
-------------
- Solo NumPy, sin bucles sobre el lote.
- Si ``x`` tiene valores distintos de 0 y 1, lanza ``ValueError``.
- La inhibición es absoluta: una sola inhibitoria activa da 0.

Ejemplos
--------
1. AND: x = [[0,0],[0,1],[1,0],[1,1]], excitatorias=[0, 1], inhibitorias=[], θ = 2
   → [0, 0, 0, 1]. Solo la fila (1, 1) suma 2 y alcanza el umbral.
2. NOT x₁: x = [[0],[1]], excitatorias=[], inhibitorias=[0], θ = 0 → [1, 0].
3. x₁ AND NOT x₂: x = [[1,0],[1,1]], excitatorias=[0], inhibitorias=[1], θ = 1 → [1, 0].

Pistas
------
1. Suma por el último eje solo las columnas excitatorias: ``x[..., excitatorias]``.
2. «Alguna inhibitoria activa» es ``.any(axis=-1)`` sobre las columnas inhibitorias.
3. Con una lista vacía, la suma es 0 y el veto es False: cuida esos casos.
"""
import numpy as np

try:
    from _comun import verificar
except ImportError:  # importado desde las pruebas
    from ._comun import verificar  # type: ignore


def mcp_neurona(x, excitatorias, inhibitorias, theta):
    raise NotImplementedError("Escribe aquí tu solución")


_LOTE = np.array([[0, 0], [0, 1], [1, 0], [1, 1]])

CASOS = [
    {"entrada": {"x": _LOTE, "excitatorias": [0, 1], "inhibitorias": [], "theta": 2}, "salida": np.array([0, 0, 0, 1])},
    {"entrada": {"x": _LOTE, "excitatorias": [], "inhibitorias": [0, 1], "theta": 0}, "salida": np.array([1, 0, 0, 0])},
    {"entrada": {"x": _LOTE, "excitatorias": [0], "inhibitorias": [1], "theta": 1}, "salida": np.array([0, 0, 1, 0])},
]

if __name__ == "__main__":
    verificar(mcp_neurona, CASOS)
