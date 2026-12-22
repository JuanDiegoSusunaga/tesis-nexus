"""E1: búsqueda de orden de Shor para N = 15 y 21, frente a las cifras de escala real."""

from pathlib import Path

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt

from labcuantico.experimentos.comun import ejecutar_experimento
from labcuantico.registro import metadatos
from labcuantico.shor import (
    factores_desde_orden,
    muestrear_orden,
    orden_multiplicativo,
    probabilidades_exactas,
    tasas_desde_conteos,
)

CONFIG_COMPLETA = {
    "casos": [[15, 7, 8], [21, 2, 10]],
    "disparos": 4096,
    "semilla": 20261222,
}
CONFIG_RAPIDA = {"casos": [[15, 7, 8]], "disparos": 256, "semilla": 20261222}

ESCALA_REAL = {
    "problema": "Logaritmo discreto en curvas de 256 bits (como secp256k1, usada en ECDSA)",
    "recursos_logicos": {
        "cubits_logicos": "entre 1.200 y 1.450",
        "puertas_toffoli": "entre 70 y 90 millones",
    },
    "superconductores": {
        "tasa_de_error": "10^-3",
        "cubits_fisicos": "menos de medio millón",
        "tiempo": "del orden de minutos",
        "cita": "BZG+26, PRX Quantum 7, 031001, 2026",
    },
    "iones_atrapados": {
        "cubits_fisicos": "19.397",
        "tiempo": "unos 26 días",
        "cita": "HTY+26, IACR ePrint 2026/1916",
    },
}

LIMITES = [
    "Simulación clásica de circuitos pequeños; no es un ataque a claves reales.",
    "La exponenciación modular usa permutaciones compiladas para N = 15 y 21; "
    "no escala ni representa el costo de un circuito de Shor real.",
    "Las cifras de escala real son estimaciones publicadas, no mediciones propias.",
]


def _caso(N: int, a: int, t: int, disparos: int, semilla: int) -> dict:
    orden = orden_multiplicativo(a, N)
    factores = factores_desde_orden(a, N, orden)
    conteos = muestrear_orden(a, N, t, disparos, semilla)
    return {
        "N": N,
        "a": a,
        "t": t,
        "qubits": t + N.bit_length(),
        "orden": orden,
        "factores": None if factores is None else list(factores),
        "exito_exacto": probabilidades_exactas(a, N, t),
        "exito_muestreado": tasas_desde_conteos(conteos, a, N, t),
        "histograma": {str(x): conteos[x] for x in sorted(conteos)},
    }


def ejecutar(config: dict) -> dict:
    """Calcula las tasas exactas y muestreadas de cada caso [N, a, t]."""
    return {
        "experimento": "E1-Shor",
        "metadatos": metadatos(config["semilla"]),
        "config": config,
        "casos": [
            _caso(N, a, t, config["disparos"], config["semilla"])
            for N, a, t in config["casos"]
        ],
        "escala_real": ESCALA_REAL,
        "limites": LIMITES,
    }


def _graficar(datos: dict, carpeta: Path) -> None:
    casos = datos["casos"]
    figura, ejes = plt.subplots(
        len(casos), 1, figsize=(8, 3.5 * len(casos)), squeeze=False, layout="constrained"
    )
    for eje, caso in zip(ejes[:, 0], casos):
        valores = [int(x) for x in caso["histograma"]]
        eje.vlines(valores, 0, list(caso["histograma"].values()), linewidth=1.5)
        eje.set_xlim(-0.02 * 2 ** caso["t"], 2 ** caso["t"])
        eje.set_ylim(bottom=0)
        eje.set_xlabel("Valor medido x")
        eje.set_ylabel("Conteo")
        eje.set_title(f"N = {caso['N']}, a = {caso['a']}, t = {caso['t']}")
    for extension in ("png", "svg"):
        figura.savefig(carpeta / f"E1-histogramas.{extension}", dpi=150)
    plt.close(figura)


def main(argv: list[str] | None = None) -> int:
    return ejecutar_experimento(
        argv, __doc__, CONFIG_COMPLETA, CONFIG_RAPIDA, ejecutar, _graficar
    )


if __name__ == "__main__":
    raise SystemExit(main())
