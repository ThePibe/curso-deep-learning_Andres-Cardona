"""Prueba el núcleo del laboratorio «CNN de extremo a extremo» del tema 5.

El núcleo vive en un <script id="cnn-nucleo"> sin DOM dentro del simulador. Esta prueba lo
extrae y lo ejecuta con Node: verifica los gradientes con diferencias finitas y que la red
pase del 90 % de exactitud en prueba en menos de un minuto.
"""
import json
import re
import shutil
import subprocess
from pathlib import Path

import pytest

RAIZ = Path(__file__).resolve().parents[1]
HTML = RAIZ / "temas" / "05-cnn" / "index.html"
NODE = shutil.which("node")


def nucleo() -> str:
    m = re.search(r'<script id="cnn-nucleo">(.*?)</script>', HTML.read_text(encoding="utf-8"), re.S)
    assert m, "falta el <script id=\"cnn-nucleo\"> en temas/05-cnn/index.html"
    return m.group(1)


def test_nucleo_sin_dom():
    codigo = nucleo()
    for prohibido in ("document.", "querySelector", "addEventListener"):
        assert prohibido not in codigo, prohibido


# Mismos valores por defecto que la interfaz: red con semilla 1, barajado con semilla 3,
# Adam con η = 0,01 y lotes de 16.
PROGRAMA = r"""
const C = globalThis.CNNE, D = C.datos(), out = {};
const n = C.red(1, D.mu, D.sd);
out.parametros = C.contar(n);
out.datos = [D.ent.length, D.pru.length];
const peor = r => Math.max(...Object.values(r).map(v => v.error));
const comprobadas = r => Object.values(r).reduce((s, v) => s + v.muestras, 0);
let e0 = 0, c0 = 0;
for (const e of D.pru.slice(0, 20)) { const r = C.verificar(n, e.x, e.y); e0 = Math.max(e0, peor(r)); c0 += comprobadas(r); }
out.error_inicial = e0; out.comprobadas_inicial = c0;
const o = C.optimizador('adam', 0.01), rs = C.rng(3), t0 = Date.now();
let acc = 0, epocas = 0;
while (acc <= 0.9 && Date.now() - t0 < 60000) {
  const idx = [...D.ent.keys()];
  for (let i = idx.length - 1; i > 0; i--) { const j = Math.floor(rs() * (i + 1)); [idx[i], idx[j]] = [idx[j], idx[i]]; }
  for (let s = 0; s < idx.length; s += 16) C.paso(n, o, idx.slice(s, s + 16).map(i => D.ent[i]));
  epocas++; acc = C.evaluar(n, D.pru).exactitud;
}
out.segundos = (Date.now() - t0) / 1000; out.exactitud = acc; out.epocas = epocas;
let e1 = 0;
for (const e of D.pru.slice(0, 20)) e1 = Math.max(e1, peor(C.verificar(n, e.x, e.y)));
out.error_entrenada = e1;
console.log(JSON.stringify(out));
"""


@pytest.fixture(scope="module")
def resultado(tmp_path_factory):
    if NODE is None:
        pytest.skip("Node no está instalado")
    js = tmp_path_factory.mktemp("cnn") / "prueba.js"
    js.write_text(nucleo() + "\n" + PROGRAMA, encoding="utf-8")
    salida = subprocess.run([NODE, str(js)], capture_output=True, text=True, timeout=180, check=True)
    return json.loads(salida.stdout.strip().splitlines()[-1])


def test_arquitectura(resultado):
    # (9·1+1)·4 + (9·4+1)·8 + (200+1)·32 + (32+1)·10
    assert resultado["parametros"] == 40 + 296 + 6432 + 330 == 7098
    assert resultado["datos"] == [400, 100]


def test_gradientes_coinciden_con_diferencias_finitas(resultado):
    assert resultado["comprobadas_inicial"] > 1000
    assert resultado["error_inicial"] < 1e-5
    assert resultado["error_entrenada"] < 1e-5


def test_entrena_a_mas_de_90_en_menos_de_un_minuto(resultado):
    assert resultado["exactitud"] > 0.9
    assert resultado["segundos"] < 60
