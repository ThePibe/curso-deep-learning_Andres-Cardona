"""Utilidades compartidas por los pasos de la pista (no forman parte del ejercicio)."""
import numpy as np


def iguales(a, b):
    if isinstance(b, tuple):
        return isinstance(a, tuple) and len(a) == len(b) and all(iguales(x, y) for x, y in zip(a, b))
    return np.allclose(np.asarray(a, float), np.asarray(b, float))


def verificar(fn, casos):
    """Corre los casos de prueba contra ``fn`` e imprime el resultado de cada uno."""
    ok = 0
    for i, caso in enumerate(casos, 1):
        obtenido = fn(**caso["entrada"])
        bien = iguales(obtenido, caso["salida"])
        ok += bien
        print(f"Caso {i}: {'bien' if bien else 'mal'}  esperado={caso['salida']!r}  obtenido={obtenido!r}")
    print(f"{ok} de {len(casos)} casos correctos")
    return ok == len(casos)
