import json

import pytest

from labcuantico.experimentos.e3_ruido import CONFIG_RAPIDA, ejecutar, main


def test_e3_rapido_escribe_en_ruta_con_espacios(tmp_path):
    salida = tmp_path / "salida con espacio ñ"
    assert main(["--salida", str(salida), "--rapido"]) == 0
    datos = json.loads((salida / "resultados.json").read_text(encoding="utf-8"))
    assert len(datos["filas"]) == 4
    assert all(f["cx"] > 0 for f in datos["filas"])
    assert (salida / "E3-ruido.png").exists()


def test_e3_reproducible():
    a, b = ejecutar(CONFIG_RAPIDA), ejecutar(CONFIG_RAPIDA)
    a["metadatos"].pop("fecha_utc")
    b["metadatos"].pop("fecha_utc")
    assert a == b


def test_e3_exige_el_nivel_sin_ruido():
    with pytest.raises(ValueError, match="nivel 0"):
        ejecutar({**CONFIG_RAPIDA, "niveles": [1e-2]})
