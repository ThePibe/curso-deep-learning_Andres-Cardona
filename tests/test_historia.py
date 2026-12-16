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


# ---------------- Neurona biológica ----------------
def test_neurona_biologica_umbral_y_todo_o_nada():
    pesos = [8, 8, 8, -10]
    v, dispara, axon = dc.potencial_membrana([1, 0, 0, 0], pesos)
    assert v == -62 and not dispara and axon == dc.REPOSO_MV
    picos = set()
    for est in ([1, 1, 0, 0], [1, 1, 1, 0]):
        v, dispara, axon = dc.potencial_membrana(est, pesos)
        assert dispara and v >= dc.UMBRAL_MV
        picos.add(axon)
    assert picos == {dc.PICO_MV}  # la amplitud no depende de cuánto se pasó del umbral
    assert not dc.potencial_membrana([1, 1, 0, 1], pesos)[1]  # la inhibitoria lo impide


# ---------------- Anatomía de la neurona ----------------
def test_etapas_del_caso_clinico():
    c = dc.CASO_CLINICO
    x = dc.normalizar([62, 145, 31], c["media"], c["desviacion"])
    np.testing.assert_allclose(x, [0.8, 1.8, 0.8])
    e = dc.neurona_etapas(x, c["w"], c["b"])
    np.testing.assert_allclose(e["productos"], [0.64, 2.16, 0.48])
    assert e["z"] == pytest.approx(2.78)
    assert e["a"] == pytest.approx(1 / (1 + np.exp(-2.78)))


@pytest.mark.parametrize("nombre", ["sigmoide", "tanh", "relu", "leaky_relu", "gelu"])
def test_derivadas_de_activaciones_por_diferencias_finitas(nombre):
    f, df = dc.ACTIVACIONES[nombre]
    for z in (-2.5, -0.7, 0.3, 1.9):
        h = 1e-6
        num = (f(z + h) - f(z - h)) / (2 * h)
        assert float(df(z)) == pytest.approx(float(num), abs=1e-5)


def test_activaciones_valores_conocidos():
    f = {k: v[0] for k, v in dc.ACTIVACIONES.items()}
    assert float(f["gelu"](0.0)) == 0.0
    assert float(f["gelu"](1.0)) == pytest.approx(0.8413447, abs=1e-6)
    assert float(f["leaky_relu"](-2.0)) == pytest.approx(-0.2)
    assert float(f["escalon"](0.0)) == 0.0


def test_gradiente_neurona_contra_diferencias_finitas():
    x, y, w, b = np.array([0.5, -1.2, 2.0]), 1, np.array([0.3, -0.8, 0.1]), 0.2
    g = dc.gradiente_neurona(x, y, w, b)
    L = lambda w_, b_: dc.entropia_cruzada(1 / (1 + np.exp(-(w_ @ x + b_))), y)
    h = 1e-6
    for i in range(3):
        e = np.zeros(3)
        e[i] = h
        assert g["grad_w"][i] == pytest.approx((L(w + e, b) - L(w - e, b)) / (2 * h), abs=1e-6)
    assert g["grad_b"] == pytest.approx((L(w, b + h) - L(w, b - h)) / (2 * h), abs=1e-6)
    np.testing.assert_allclose(g["grad_w"], g["delta"] * x)


def test_pasos_de_gradiente_bajan_la_perdida():
    x, y, w, b = np.array([0.8, 1.8, 0.8]), 0, np.array([0.8, 1.2, 0.6]), -0.5
    perdidas = []
    for _ in range(20):
        w, b, g = dc.paso_gradiente(x, y, w, b, 0.5)
        perdidas.append(g["perdida"])
    assert all(a > c for a, c in zip(perdidas, perdidas[1:]))


# ---------------- Perceptrón: registro y convergencia ----------------
def test_registro_del_perceptron_en_and():
    r = dc.perceptron_registro(X, G["AND"], eta=1.0)
    assert r["convergio"]
    primero = r["registro"][0]
    # Con w = 0 y b = 0, z = 0 y ŷ = [0 > 0] = 0: el primer error es (1, 1).
    assert primero["i"] == 3 and primero["y"] == 1 and primero["y_hat"] == 0
    np.testing.assert_allclose(primero["w"], [1, 1])
    assert primero["b"] == 1
    for ent in r["registro"]:
        np.testing.assert_allclose(ent["dw"], (ent["y"] - ent["y_hat"]) * ent["x"])


@pytest.mark.parametrize("nombre", ["AND", "OR", "NAND", "NOR"])
@pytest.mark.parametrize("eta", [0.1, 1.0])
def test_cota_de_novikoff_se_cumple(nombre, eta):
    c = dc.cota_novikoff(X, G[nombre])
    assert c["gamma"] > 0
    r = dc.perceptron_registro(X, G[nombre], eta=eta)
    assert r["convergio"] and r["actualizaciones"] <= c["cota"]


def test_cota_en_datos_propios_y_xor():
    rng = np.random.default_rng(0)
    P = rng.uniform(-1, 1, (30, 2))
    y = (P @ [1.0, -0.6] + 0.1 > 0).astype(int)
    c = dc.cota_novikoff(P, y)
    for semilla in range(5):
        orden = np.random.default_rng(semilla).permutation(30)
        r = dc.perceptron_registro(P, y, eta=0.5, orden=orden, epocas=1000)
        assert r["convergio"] and r["actualizaciones"] <= c["cota"]
    assert dc.cota_novikoff(X, G["XOR"])["gamma"] == 0.0


