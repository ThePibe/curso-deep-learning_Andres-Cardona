"""Tema 0 desde cero: de la neurona de McCulloch y Pitts al XOR de dos capas.

Solo NumPy, sin autograd. Cada función corresponde a un paso de la pista
del tema (``pista/paso_NN.py``) y a un laboratorio del simulador
(``index.html``):

1. ``mcp_neurona``: neurona de McCulloch y Pitts (1943).
2. ``suma_ponderada`` y ``escalon``: neurona con pesos y sesgo (1958).
3. ``perceptron_paso`` y ``entrenar_perceptron``: regla de Rosenblatt.
4. ``xor_dos_capas``: XOR = AND(OR, NAND) con tres neuronas de escalón.

Además, lo que calculan los laboratorios del simulador:

- ``potencial_membrana``: la neurona biológica, umbral y «todo o nada».
- ``neurona_etapas``, ``ACTIVACIONES`` y ``paso_gradiente``: anatomía de
  una neurona artificial, etapa por etapa, y un paso de aprendizaje.
- ``perceptron_registro``, ``margen_maximo`` y ``cota_novikoff``: el
  perceptrón con su registro y el teorema de convergencia.
- ``ecm_adaline`` y ``ecm_perfil``: la superficie de error de ADALINE.
- ``datos_paridad``, ``es_conexa``, ``parches`` y
  ``figuras_minsky_papert``: las demostraciones de *Perceptrons* (1969).
- ``xor_plegado`` y ``plegar``: XOR con dos ReLU que doblan el plano por
  la recta x₁ + x₂ = 1.
- ``xor_levantado`` y ``lado_del_plano``: XOR levantado a 3D con la
  característica z = x₁·x₂, donde un plano separa las dos clases.

Convención de todo el tema: la neurona con escalón da 1 si z > 0 y 0 si
z <= 0, con z = w·x + b. El simulador usa la misma.
"""
from __future__ import annotations

import math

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


# --------------------------------------------------------------------------
# Laboratorio 1. Neurona biológica (modelo de juguete)
# --------------------------------------------------------------------------
REPOSO_MV = -70.0
UMBRAL_MV = -55.0
PICO_MV = 40.0


def potencial_membrana(estimulos, pesos, reposo=REPOSO_MV, umbral=UMBRAL_MV, pico=PICO_MV):
    """Potencial del soma tras sumar los potenciales postsinápticos.

    Cada dendrita i aporta pesos[i] mV si su estímulo está activo (los
    pesos negativos son sinapsis inhibitorias). Si el soma llega al
    umbral, el axón dispara un potencial de acción de amplitud fija
    (``pico``): la respuesta es «todo o nada».

    Returns:
        (v_soma, dispara, v_axon): potencial alcanzado en el soma (mV),
        si hubo potencial de acción y el máximo que recorre el axón.
    """
    v = reposo + float(np.dot(np.asarray(estimulos, float), np.asarray(pesos, float)))
    dispara = v >= umbral
    return v, bool(dispara), pico if dispara else reposo


# --------------------------------------------------------------------------
# Laboratorio 4. Anatomía de una neurona artificial
# --------------------------------------------------------------------------
_PHI = np.vectorize(lambda z: 0.5 * (1.0 + math.erf(z / math.sqrt(2.0))))


def _sig(z):
    return 1.0 / (1.0 + np.exp(-np.asarray(z, float)))


ALFA_LEAKY = 0.1

# Cada activación: (f, f'). En z = 0 el escalón y ReLU usan derivada 0.
ACTIVACIONES = {
    "escalon": (lambda z: (np.asarray(z) > 0).astype(float), lambda z: np.zeros_like(np.asarray(z, float))),
    "sigmoide": (_sig, lambda z: _sig(z) * (1 - _sig(z))),
    "tanh": (np.tanh, lambda z: 1 - np.tanh(z) ** 2),
    "relu": (lambda z: np.maximum(0.0, z), lambda z: (np.asarray(z) > 0).astype(float)),
    "leaky_relu": (lambda z: np.where(np.asarray(z) > 0, z, ALFA_LEAKY * np.asarray(z, float)),
                   lambda z: np.where(np.asarray(z) > 0, 1.0, ALFA_LEAKY)),
    # GELU exacta: z·Φ(z), con Φ la distribución normal estándar acumulada.
    "gelu": (lambda z: np.asarray(z, float) * _PHI(z),
             lambda z: _PHI(z) + np.asarray(z, float) * np.exp(-np.asarray(z, float) ** 2 / 2) / math.sqrt(2 * math.pi)),
}


