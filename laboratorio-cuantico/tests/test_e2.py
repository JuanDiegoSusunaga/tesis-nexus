import json
from pathlib import Path

import numpy as np

from labcuantico.experimentos.e2_grover_qrom import (
    CONFIG_COMPLETA,
    CONFIG_RAPIDA,
    ejecutar,
    main,
)
from labcuantico.grover import tabla_aleatoria
from labcuantico.teoria import grover_exacto

RESULTADOS_E2 = (
    Path(__file__).resolve().parents[1]
    / "resultados" / "2026-12-22" / "E2-Grover-QROM" / "resultados.json"
)


def test_e2_rapido_escribe_en_ruta_con_espacios(tmp_path):
    salida = tmp_path / "salida con espacio ñ"
    assert main(["--salida", str(salida), "--rapido"]) == 0
    datos = json.loads((salida / "resultados.json").read_text(encoding="utf-8"))
    assert len(datos["filas"]) == 2
    assert all(f["bajo_cota"] and f["coincide_con_tesis"] for f in datos["filas"])
    assert datos["filas"][0]["consultas_H"] == 0 and datos["filas"][1]["consultas_H"] == 2
    assert (salida / "E2-cota-qrom.png").exists()


def test_e2_reproducible():
    a, b = ejecutar(CONFIG_RAPIDA), ejecutar(CONFIG_RAPIDA)
    a["metadatos"].pop("fecha_utc")
    b["metadatos"].pop("fecha_utc")
    assert a == b


def test_e2_tablas_versionadas_explican_la_columna_muestreada():
    datos = json.loads(RESULTADOS_E2.read_text(encoding="utf-8"))
    rng = np.random.default_rng(CONFIG_COMPLETA["semilla"])
    # Mismo orden de generación que ejecutar(): por configuración, todas sus tablas.
    marcadas = {}
    for n_entrada, bits in CONFIG_COMPLETA["configs"]:
        tablas = [
            tabla_aleatoria(n_entrada, bits, rng) for _ in range(CONFIG_COMPLETA["tablas"])
        ]
        marcadas[2**n_entrada] = [tabla.count(0) for tabla in tablas]

    primeras = marcadas[64][: CONFIG_COMPLETA["tablas_muestreo"]]
    assert sum(primeras) == 9
    assert primeras.count(0) == 16

    filas = [f for f in datos["filas"] if f["N"] == 64]
    assert len(filas) == len(CONFIG_COMPLETA["iteraciones"])
    for fila in filas:
        exitos = [float(grover_exacto(64, m, fila["iteraciones"])) for m in marcadas[64]]
        assert abs(np.mean(exitos) - fila["exito_simulado_media"]) < 1e-9
        media_primeras = np.mean(exitos[: len(primeras)])
        assert abs(media_primeras - fila["exito_muestreado_media"]) < 0.005