def test_margen_de_or_es_un_tercio():
    gamma, u = dc.margen_maximo(X, G["OR"])
    assert gamma == pytest.approx(1 / 3, abs=1e-6)
    assert np.linalg.norm(u) == pytest.approx(1.0)


# ---------------- ADALINE ----------------
def test_adaline_sigue_ajustando_despues_de_clasificar_bien():
    t = 2 * G["AND"] - 1
    w, b = np.zeros(2), 0.0
    ecm, bien = [], []
    for _ in range(60):
        w, b = dc.adaline_epoca(w, b, X, t, 0.1)
        ecm.append(dc.ecm_adaline(w, b, X, t))
        bien.append(np.all(np.sign(dc.suma_ponderada(X, w, b)) == t))
    k = bien.index(True)
    assert ecm[-1] < ecm[k]  # ya clasificaba bien y el error siguió bajando


def test_perfil_de_ecm_usa_el_mejor_sesgo():
    t = 2 * G["AND"] - 1
    w = np.array([0.7, 0.4])
    e, b = dc.ecm_perfil(w, X, t)
    for d in (-0.1, 0.1):
        assert dc.ecm_adaline(w, b + d, X, t) > e


# ---------------- Minsky y Papert ----------------
@pytest.mark.parametrize("n", [2, 3, 4])
def test_paridad_no_es_separable(n):
    Xp, yp = dc.datos_paridad(n)
    assert not dc.es_linealmente_separable(Xp, yp, epocas=300)


def test_paridad_de_una_entrada_si_es_separable():
    Xp, yp = dc.datos_paridad(1)
    assert dc.es_linealmente_separable(Xp, yp)


def test_figuras_de_conectividad():
    f = dc.figuras_minsky_papert()
    assert {k: dc.es_conexa(g) for k, g in f.items()} == {"AA": False, "AB": True, "BA": True, "BB": False}
    from collections import Counter
    no_conexas = Counter(dc.parches(f["AA"])) + Counter(dc.parches(f["BB"]))
    conexas = Counter(dc.parches(f["AB"])) + Counter(dc.parches(f["BA"]))
    assert no_conexas == conexas


def test_ningun_perceptron_local_separa_las_cuatro_figuras():
    f = dc.figuras_minsky_papert()
    rng = np.random.default_rng(1)
    claves = sorted(set().union(*(dc.parches(g) for g in f.values())))
    for _ in range(200):
        pesos = dict(zip(claves, rng.normal(size=len(claves))))
        b = rng.normal()
        s = {k: dc.puntuacion_local(g, pesos, b=b) for k, g in f.items()}
        assert s["AA"] + s["BB"] == pytest.approx(s["AB"] + s["BA"])
        assert not (s["AB"] > 0 and s["BA"] > 0 and s["AA"] <= 0 and s["BB"] <= 0)


def test_xor_plegado_calcula_xor_y_junta_los_puntos():
    X = np.array([[0, 0], [0, 1], [1, 0], [1, 1]])
    H, y = dc.xor_plegado(X)
    assert np.allclose(y, [0, 1, 1, 0])
    # (0, 1) y (1, 0) caen en el mismo punto del espacio oculto
    assert np.allclose(H[1], H[2])
    # en el espacio oculto una recta separa: h₁ − 2·h₂ = 0.5
    assert np.all((H[:, 0] - 2 * H[:, 1] > 0.5) == (y > 0.5))


def test_plegar_interpola_entre_entrada_y_oculto():
    X = np.array([[0.3, 0.9], [1, 1]])
    assert np.allclose(dc.plegar(X, 0), X)
    assert np.allclose(dc.plegar(X, 1), dc.xor_plegado(X)[0])
    assert np.allclose(dc.plegar(X, 0.5), (X + dc.xor_plegado(X)[0]) / 2)


def test_eta_no_cambia_las_actualizaciones_desde_cero():
    """Pregunta 6 de la autoevaluación: desde w = 0 y b = 0, η solo escala los pesos.

    Con potencias de 2 el escalado es exacto en coma flotante; con η = 0.1 el
    redondeo puede mover un caso que cae justo en z = 0 (NAND: 8 frente a 11).
    """
    X = np.array([[0, 0], [0, 1], [1, 0], [1, 1]])
    for y in ([0, 0, 0, 1], [0, 1, 1, 1], [1, 1, 1, 0]):
        n = {dc.perceptron_registro(X, np.array(y), eta=e)["actualizaciones"] for e in (0.5, 1, 2, 4)}
        assert len(n) == 1


def test_xor_levantado_separa_con_un_plano():
    X = np.array([[0, 0], [0, 1], [1, 0], [1, 1]])
    P = dc.xor_levantado(X)
    assert np.allclose(P[:, 2], [0, 0, 0, 1])
    assert np.array_equal(dc.lado_del_plano(P), [0, 1, 1, 0])
    # sin levantar, ningún plano vertical sirve: (1, 1) queda del lado 1
    assert dc.lado_del_plano(dc.xor_levantado(X, 0.74))[3] == 1
    assert dc.lado_del_plano(dc.xor_levantado(X, 0.76))[3] == 0


def test_levantar_es_plegar_en_las_esquinas():
    X = np.array([[0, 0], [0, 1], [1, 0], [1, 1]])
    H, _ = dc.xor_plegado(X)
    # h₂ del pliegue coincide con x₁·x₂ en los cuatro puntos booleanos
    assert np.allclose(H[:, 1], dc.xor_levantado(X)[:, 2])
