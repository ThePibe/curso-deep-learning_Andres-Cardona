"""Comprueba que cada tema siga la plantilla mínima del curso."""
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
TEMAS = sorted(p for p in (RAIZ / "temas").iterdir() if p.is_dir())


def test_hay_17_temas():
    assert len(TEMAS) == 17


def test_cada_tema_tiene_readme_y_pista():
    for tema in TEMAS:
        assert (tema / "README.md").is_file(), tema.name
        assert (tema / "pista").is_dir(), tema.name


def test_temas_listos_tienen_simulador():
    for tema in TEMAS:
        if "✅ Listo" in (tema / "README.md").read_text(encoding="utf-8"):
            assert (tema / "index.html").is_file(), tema.name
