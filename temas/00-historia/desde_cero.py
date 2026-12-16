"""Tema 0 desde cero: de la neurona de McCulloch y Pitts al XOR de dos capas.

Solo NumPy, sin autograd. Cada función corresponde a un paso de la pista
del tema (``pista/paso_NN.py``) y a un laboratorio del simulador
(``index.html``):

1. ``mcp_neurona``: neurona de McCulloch y Pitts (1943).
2. ``suma_ponderada`` y ``escalon``: neurona con pesos y sesgo (1958).
3. ``perceptron_paso`` y ``entrenar_perceptron``: regla de Rosenblatt.
4. ``xor_dos_capas``: XOR = AND(OR, NAND) con tres neuronas de escalón.

Convención de todo el tema: la neurona con escalón da 1 si z > 0 y 0 si
z <= 0, con z = w·x + b. El simulador usa la misma.
"""
from __future__ import annotations

import numpy as np

# Las cuatro entradas de dos bits, en el orden del simulador.
X_BOOL = np.array([[0, 0], [0, 1], [1, 0], [1, 1]], dtype=float)

COMPUERTAS = {
    "AND": np.array([0, 0, 0, 1]),
    "OR": np.array([0, 1, 1, 1]),
    "NAND": np.array([1, 1, 1, 0]),
    "NOR": np.array([1, 0, 0, 0]),
    "XOR": np.array([0, 1, 1, 0]),
}


# --------------------------------------------------------------------------
# Paso 1. Neurona de McCulloch y Pitts
# --------------------------------------------------------------------------
def mcp_neurona(x, excitatorias, inhibitorias, theta):
    """Neurona de McCulloch y Pitts.

    y = 1 si la suma de las entradas excitatorias es >= theta y ninguna
    entrada inhibitoria está activa; y = 0 en otro caso.

    Args:
        x: entradas binarias, forma (n,) o lote (m, n).
        excitatorias: índices de las entradas excitatorias.
        inhibitorias: índices de las entradas inhibitorias.
        theta: umbral entero.

    Returns:
        Salida binaria (int) de forma () o (m,).
    """
    x = np.asarray(x)
    if not np.isin(x, (0, 1)).all():
        raise ValueError("las entradas de McCulloch y Pitts son binarias")
    exc = list(excitatorias)
    inh = list(inhibitorias)
    suma = x[..., exc].sum(axis=-1) if exc else np.zeros(x.shape[:-1])
    vetada = x[..., inh].any(axis=-1) if inh else np.zeros(x.shape[:-1], bool)
    return ((suma >= theta) & ~vetada).astype(int)


# --------------------------------------------------------------------------
# Paso 2. Suma ponderada y escalón
# --------------------------------------------------------------------------
def suma_ponderada(X, w, b):
    """z = X w + b. X tiene forma (m, n) o (n,); w, forma (n,)."""
    return np.asarray(X, float) @ np.asarray(w, float) + b


def escalon(z):
    """Función escalón de Heaviside con la convención [z > 0]."""
    return (np.asarray(z) > 0).astype(int)


def neurona(X, w, b):
    """Neurona con escalón: y = [w·x + b > 0]."""
    return escalon(suma_ponderada(X, w, b))


# --------------------------------------------------------------------------
# Paso 3. Regla del perceptrón
# --------------------------------------------------------------------------
def perceptron_paso(w, b, x, y, eta):
    """Una actualización de Rosenblatt sobre un ejemplo.

    y_hat = [w·x + b > 0];  w <- w + eta (y - y_hat) x;  b <- b + eta (y - y_hat)

    Returns:
        (w_nuevo, b_nuevo, error) con error = y - y_hat en {-1, 0, 1}.
        No modifica ``w`` en su lugar.
    """
    w = np.asarray(w, float)
    x = np.asarray(x, float)
    error = int(y) - int(escalon(w @ x + b))
    return w + eta * error * x, b + eta * error, error


