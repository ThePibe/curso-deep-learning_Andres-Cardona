"""Cada tema con simulador cita los trabajos originales que lo sustentan.

Regla de la plantilla: el README del tema y su simulador terminan con una
sección «Referencias» con al menos un enlace. Los enlaces solo pueden ir a
fuentes oficiales (DOI, arXiv, actas, revistas o páginas de autores); para
sumar un host nuevo, agrégalo a HOSTS_PERMITIDOS después de verificarlo.
"""
import re
from pathlib import Path
from urllib.parse import urlparse

import pytest

RAIZ = Path(__file__).resolve().parents[1]
TEMAS = sorted(p for p in (RAIZ / "temas").iterdir() if p.is_dir())

HOSTS_PERMITIDOS = {
    "doi.org", "arxiv.org", "papers.nips.cc", "proceedings.neurips.cc",
    "proceedings.mlr.press", "www.jmlr.org", "jmlr.org", "openai.com",
    "www.cs.toronto.edu", "ai.stanford.edu", "www-isl.stanford.edu",
}


def terminado(tema):
    readme = (tema / "README.md").read_text(encoding="utf-8")
    return "✅ Listo" in readme or (tema / "index.html").is_file()


TERMINADOS = [t for t in TEMAS if terminado(t)]


def seccion_readme(tema):
    texto = (tema / "README.md").read_text(encoding="utf-8")
    m = re.search(r"^## Referencias\s*$(.*?)(?=^## |\Z)", texto, re.M | re.S)
    return m.group(1) if m else None


def seccion_html(tema):
    texto = (tema / "index.html").read_text(encoding="utf-8")
    m = re.search(r'<section[^>]*id="referencias".*?</section>', texto, re.S)
    return m.group(0) if m else None


def test_hay_temas_terminados():
    assert {t.name for t in TERMINADOS} >= {"00-historia", "05-cnn"}


@pytest.mark.parametrize("tema", TERMINADOS, ids=lambda t: t.name)
def test_readme_tiene_referencias_con_enlace(tema):
    sec = seccion_readme(tema)
    assert sec is not None, f"{tema.name}: falta «## Referencias» en el README"
    enlaces = re.findall(r"\]\((https?://[^)\s]+)\)", sec)
    assert enlaces, f"{tema.name}: la sección «Referencias» no tiene enlaces"
    for u in enlaces:
        assert urlparse(u).hostname in HOSTS_PERMITIDOS, f"{tema.name}: host no permitido en {u}"


@pytest.mark.parametrize("tema", TERMINADOS, ids=lambda t: t.name)
def test_simulador_tiene_referencias_con_enlace(tema):
    sec = seccion_html(tema)
    assert sec is not None, f"{tema.name}: falta la sección id=\"referencias\" en index.html"
    enlaces = re.findall(r'href="(https?://[^"]+)"', sec)
    assert enlaces, f"{tema.name}: la sección de referencias del simulador no tiene enlaces"
    for u in enlaces:
        assert urlparse(u).hostname in HOSTS_PERMITIDOS, f"{tema.name}: host no permitido en {u}"


@pytest.mark.parametrize("tema", TERMINADOS, ids=lambda t: t.name)
def test_readme_y_simulador_citan_lo_mismo(tema):
    en_readme = set(re.findall(r"\]\((https?://[^)\s]+)\)", seccion_readme(tema) or ""))
    en_html = set(re.findall(r'href="(https?://[^"]+)"', seccion_html(tema) or ""))
    assert en_readme == en_html