def neurona_etapas(x, w, b, activacion="sigmoide"):
    """El forward de una neurona, etapa por etapa, como el modo paso a paso.

    Returns:
        dict con ``productos`` (w_i·x_i), ``suma`` (Σ w_i x_i), ``z``
        (suma + b), ``a`` (f(z)) y ``derivada`` (f'(z)).
    """
    x = np.asarray(x, float)
    w = np.asarray(w, float)
    f, df = ACTIVACIONES[activacion]
    productos = w * x
    suma = float(productos.sum())
    z = suma + b
    return {"productos": productos, "suma": suma, "z": z, "a": float(f(z)), "derivada": float(df(z))}


def entropia_cruzada(y_hat, y):
    """Pérdida logística L = −[y log ŷ + (1 − y) log(1 − ŷ)]."""
    y_hat = np.clip(y_hat, 1e-12, 1 - 1e-12)
    return float(-(y * np.log(y_hat) + (1 - y) * np.log(1 - y_hat)))


def gradiente_neurona(x, y, w, b):
    """Gradiente de la entropía cruzada para una neurona sigmoide.

    Con ŷ = σ(w·x + b), la derivada de L respecto de z es δ = ŷ − y, y
    por la regla de la cadena ∂L/∂w_i = δ·x_i y ∂L/∂b = δ.

    Returns:
        dict con ``y_hat``, ``perdida``, ``delta``, ``grad_w`` y ``grad_b``.
    """
    x = np.asarray(x, float)
    y_hat = float(_sig(np.dot(w, x) + b))
    delta = y_hat - y
    return {"y_hat": y_hat, "perdida": entropia_cruzada(y_hat, y), "delta": delta,
            "grad_w": delta * x, "grad_b": delta}


def paso_gradiente(x, y, w, b, eta):
    """Un paso de descenso de gradiente: w ← w − η ∂L/∂w, b ← b − η ∂L/∂b."""
    g = gradiente_neurona(x, y, w, b)
    return np.asarray(w, float) - eta * g["grad_w"], b - eta * g["grad_b"], g


# Caso concreto del simulador: riesgo clínico con tres variables. Medias,
# desviaciones y pesos son ILUSTRATIVOS, elegidos para la clase; no es un
# modelo clínico validado.
CASO_CLINICO = {
    "variables": ("edad (años)", "glucosa en ayunas (mg/dL)", "IMC (kg/m²)"),
    "media": np.array([50.0, 100.0, 27.0]),
    "desviacion": np.array([15.0, 25.0, 5.0]),
    "w": np.array([0.8, 1.2, 0.6]),
    "b": -0.5,
}


def normalizar(x, media, desviacion):
    """Estandarización: (x − media) / desviación."""
    return (np.asarray(x, float) - media) / desviacion


# --------------------------------------------------------------------------
# Laboratorio 6. Perceptrón con registro y teorema de convergencia
# --------------------------------------------------------------------------
def perceptron_registro(X, y, eta=1.0, epocas=100, orden=None, w0=None, b0=0.0):
    """Perceptrón que anota cada actualización, como la tabla del simulador.

    Args:
        orden: lista de índices por época; por defecto, el orden de X.

    Returns:
        dict con ``w``, ``b``, ``convergio``, ``actualizaciones`` (número)
        y ``registro``: una entrada por error con paso, índice, x, y, ŷ,
        Δw, Δb, w y b después de actualizar.
    """
    X = np.asarray(X, float)
    w = np.zeros(X.shape[1]) if w0 is None else np.asarray(w0, float).copy()
    b = float(b0)
    orden = list(range(len(X))) if orden is None else list(orden)
    registro, paso = [], 0
    for _ in range(epocas):
        errores = 0
        for i in orden:
            paso += 1
            w_nuevo, b_nuevo, e = perceptron_paso(w, b, X[i], y[i], eta)
            if e:
                errores += 1
                registro.append({"paso": paso, "i": i, "x": X[i].copy(), "y": int(y[i]), "y_hat": int(y[i]) - e,
                                 "dw": w_nuevo - w, "db": b_nuevo - b, "w": w_nuevo.copy(), "b": b_nuevo})
            w, b = w_nuevo, b_nuevo
        if errores == 0:
            return {"w": w, "b": b, "convergio": True, "actualizaciones": len(registro), "registro": registro}
    return {"w": w, "b": b, "convergio": False, "actualizaciones": len(registro), "registro": registro}


def _aumentar(X):
    X = np.asarray(X, float)
    return np.hstack([X, np.ones((len(X), 1))])


