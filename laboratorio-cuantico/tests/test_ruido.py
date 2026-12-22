import pytest
from qiskit import QuantumCircuit

from labcuantico.ruido import BASE, conteo_cx, ejecutar_conteos, modelo_ruido, transpilar


def test_nivel_cero_es_ideal():
    assert modelo_ruido(0.0).is_ideal()


def test_nivel_positivo_afecta_cx():
    assert "cx" in modelo_ruido(1e-3).noise_instructions


def test_rango_invalido():
    for p in (-0.1, 1.0):
        with pytest.raises(ValueError):
            modelo_ruido(p)


def test_transpilar_a_la_base_y_contar_cx():
    qc = QuantumCircuit(2)
    qc.cx(0, 1)
    qc.h(0)
    qc.cx(0, 1)
    t = transpilar(qc, 1)
    assert set(t.count_ops()) <= set(BASE) and conteo_cx(t) == 2


def test_ejecutar_conteos():
    qc = QuantumCircuit(1, 1)
    qc.x(0)
    qc.measure(0, 0)
    for ruido in (None, modelo_ruido(0.0)):
        assert ejecutar_conteos(qc, 100, 1, ruido) == {"1": 100}
    con_ruido = modelo_ruido(0.05)
    assert ejecutar_conteos(qc, 1000, 3, con_ruido) == ejecutar_conteos(qc, 1000, 3, con_ruido)
