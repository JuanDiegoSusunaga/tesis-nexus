"""E3: efecto del ruido sobre circuitos pequeños de Shor y de Grover."""

import copy
from collections.abc import Callable
from pathlib import Path

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt
import numpy as np
from qiskit import QuantumCircuit
from qiskit_aer.noise import NoiseModel

from labcuantico.experimentos.comun import ejecutar_experimento
from labcuantico.grover import circuito_grover, exito_muestreado, tabla_aleatoria
from labcuantico.registro import metadatos
from labcuantico.ruido import conteo_cx, modelo_ruido, transpilar
from labcuantico.shor import circuito_orden, exito_muestreado_shor
from labcuantico.teoria import grover_promedio

CONFIG_COMPLETA = {
    "niveles": [0.0, 1e-4, 1e-3, 1e-2],
    "shor": [[15, 7, 8]],
    "grover": [[2, 2], [4, 4]],
    # Con ruido no cabe en el límite de 10 minutos: solo se mide su circuito.
    "grover_sin_simular": [6, 6],
    "tablas": 10,
    "disparos": 1024,
    "semilla": 20261222,
}
CONFIG_RAPIDA = {
    "niveles": [0.0, 1e-2],
    "shor": [[15, 7, 8]],
    "grover": [[2, 2]],
    "tablas": 2,
    "disparos": 64,
    "semilla": 20261222,
}

ITERACIONES_MAXIMAS = 6

LIMITES = [
    "Modelos de ruido genéricos, no la calibración de un equipo concreto.",
    "El circuito de Shor viene de una síntesis genérica de permutaciones; "
    "un circuito optimizado tendría menos puertas.",
]


def _elegir_k(n_entrada: int, bits: int) -> int:
    """Iteraciones con mayor éxito teórico promedio; en empate, las menos."""
    return max(
        range(ITERACIONES_MAXIMAS + 1),
        key=lambda k: grover_promedio(2**n_entrada, bits, k),
    )


def _costo(circuitos: list[QuantumCircuit], semilla: int) -> dict:
    """Puertas cx y profundidad medias de los circuitos ya transpilados."""
    compilados = [transpilar(circuito, semilla) for circuito in circuitos]
    return {
        "cx": round(float(np.mean([conteo_cx(c) for c in compilados]))),
        "profundidad": round(float(np.mean([c.depth() for c in compilados]))),
    }


def _filas(
    caso: str,
    costo: dict,
    niveles: list[float],
    medir: Callable[[NoiseModel], float],
) -> list[dict]:
    """Una fila por nivel de ruido, con el éxito del nivel 0 como referencia."""
    exitos = {p2: medir(modelo_ruido(p2)) for p2 in niveles}
    return [
        {
            "caso": caso,
            "nivel_p2": p2,
            "p1": p2 / 10,
            "lectura": p2,
            **costo,
            "exito": exito,
            "exito_ideal": exitos[0],
        }
        for p2, exito in exitos.items()
    ]


def _caso_shor(N: int, a: int, t: int, config: dict) -> list[dict]:
    semilla = config["semilla"]

    def medir(ruido: NoiseModel) -> float:
        return exito_muestreado_shor(a, N, t, config["disparos"], semilla, ruido)["factor"]

    costo = _costo([circuito_orden(a, N, t, medir=True)], semilla)
    return _filas(f"shor N={N} a={a}", costo, config["niveles"], medir)


def _circuitos_grover(tablas: list[list[int]], bits: int, k: int) -> list[QuantumCircuit]:
    return [circuito_grover(tabla, bits, k, medir=True) for tabla in tablas]


def _caso_grover(
    n_entrada: int, bits: int, tablas: list[list[int]], config: dict
) -> list[dict]:
    semilla = config["semilla"]
    k = _elegir_k(n_entrada, bits)

    def medir(ruido: NoiseModel) -> float:
        return float(
            np.mean(
                [
                    exito_muestreado(tabla, bits, k, config["disparos"], semilla, ruido)
                    for tabla in tablas
                ]
            )
        )

    costo = _costo(_circuitos_grover(tablas, bits, k), semilla)
    return _filas(f"grover n={n_entrada} bits={bits} k={k}", costo, config["niveles"], medir)


def ejecutar(config: dict) -> dict:
    """Mide el éxito de cada caso de Shor y Grover en cada nivel de ruido p2."""
    if 0.0 not in config["niveles"]:
        raise ValueError("Los niveles de ruido deben incluir el nivel 0, la referencia ideal")
    rng = np.random.default_rng(config["semilla"])

    def tablas(n_entrada: int, bits: int) -> list[list[int]]:
        return [tabla_aleatoria(n_entrada, bits, rng) for _ in range(config["tablas"])]

    filas = []
    for N, a, t in config["shor"]:
        filas.extend(_caso_shor(N, a, t, config))
    for n_entrada, bits in config["grover"]:
        filas.extend(_caso_grover(n_entrada, bits, tablas(n_entrada, bits), config))
    datos = {
        "experimento": "E3-Ruido",
        "metadatos": metadatos(config["semilla"]),
        "config": copy.deepcopy(config),
        "filas": filas,
        "limites": list(LIMITES),
    }
    if "grover_sin_simular" in config:
        n_entrada, bits = config["grover_sin_simular"]
        k = _elegir_k(n_entrada, bits)
        circuitos = _circuitos_grover(tablas(n_entrada, bits), bits, k)
        costo = _costo(circuitos, config["semilla"])
        datos["costo_no_simulado"] = {"n_entrada": n_entrada, "bits": bits, "k": k, **costo}
        datos["limites"].append(
            f"El caso Grover n={n_entrada} bits={bits} ({2**n_entrada} entradas) no se "
            f"simuló con ruido por su tamaño: su circuito tiene en promedio {costo['cx']} "
            "puertas cx."
        )
    return datos


def _graficar(datos: dict, carpeta: Path) -> None:
    niveles = datos["config"]["niveles"]
    # Eje simbólico: los niveles se separan por igual y el 0 cabe junto a los demás.
    posiciones = range(len(niveles))
    figura, eje = plt.subplots(figsize=(8, 4.5), layout="constrained")
    for caso in dict.fromkeys(f["caso"] for f in datos["filas"]):
        exitos = [f["exito"] for f in datos["filas"] if f["caso"] == caso]
        eje.plot(posiciones, exitos, "o-", label=caso)
    eje.set_xticks(
        posiciones,
        ["0" if p2 == 0 else f"{p2:.0e}".replace("e-0", "e-") for p2 in niveles],
    )
    eje.set_ylim(0, 1)
    eje.set_xlabel("Nivel de ruido p2")
    eje.set_ylabel("Probabilidad de éxito")
    eje.legend()
    for extension in ("png", "svg"):
        figura.savefig(carpeta / f"E3-ruido.{extension}", dpi=150)
    plt.close(figura)


def main(argv: list[str] | None = None) -> int:
    return ejecutar_experimento(
        argv, __doc__, CONFIG_COMPLETA, CONFIG_RAPIDA, ejecutar, _graficar
    )


if __name__ == "__main__":
    raise SystemExit(main())