def entrenar_perceptron(X, y, eta=0.2, epocas=100, w0=None, b0=0.0):
    """Entrena el perceptrón por épocas, en el orden de las filas de X.

    Se detiene en la primera época sin errores (convergencia).

    Returns:
        dict con ``w``, ``b``, ``convergio`` (bool), ``epocas`` (épocas
        recorridas) y ``errores`` (lista de errores por época).
    """
    X = np.asarray(X, float)
    w = np.zeros(X.shape[1]) if w0 is None else np.asarray(w0, float).copy()
    b = float(b0)
    errores = []
    for _ in range(epocas):
        n_err = 0
        for xi, yi in zip(X, y):
            w, b, e = perceptron_paso(w, b, xi, yi, eta)
            n_err += e != 0
        errores.append(n_err)
        if n_err == 0:
            return {"w": w, "b": b, "convergio": True, "epocas": len(errores), "errores": errores}
    return {"w": w, "b": b, "convergio": False, "epocas": len(errores), "errores": errores}


def adaline_epoca(w, b, X, t, eta):
    """Una época de la regla delta de Widrow y Hoff (ADALINE).

    Etiquetas t en {-1, +1}. Corrige sobre la salida lineal:
    w <- w + eta (t - z) x, con z = w·x + b.
    """
    w = np.asarray(w, float).copy()
    for xi, ti in zip(np.asarray(X, float), t):
        z = w @ xi + b
        w += eta * (ti - z) * xi
        b += eta * (ti - z)
    return w, b


def es_linealmente_separable(X, y, epocas=1000):
    """Decide si (X, y) es linealmente separable con el perceptrón.

    El teorema de convergencia garantiza que, si lo es, el perceptrón
    termina. Con datos pequeños y binarios, 1000 épocas sobran.
    """
    return entrenar_perceptron(X, y, eta=1.0, epocas=epocas)["convergio"]


def contar_funciones_separables(n):
    """Cuántas de las 2^(2^n) funciones booleanas de n entradas son separables."""
    X = np.array([[(i >> k) & 1 for k in range(n)] for i in range(2 ** n)], float)
    total = 0
    for f in range(2 ** (2 ** n)):
        y = np.array([(f >> i) & 1 for i in range(2 ** n)])
        total += es_linealmente_separable(X, y)
    return total


# --------------------------------------------------------------------------
# Paso 4. XOR con dos capas a mano
# --------------------------------------------------------------------------
# Capa oculta: h1 = OR, h2 = NAND. Salida: AND(h1, h2).
W_OCULTA = np.array([[1.0, 1.0], [-1.0, -1.0]])
B_OCULTA = np.array([-0.5, 1.5])
W_SALIDA = np.array([1.0, 1.0])
B_SALIDA = -1.5


def xor_dos_capas(X, W1=W_OCULTA, b1=B_OCULTA, w2=W_SALIDA, b2=B_SALIDA, devolver_oculta=False):
    """Red 2-2-1 con escalón: y = [w2·h + b2 > 0], h = [W1 x + b1 > 0].

    Con los pesos por defecto calcula XOR como AND(OR, NAND).

    Args:
        X: entradas, forma (m, 2) o (2,).
        devolver_oculta: si es True, devuelve también h, forma (m, 2).
    """
    X = np.asarray(X, float)
    H = escalon(X @ np.asarray(W1, float).T + b1)
    y = escalon(H @ np.asarray(w2, float) + b2)
    return (y, H) if devolver_oculta else y


if __name__ == "__main__":
    for nombre in ("AND", "OR", "XOR"):
        r = entrenar_perceptron(X_BOOL, COMPUERTAS[nombre], epocas=50)
        estado = f"converge en {r['epocas']} épocas" if r["convergio"] else "no converge en 50 épocas"
        print(f"Perceptrón en {nombre}: {estado}")
    print("XOR con dos capas:", xor_dos_capas(X_BOOL))
