"""Pruebas de los circuitos de Grover con oráculo de tabla."""
import numpy as np
import pytest
from qiskit.quantum_info import Statevector

from labcuantico.grover import (
    circuito_grover,
    exito_exacto,
    exito_muestreado,
    tabla_aleatoria,
)
from labcuantico.ruido import modelo_ruido
from labcuantico.teoria import grover_exacto


def test_el_circuito_coincide_con_la_teoria_tabla_por_tabla():
    rng = np.random.default_rng(20261222)
    for n, bits in [(2, 2), (4, 4), (6, 6)]:
        for _ in range(3):
            tabla = tabla_aleatoria(n, bits, rng)
            m = sum(v == 0 for v in tabla)
            for k in range(4):
                assert exito_exacto(tabla, bits, k) == pytest.approx(
                    float(grover_exacto(2**n, m, k)), abs=1e-9
                )


def test_sin_marcados_y_todos_marcados():
    for k in range(4):
        assert exito_exacto([1, 2, 3, 1], 2, k) == pytest.approx(0.0, abs=1e-12)
        assert exito_exacto([0, 0, 0, 0], 2, k) == pytest.approx(1.0, abs=1e-12)


def test_el_registro_de_salida_vuelve_a_cero():
    tabla = [3, 0, 2, 1]
    sv = Statevector(circuito_grover(tabla, 2, 2, medir=False))
    assert sv.probabilities(qargs=[2, 3])[0] == pytest.approx(1.0, abs=1e-12)


def test_muestreo_reproducible_y_cercano():
    tabla = [3, 0, 2, 1]
    a = exito_muestreado(tabla, 2, 1, 4096, 7)
    assert a == exito_muestreado(tabla, 2, 1, 4096, 7)
    assert a == pytest.approx(exito_exacto(tabla, 2, 1), abs=0.03)


def test_ruido_cero_igual_a_ideal_y_ruido_alto_degrada():
    tabla = [3, 0, 2, 1]
    assert exito_muestreado(
        tabla, 2, 1, 2048, 11, ruido=modelo_ruido(0.0)
    ) == pytest.approx(1.0, abs=0.03)
    assert exito_muestreado(tabla, 2, 1, 2048, 11, ruido=modelo_ruido(0.05)) < 0.9


def test_tabla_de_un_bit_de_entrada_y_de_salida():
    # Cubre la Z multicontrolada de un solo cúbit en la difusión y en la fase.
    for k in range(4):
        assert exito_exacto([0, 1], 1, k) == pytest.approx(
            float(grover_exacto(2, 1, k)), abs=1e-12
        )


@pytest.mark.parametrize(
    "tabla, bits, iteraciones",
    [
        ([0], 2, 1),
        ([0, 1, 2], 2, 1),
        ([0, 4], 2, 1),
        ([0, -1], 2, 1),
        ([0, 0], 0, 1),
        ([0, 1], 1, -1),
    ],
)
def test_entradas_invalidas(tabla, bits, iteraciones):
    with pytest.raises(ValueError):
        circuito_grover(tabla, bits, iteraciones, medir=False)


def test_disparos_invalidos():
    with pytest.raises(ValueError):
        exito_muestreado([0, 1], 1, 1, 0, 7)
