import json

import pytest

from labcuantico.experimentos.e1_shor import CONFIG_RAPIDA, ejecutar, main


def test_e1_rapido_escribe_en_ruta_con_espacios(tmp_path):
    salida = tmp_path / "salida con espacio ñ"
    assert main(["--salida", str(salida), "--rapido"]) == 0
    datos = json.loads((salida / "resultados.json").read_text(encoding="utf-8"))
    assert datos["experimento"] == "E1-Shor" and len(datos["limites"]) == 3
    assert datos["casos"][0]["exito_exacto"]["orden"] == pytest.approx(0.5, abs=1e-9)
    assert (salida / "E1-histogramas.png").exists() and (salida / "E1-histogramas.svg").exists()


def test_e1_reproducible():
    a, b = ejecutar(CONFIG_RAPIDA), ejecutar(CONFIG_RAPIDA)
    a["metadatos"].pop("fecha_utc")
    b["metadatos"].pop("fecha_utc")
    assert a == b
