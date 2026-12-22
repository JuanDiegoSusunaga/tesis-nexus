import numpy as np
import pytest

from labcuantico.ruido import modelo_ruido
from labcuantico.shor import (
    circuito_orden,
    exito_muestreado_shor,
    factores_desde_orden,
    matriz_multiplicacion,
    muestrear_orden,
    orden_candidata,
    orden_multiplicativo,
    probabilidades_exactas,
    tasas_desde_conteos,
    validar,
)


def test_matriz_es_la_permutacion_de_multiplicar():
    U = matriz_multiplicacion(7, 15, 4)
    assert U.shape == (16, 16) and np.array_equal(U @ U.T, np.eye(16))
    assert all(U[(7 * y) % 15, y] == 1 for y in range(15)) and U[15, 15] == 1


def test_matriz_admite_la_identidad_y_rechaza_entradas_invalidas():
    assert np.array_equal(matriz_multiplicacion(1, 15, 4), np.eye(16))
    for a, N, n in [(7, 15, 3), (5, 15, 4)]:
        with pytest.raises(ValueError):
            matriz_multiplicacion(a, N, n)


def test_validacion():
    for a, N in [(2, 16), (2, 13), (2, 9), (2, 25), (5, 15), (2, 65), (1, 15), (15, 15),
                 (2, 1), (2, 77)]:
        with pytest.raises(ValueError):
            validar(a, N)
    validar(7, 15)
    validar(2, 63)


def test_entradas_invalidas_no_producen_circuito():
    llamadas = [
        lambda: orden_multiplicativo(5, 15),
        lambda: circuito_orden(2, 13),
        lambda: circuito_orden(7, 15, t=0),
        lambda: probabilidades_exactas(2, 9, 4),
        lambda: muestrear_orden(7, 15, 8, 0, 1),
        lambda: muestrear_orden(2, 16, 8, 16, 1),
        lambda: tasas_desde_conteos({0: 1}, 5, 15, 8),
        lambda: exito_muestreado_shor(2, 65, 8, 16, 1),
    ]
    for llamada in llamadas:
        with pytest.raises(ValueError):
            llamada()


def test_registros_del_circuito():
    circuito = circuito_orden(2, 21)
    assert [(r.name, len(r)) for r in circuito.qregs] == [("conteo", 10), ("trabajo", 5)]
    assert [(r.name, len(r)) for r in circuito.cregs] == [("c", 10)]
    assert not circuito_orden(2, 21, medir=False).cregs


def test_probabilidades_exactas_n15():
    p = probabilidades_exactas(7, 15, 8)
    assert p["orden"] == pytest.approx(0.5, abs=1e-9)
    assert p["factor"] == pytest.approx(0.5, abs=1e-9)


def test_probabilidades_exactas_n21():
    p = probabilidades_exactas(2, 21, 10)
    assert p["orden"] == pytest.approx(0.3220746902, abs=1e-8)
    assert p["factor"] == pytest.approx(0.3222198217, abs=1e-8)


def test_posproceso():
    assert orden_multiplicativo(7, 15) == 4 and orden_multiplicativo(2, 21) == 6
    assert orden_candidata(64, 8, 7, 15) == 4 and orden_candidata(128, 8, 7, 15) is None
    assert factores_desde_orden(7, 15, 4) == (3, 5)
    assert factores_desde_orden(2, 21, 6) == (3, 7)
    assert factores_desde_orden(4, 21, 3) is None
    assert factores_desde_orden(14, 15, 2) is None


def test_muestreo_reproducible():
    a = exito_muestreado_shor(7, 15, 8, 1024, 7)
    assert a == exito_muestreado_shor(7, 15, 8, 1024, 7)
    assert a["orden"] == pytest.approx(0.5, abs=0.06)


def test_conteos_de_x():
    conteos = muestrear_orden(7, 15, 8, 512, 3)
    assert sum(conteos.values()) == 512
    assert all(x in range(2**8) for x in conteos)


def test_muestreo_con_ruido():
    conteos = muestrear_orden(7, 15, 3, 256, 5, ruido=modelo_ruido(0.01))
    assert sum(conteos.values()) == 256
    assert conteos == muestrear_orden(7, 15, 3, 256, 5, ruido=modelo_ruido(0.01))
