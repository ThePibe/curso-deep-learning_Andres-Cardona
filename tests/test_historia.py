"""Pruebas del tema 0: desde_cero.py y la pista del perceptrón."""
import importlib.util
import sys
from pathlib import Path

import numpy as np
import pytest

TEMA = Path(__file__).resolve().parents[1] / "temas" / "00-historia"
PISTA = TEMA / "pista"
sys.path.insert(0, str(PISTA))


def _cargar(ruta, nombre):
    spec = importlib.util.spec_from_file_location(nombre, ruta)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


dc = _cargar(TEMA / "desde_cero.py", "historia_desde_cero")
X = dc.X_BOOL
G = dc.COMPUERTAS


# ---------------- McCulloch y Pitts ----------------
@pytest.mark.parametrize("nombre,exc,inh,theta", [
    ("AND", [0, 1], [], 2),
    ("OR", [0, 1], [], 1),
    ("NOR", [], [0, 1], 0),
])
def test_mcp_compuertas(nombre, exc, inh, theta):
    assert np.array_equal(dc.mcp_neurona(X.astype(int), exc, inh, theta), G[nombre])


def test_mcp_not_y_inhibicion_absoluta():
    assert np.array_equal(dc.mcp_neurona(np.array([[0], [1]]), [], [0], 0), [1, 0])
    # Tres excitatorias activas no superan un veto inhibitorio.
    assert dc.mcp_neurona(np.array([1, 1, 1, 1]), [0, 1, 2], [3], 1) == 0


def test_mcp_rechaza_entradas_no_binarias():
    with pytest.raises(ValueError):
        dc.mcp_neurona(np.array([0.5, 1]), [0, 1], [], 1)


def test_mcp_solo_excitatorias_es_monotona():
    """Sin inhibición no hay NOT: la salida nunca baja al encender una entrada."""
    for theta in range(3):
        y = dc.mcp_neurona(X.astype(int), [0, 1], [], theta)
        assert y[0] <= y[1] <= y[3] and y[0] <= y[2] <= y[3]


# ---------------- Neurona con escalón ----------------
def test_escalon_convencion_estricta():
    assert np.array_equal(dc.escalon([-1, 0, 1e-9]), [0, 0, 1])


def test_neurona_compuertas_y_escala():
    assert np.array_equal(dc.neurona(X, [1, 1], -1.5), G["AND"])
    assert np.array_equal(dc.neurona(X, [-1, -1], 1.5), G["NAND"])
    # Escalar w y b por una constante positiva no mueve la frontera.
    assert np.array_equal(dc.neurona(X, [10, 10], -15), G["AND"])


# ---------------- Perceptrón ----------------
@pytest.mark.parametrize("nombre", ["AND", "OR", "NAND", "NOR"])
def test_perceptron_converge_en_separables(nombre):
    r = dc.entrenar_perceptron(X, G[nombre], eta=0.2, epocas=100)
    assert r["convergio"]
    assert np.array_equal(dc.neurona(X, r["w"], r["b"]), G[nombre])


def test_perceptron_no_converge_en_xor_y_cicla():
    r = dc.entrenar_perceptron(X, G["XOR"], eta=0.2, epocas=200)
    assert not r["convergio"]
    assert min(r["errores"]) >= 1
    # Los pesos al final de cada época se repiten: un ciclo, no una deriva.
    w, b, vistos = np.zeros(2), 0.0, set()
    for _ in range(50):
        for xi, yi in zip(X, G["XOR"]):
            w, b, _e = dc.perceptron_paso(w, b, xi, yi, 0.2)
        clave = (round(w[0], 9), round(w[1], 9), round(b, 9))
        if clave in vistos:
            break
        vistos.add(clave)
    else:
        pytest.fail("no se detectó un ciclo en XOR")


def test_perceptron_paso_no_modifica_entrada():
    w = np.zeros(2)
    dc.perceptron_paso(w, 0.0, np.array([1.0, 1.0]), 1, 0.5)
    assert np.array_equal(w, [0, 0])


