"""Flujo de línea de órdenes y salida que comparten los experimentos."""

import argparse
from collections.abc import Callable
from pathlib import Path

from labcuantico.registro import crear_salida, escribir_json


def ejecutar_experimento(
    argv: list[str] | None,
    descripcion: str,
    config_completa: dict,
    config_rapida: dict,
    ejecutar: Callable[[dict], dict],
    graficar: Callable[[dict, Path], None],
) -> int:
    """Ejecuta un experimento y deja su JSON y su figura en una carpeta nueva."""
    analizador = argparse.ArgumentParser(description=descripcion)
    analizador.add_argument(
        "--salida", type=Path, required=True, help="carpeta nueva para los resultados"
    )
    analizador.add_argument(
        "--rapido", action="store_true", help="configuración reducida de prueba"
    )
    args = analizador.parse_args(argv)
    carpeta = crear_salida(args.salida)
    datos = ejecutar(config_rapida if args.rapido else config_completa)
    escribir_json(carpeta / "resultados.json", datos)
    graficar(datos, carpeta)
    return 0
