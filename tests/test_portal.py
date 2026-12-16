"""Comprueba que la portada liste los 17 temas, con enlaces que existen y estados al día."""
import re
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
PORTADA = (RAIZ / "index.html").read_text(encoding="utf-8")
TEMAS = sorted(p for p in (RAIZ / "temas").iterdir() if p.is_dir())


def _fila(numero):
    m = re.search(rf'<li class="tema[^"]*" id="t{numero:02d}">(.*?)</li>\s*(?=<li class="tema|</ol>)', PORTADA, re.S)
    assert m, f"falta la fila del tema {numero:02d}"
    return m.group(1)


def test_portada_tiene_una_fila_por_tema():
    assert len(re.findall(r'<li class="tema[^"]*" id="t\d\d">', PORTADA)) == len(TEMAS) == 17


def test_enlaces_locales_existen():
    for href in re.findall(r'href="([^"#:]+)"', PORTADA):
        if href.startswith(("http", "/")) or href.endswith(".css") or href == "./":
            continue
        destino = RAIZ / href
        assert destino.exists(), href
        if destino.is_dir():
            assert (destino / "index.html").is_file(), href


def test_estado_coincide_con_readme():
    for i, tema in enumerate(TEMAS):
        readme = (tema / "README.md").read_text(encoding="utf-8")
        fila = _fila(i)
        if "✅ Listo" in readme:
            assert 'class="estado listo"' in fila, tema.name
        elif "Simulador listo" in readme:
            assert 'class="estado sim"' in fila, tema.name
        else:
            assert 'class="estado">En construcción' in fila, tema.name