def margen_maximo(X, y, iteraciones=20000, tol=1e-10):
    """Margen máximo γ de un conjunto separable, en el espacio aumentado.

    Con x̃ = (x, 1) y t = 2y − 1, busca el vector unitario u que maximiza
    min_i t_i u·x̃_i. Resuelve el dual de min ‖v‖² s. a. t_i v·x̃_i ≥ 1 por
    ascenso coordenado (α ≥ 0) y devuelve γ = 1/‖v‖.

    Returns:
        (gamma, u) o (0.0, None) si los datos no son separables.
    """
    Xa = _aumentar(X)
    t = 2 * np.asarray(y, float) - 1
    Q = (t[:, None] * t[None, :]) * (Xa @ Xa.T)
    alfa = np.zeros(len(t))
    for _ in range(iteraciones):
        cambio = 0.0
        for i in range(len(t)):
            nuevo = max(0.0, alfa[i] + (1 - Q[i] @ alfa) / Q[i, i])
            cambio = max(cambio, abs(nuevo - alfa[i]))
            alfa[i] = nuevo
        if cambio < tol:
            break
        if alfa.sum() > 1e8:  # el dual no está acotado: no hay separación
            return 0.0, None
    v = (alfa * t) @ Xa
    if np.min(t * (Xa @ v)) < 1 - 1e-6:
        return 0.0, None
    norma = np.linalg.norm(v)
    return float(1.0 / norma), v / norma


def cota_novikoff(X, y):
    """Teorema de convergencia (Novikoff, 1962): errores ≤ (R/γ)².

    R es el mayor ‖x̃‖ y γ el margen máximo, ambos en el espacio
    aumentado. Vale para cualquier η > 0 partiendo de w = 0, b = 0.

    Returns:
        dict con ``R``, ``gamma`` y ``cota`` (inf si no es separable).
    """
    R = float(np.max(np.linalg.norm(_aumentar(X), axis=1)))
    gamma, _ = margen_maximo(X, y)
    return {"R": R, "gamma": gamma, "cota": (R / gamma) ** 2 if gamma > 0 else math.inf}


# --------------------------------------------------------------------------
# Laboratorio 7. ADALINE: error cuadrático
# --------------------------------------------------------------------------
def ecm_adaline(w, b, X, t):
    """Error cuadrático medio de ADALINE: E = media de ½ (t − z)²."""
    z = suma_ponderada(X, w, b)
    return float(np.mean(0.5 * (np.asarray(t, float) - z) ** 2))


def ecm_perfil(w, X, t):
    """E(w) con el mejor b para ese w: b* = media(t − X w).

    Es la superficie que dibuja el simulador sobre el plano (w₁, w₂).
    """
    X = np.asarray(X, float)
    b = float(np.mean(np.asarray(t, float) - X @ np.asarray(w, float)))
    return ecm_adaline(w, b, X, t), b


# --------------------------------------------------------------------------
# Laboratorio 8. Las demostraciones de Minsky y Papert
# --------------------------------------------------------------------------
def datos_paridad(n):
    """Las 2^n entradas binarias y su paridad (1 si hay un número impar de unos)."""
    X = np.array([[(i >> k) & 1 for k in range(n)] for i in range(2 ** n)], float)
    return X, X.sum(axis=1).astype(int) % 2


def es_conexa(G):
    """True si las celdas en 1 forman una sola pieza (vecindad de 4)."""
    G = np.asarray(G, bool)
    celdas = list(zip(*np.nonzero(G)))
    if not celdas:
        return False
    visto, pila = {celdas[0]}, [celdas[0]]
    while pila:
        r, c = pila.pop()
        for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            q = (r + dr, c + dc)
            if 0 <= q[0] < G.shape[0] and 0 <= q[1] < G.shape[1] and G[q] and q not in visto:
                visto.add(q)
                pila.append(q)
    return len(visto) == len(celdas)


def parches(G, k=3):
    """Cuántas veces aparece cada parche k×k, con una ventana centrada en cada celda.

    Fuera de la cuadrícula se rellena con ceros. Un perceptrón de campos
    locales k×k solo ve esto: su puntuación es Σ peso(parche)·cuenta.
    """
    G = np.asarray(G, int)
    p = k // 2
    P = np.pad(G, p)
    cuenta = {}
    for r in range(G.shape[0]):
        for c in range(G.shape[1]):
            clave = tuple(P[r:r + k, c:c + k].ravel())
            cuenta[clave] = cuenta.get(clave, 0) + 1
    return cuenta


