from fractions import Fraction

import pytest

from labcuantico.registro import crear_salida, escribir_json, fraccion, metadatos


def test_crear_salida_rechaza_carpeta_existente(tmp_path):
    destino = tmp_path / "E1"
    crear_salida(destino)
    (destino / "previo.txt").write_text("conservar", encoding="utf-8")
    with pytest.raises(FileExistsError):
        crear_salida(destino)
    assert (destino / "previo.txt").read_text(encoding="utf-8") == "conservar"


def test_escribir_json_exclusivo_utf8_y_lf(tmp_path):
    ruta = tmp_path / "r.json"
    escribir_json(ruta, {"texto": "ñ"})
    assert ruta.read_bytes() == '{\n  "texto": "ñ"\n}\n'.encode("utf-8")
    with pytest.raises(FileExistsError):
        escribir_json(ruta, {"otro": 1})


def test_fraccion_conserva_enteros_grandes():
    f = Fraction(2135622663783617341, 4611686018427387904)
    assert fraccion(f) == {"numerador": "2135622663783617341",
                           "denominador": "4611686018427387904", "valor": float(f)}


def test_metadatos_registran_semilla_y_versiones():
    m = metadatos(20261222)
    assert set(m) == {"fecha_utc", "python", "qiskit", "qiskit_aer", "numpy", "plataforma", "semilla"}
    assert m["semilla"] == 20261222 and m["qiskit"].startswith("2.")