def test_adaline_and_separa_con_etiquetas_bipolares():
    w, b = np.zeros(2), 0.0
    t = 2 * G["AND"] - 1
    for _ in range(200):
        w, b = dc.adaline_epoca(w, b, X, t, 0.1)
    # Cerca de la solución de mínimos cuadrados w = (1, 1), b = -1.5.
    assert np.allclose(w, [1, 1], atol=0.25) and abs(b + 1.5) < 0.3
    assert np.array_equal(dc.neurona(X, w, b), G["AND"])


def test_xor_no_es_separable_por_busqueda():
    rng = np.random.default_rng(0)
    W = rng.uniform(-3, 3, size=(20000, 3))
    pred = (X @ W[:, :2].T + W[:, 2] > 0).astype(int)
    errores = (pred != G["XOR"][:, None]).sum(axis=0)
    assert errores.min() == 1


# Cifras que muestra el laboratorio 6 (OEIS A000609).
@pytest.mark.parametrize("n,esperado", [(1, 4), (2, 14), (3, 104)])
def test_conteo_funciones_umbral(n, esperado):
    assert dc.contar_funciones_separables(n) == esperado


# ---------------- XOR con dos capas ----------------
def test_xor_dos_capas_y_espacio_oculto():
    y, H = dc.xor_dos_capas(X, devolver_oculta=True)
    assert np.array_equal(y, G["XOR"])
    assert np.array_equal(H[:, 0], G["OR"]) and np.array_equal(H[:, 1], G["NAND"])
    # En el espacio oculto, XOR sí es separable.
    assert dc.es_linealmente_separable(H, G["XOR"])


def test_xor_entrenado_con_retropropagacion():
    """Red 2-2-1 sigmoide con entropía cruzada, como el laboratorio 7.

    Se verifican los gradientes analíticos contra diferencias finitas y
    que el entrenamiento resuelve XOR desde una semilla fija.
    """
    sig = lambda z: 1 / (1 + np.exp(-z))
    y = G["XOR"].astype(float)

    def perdida(p):
        W, b, v, c = p[:4].reshape(2, 2), p[4:6], p[6:8], p[8]
        H = sig(X @ W.T + b)
        yh = sig(H @ v + c)
        return -np.mean(y * np.log(yh) + (1 - y) * np.log(1 - yh))

    def gradiente(p):
        W, b, v, c = p[:4].reshape(2, 2), p[4:6], p[6:8], p[8]
        H = sig(X @ W.T + b)
        d = (sig(H @ v + c) - y) / 4
        dH = d[:, None] * v * H * (1 - H)
        return np.concatenate([(dH.T @ X).ravel(), dH.sum(0), H.T @ d, [d.sum()]])

    rng = np.random.default_rng(3)
    p = rng.normal(size=9)
    num = np.array([(perdida(p + e) - perdida(p - e)) / 2e-6 for e in np.eye(9) * 1e-6])
    assert np.allclose(gradiente(p), num, atol=1e-6)

    for _ in range(5000):
        p -= 1.0 * gradiente(p)
    assert perdida(p) < 0.05


# ---------------- Pista ----------------
PASOS = sorted(PISTA.glob("paso_*.py"))
REFERENCIA = {"paso_01": dc.mcp_neurona, "paso_02": dc.neurona,
              "paso_03": dc.perceptron_paso,
              "paso_04": lambda X, W1, b1, w2, b2: dc.xor_dos_capas(X, W1, b1, w2, b2)}


def test_hay_cuatro_pasos():
    assert [p.stem for p in PASOS] == ["paso_01", "paso_02", "paso_03", "paso_04"]


@pytest.mark.parametrize("ruta", PASOS, ids=lambda p: p.stem)
def test_casos_de_la_pista(ruta):
    import _comun

    mod = _cargar(ruta, "pista_" + ruta.stem)
    assert len(mod.CASOS) == 3
    # Los casos son correctos frente a la implementación de referencia.
    assert _comun.verificar(REFERENCIA[ruta.stem], mod.CASOS)
    # Si el estudiante ya escribió su solución, también debe pasar.
    fn = getattr(mod, {"paso_01": "mcp_neurona", "paso_02": "neurona",
                       "paso_03": "perceptron_paso", "paso_04": "xor_dos_capas"}[ruta.stem])
    try:
        fn(**mod.CASOS[0]["entrada"])
    except NotImplementedError:
        return
    assert _comun.verificar(fn, mod.CASOS)