def _extremo(G, tipo, lado):
    """Dibuja el extremo izquierdo ('A' empareja 1-2 y 3-4; 'B', 1-4 y 2-3)."""
    col = (lambda c: c) if lado == "izq" else (lambda c: G.shape[1] - 1 - c)
    if tipo == "A":
        for r in (0, 2, 4, 6):
            G[r, col(1)] = G[r, col(2)] = 1
        G[0:3, col(1)] = 1
        G[4:7, col(1)] = 1
    else:
        for c in (0, 1, 2):
            G[0, col(c)] = G[6, col(c)] = 1
        G[2, col(2)] = G[4, col(2)] = 1
        G[0:7, col(0)] = 1
        G[2:5, col(2)] = 1


def figuras_minsky_papert():
    """Las cuatro figuras de 8×8 del argumento de conectividad.

    Cuatro tiras horizontales (filas 0, 2, 4 y 6) unidas en cada extremo
    por uno de dos empalmes: 'A' une las tiras 1-2 y 3-4; 'B' une 1-4 y
    2-3. AA y BB dan dos lazos (no conexas); AB y BA, un solo lazo (conexas).
    Ninguna ventana 3×3 ve los dos extremos a la vez, así que los parches
    de AA y BB juntos son exactamente los de AB y BA juntos.
    """
    figuras = {}
    for izq in "AB":
        for der in "AB":
            G = np.zeros((8, 8), int)
            for r in (0, 2, 4, 6):
                G[r, 3] = G[r, 4] = 1
            _extremo(G, izq, "izq")
            _extremo(G, der, "der")
            figuras[izq + der] = G
    return figuras


def puntuacion_local(G, pesos, b=0.0, k=3):
    """Puntuación de un perceptrón de campos locales: Σ pesos[parche]·cuenta + b."""
    return sum(pesos.get(p, 0.0) * n for p, n in parches(G, k).items()) + b


def xor_plegado(X):
    """XOR con dos neuronas ReLU que pliegan el plano.

    h₁ = ReLU(x₁ + x₂) y h₂ = ReLU(x₁ + x₂ − 1). Las dos dependen solo de
    s = x₁ + x₂, así que el plano se dobla por la recta s = 1 y (0, 1) y
    (1, 0) caen en el mismo punto (1, 0). La salida lineal
    ŷ = h₁ − 2·h₂ vale exactamente XOR en los cuatro puntos booleanos.

    Returns:
        (H, y): H de forma (n, 2) con (h₁, h₂) y y de forma (n,).
    """
    X = np.asarray(X, dtype=float)
    s = X.sum(axis=1)
    H = np.stack([np.maximum(s, 0.0), np.maximum(s - 1.0, 0.0)], axis=1)
    return H, H[:, 0] - 2.0 * H[:, 1]


def plegar(X, t):
    """Interpolación lineal entre la entrada (t = 0) y el espacio oculto (t = 1).

    Es lo que anima el simulador: P(t) = (1 − t)·x + t·h(x).
    """
    X = np.asarray(X, dtype=float)
    H, _ = xor_plegado(X)
    return (1.0 - t) * X + t * H


def xor_levantado(X, s=1.0):
    """Levanta cada punto (x₁, x₂) a (x₁, x₂, s·x₁·x₂).

    Con s = 1, el producto x₁·x₂ es la característica que le falta a XOR:
    en los cuatro puntos booleanos coincide con h₂ = ReLU(x₁ + x₂ − 1)
    del pliegue. El simulador anima s de 0 a 1.

    Returns:
        Arreglo de forma (n, 3).
    """
    X = np.asarray(X, dtype=float)
    z = s * X[:, 0] * X[:, 1]
    return np.column_stack([X, z])


def lado_del_plano(P):
    """Clase que asigna el plano x₁ + x₂ − 2z = 0.5 a puntos 3D.

    Da 1 si x₁ + x₂ − 2z > 0.5. Con z = x₁·x₂ reproduce XOR; con el
    levantamiento a medias (s < 0.75), (1, 1) sigue del lado de la clase 1;
    con s = 0.75 queda justo sobre el plano.
    """
    P = np.asarray(P, dtype=float)
    return (P[:, 0] + P[:, 1] - 2 * P[:, 2] > 0.5).astype(int)


if __name__ == "__main__":
    for nombre in ("AND", "OR", "XOR"):
        r = entrenar_perceptron(X_BOOL, COMPUERTAS[nombre], epocas=50)
        estado = f"converge en {r['epocas']} épocas" if r["convergio"] else "no converge en 50 épocas"
        print(f"Perceptrón en {nombre}: {estado}")
    print("XOR con dos capas:", xor_dos_capas(X_BOOL))
