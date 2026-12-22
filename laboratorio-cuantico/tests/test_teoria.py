import json
from fractions import Fraction
from pathlib import Path

import pytest

from labcuantico.teoria import cota_clasica, cota_qrom, grover_exacto, grover_promedio

FIXTURE = Path(__file__).parent / "datos" / "busqueda_cuantica_tesis.json"


def a_fraccion(d):
    return Fraction(int(d["numerador"]), int(d["denominador"]))


def test_reproduce_los_doce_valores_de_la_tesis():
    datos = json.loads(FIXTURE.read_text(encoding="utf-8"))
    filas = datos["busqueda_cuantica"]
    assert len(filas) == 12
    for f in filas:
        k, bits = f["iteraciones"], f["bits"]
        assert grover_promedio(f["N"], bits, k) == a_fraccion(f["exito_promedio"])
        assert cota_qrom(2 * k, bits) == a_fraccion(f["cota_cuadratica"])
        assert cota_clasica(2 * k, bits) == a_fraccion(f["expresion_lineal"])


def test_una_iteracion_con_un_marcado_de_cuatro_acierta_siempre():
    assert grover_exacto(4, 1, 1) == 1


def test_extremos_sin_marcados_y_todos_marcados():
    assert grover_exacto(16, 0, 3) == 0 and grover_exacto(16, 16, 3) == 1


def test_el_promedio_nunca_supera_la_cota_qrom():
    for n, bits in [(4, 2), (16, 4), (64, 6)]:
        for k in range(7):
            assert grover_promedio(n, bits, k) <= cota_qrom(2 * k, bits)


def test_entradas_invalidas():
    for args in [(6, 1, 1), (4, 5, 1), (4, 1, -1)]:
        with pytest.raises(ValueError):
            grover_exacto(*args)
    for args in [(6, 2, 1), (4, 0, 1), (4, 2, -1)]:
        with pytest.raises(ValueError):
            grover_promedio(*args)
    for cota in (cota_qrom, cota_clasica):
        for args in [(-1, 2), (1, 0)]:
            with pytest.raises(ValueError):
                cota(*args)
