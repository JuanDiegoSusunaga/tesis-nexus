"""E2: éxito de Grover sobre tablas aleatorias frente a la cota QROM de la tesis."""

import copy
import json
from fractions import Fraction
from pathlib import Path

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt
import numpy as np

from labcuantico.experimentos.comun import ejecutar_experimento
from labcuantico.grover import exito_exacto, exito_muestreado, tabla_aleatoria
from labcuantico.registro import fraccion, metadatos
from labcuantico.teoria import cota_clasica, cota_qrom, grover_promedio

CONFIG_COMPLETA = {
    "configs": [[2, 2], [4, 4], [6, 6]],
    "iteraciones": [0, 1, 2, 3, 4, 5, 6],
    "tablas": 200,
    "tablas_muestreo": 20,
    "disparos": 1024,
    "semilla": 20261222,
}
CONFIG_RAPIDA = {
    "configs": [[2, 2]],
    "iteraciones": [0, 1],
    "tablas": 5,
    "tablas_muestreo": 2,
    "disparos": 128,
    "semilla": 20261222,
}

RUTA_TESIS = (
    Path(__file__).resolve().parents[3] / "tests" / "datos" / "busqueda_cuantica_tesis.json"
)
ITERACIONES_TESIS = 3

LIMITES = [
    "No demuestra la cota: la ilustra en tamaños pequeños.",
    "No cubre la omisión de parejas incorrectas (β^S), que sigue abierta.",
    "No dice nada sobre SHA3 real: el oráculo es una tabla aleatoria.",
]


def _valores_tesis() -> dict[tuple[int, int, int], Fraction]:
    """Éxito promedio exacto de la tesis, indexado por (N, bits, iteraciones)."""
    if not RUTA_TESIS.is_file():
        raise FileNotFoundError(f"Falta el archivo con los valores de la tesis: {RUTA_TESIS}")
    datos = json.loads(RUTA_TESIS.read_text(encoding="utf-8"))
    return {
        (f["N"], f["bits"], f["iteraciones"]): Fraction(
            int(f["exito_promedio"]["numerador"]), int(f["exito_promedio"]["denominador"])
        )
        for f in datos["busqueda_cuantica"]
    }


def _fila(
    n_entrada: int,
    bits: int,
    iteraciones: int,
    tablas: list[list[int]],
    config: dict,
    tesis: dict[tuple[int, int, int], Fraction],
) -> dict:
    N = 2**n_entrada
    consultas = 2 * iteraciones
    teorico = grover_promedio(N, bits, iteraciones)
    exitos = [exito_exacto(tabla, bits, iteraciones) for tabla in tablas]
    media = float(np.mean(exitos))
    error = float(np.std(exitos, ddof=1) / np.sqrt(len(exitos)))
    muestreados = [
        exito_muestreado(tabla, bits, iteraciones, config["disparos"], config["semilla"])
        for tabla in tablas[: config["tablas_muestreo"]]
    ]
    cuantica = cota_qrom(consultas, bits)
    coincide = None
    if iteraciones <= ITERACIONES_TESIS:
        coincide = teorico == tesis.get((N, bits, iteraciones))
    return {
        "n_entrada": n_entrada,
        "N": N,
        "bits": bits,
        "iteraciones": iteraciones,
        "consultas_H": consultas,
        "exito_teorico": fraccion(teorico),
        "exito_simulado_media": media,
        "error_estandar": error,
        "exito_muestreado_media": float(np.mean(muestreados)),
        "cota_qrom": fraccion(cuantica),
        "cota_clasica": fraccion(cota_clasica(consultas, bits)),
        "coincide_con_tesis": coincide,
        "dentro_de_3_errores": abs(media - float(teorico)) <= (3 * error if error else 1e-9),
        "bajo_cota": teorico <= cuantica,
    }


def ejecutar(config: dict) -> dict:
    """Compara cada configuración [n_entrada, bits] con la teoría y las cotas."""
    tesis = _valores_tesis()
    rng = np.random.default_rng(config["semilla"])
    filas = []
    for n_entrada, bits in config["configs"]:
        # Las mismas tablas se reutilizan para todos los números de iteraciones.
        tablas = [tabla_aleatoria(n_entrada, bits, rng) for _ in range(config["tablas"])]
        filas.extend(
            _fila(n_entrada, bits, k, tablas, config, tesis) for k in config["iteraciones"]
        )
    return {
        "experimento": "E2-Grover-QROM",
        "metadatos": metadatos(config["semilla"]),
        "config": copy.deepcopy(config),
        "filas": filas,
        "limites": list(LIMITES),
    }


def _graficar(datos: dict, carpeta: Path) -> None:
    filas = datos["filas"]
    configuraciones = list(dict.fromkeys((f["N"], f["bits"]) for f in filas))
    figura, ejes = plt.subplots(
        len(configuraciones),
        1,
        figsize=(8, 3.5 * len(configuraciones)),
        squeeze=False,
        layout="constrained",
    )
    for eje, (N, bits) in zip(ejes[:, 0], configuraciones):
        propias = [f for f in filas if (f["N"], f["bits"]) == (N, bits)]
        consultas = [f["consultas_H"] for f in propias]
        eje.plot(consultas, [f["exito_teorico"]["valor"] for f in propias], label="Teoría")
        eje.errorbar(
            consultas,
            [f["exito_simulado_media"] for f in propias],
            yerr=[f["error_estandar"] for f in propias],
            fmt="o",
            capsize=3,
            label="Media simulada ± ee",
        )
        eje.plot(
            consultas, [f["exito_muestreado_media"] for f in propias], "x", label="Muestreada"
        )
        eje.plot(consultas, [f["cota_qrom"]["valor"] for f in propias], "--", label="Cota QROM")
        eje.plot(
            consultas, [f["cota_clasica"]["valor"] for f in propias], ":", label="Cota clásica"
        )
        eje.set_ylim(0, 1)
        eje.set_xlabel("Consultas a H")
        eje.set_ylabel("Probabilidad de éxito")
        eje.set_title(f"N = {N}, bits = {bits}")
        eje.legend()
    for extension in ("png", "svg"):
        figura.savefig(carpeta / f"E2-cota-qrom.{extension}", dpi=150)
    plt.close(figura)


def main(argv: list[str] | None = None) -> int:
    return ejecutar_experimento(
        argv, __doc__, CONFIG_COMPLETA, CONFIG_RAPIDA, ejecutar, _graficar
    )


if __name__ == "__main__":
    raise SystemExit(main())
