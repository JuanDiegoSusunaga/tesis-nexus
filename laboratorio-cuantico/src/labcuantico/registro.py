"""Registro reproducible de resultados: metadatos, fracciones y escritura sin sobrescribir."""

import json
import platform
from datetime import datetime, timezone
from fractions import Fraction
from importlib.metadata import version
from pathlib import Path


def metadatos(semilla: int) -> dict:
    """Describe el entorno de una ejecución: fecha, versiones, plataforma y semilla."""
    return {
        "fecha_utc": datetime.now(timezone.utc).isoformat(),
        "python": platform.python_version(),
        "qiskit": version("qiskit"),
        "qiskit_aer": version("qiskit-aer"),
        "numpy": version("numpy"),
        "plataforma": platform.platform(),
        "semilla": semilla,
    }


def fraccion(valor: Fraction) -> dict:
    """Serializa una fracción sin perder precisión, con su aproximación decimal."""
    return {
        "numerador": str(valor.numerator),
        "denominador": str(valor.denominator),
        "valor": float(valor),
    }


def crear_salida(carpeta: Path) -> Path:
    """Crea la carpeta de una ejecución; lanza FileExistsError si ya existe."""
    carpeta.mkdir(parents=True, exist_ok=False)
    return carpeta


def escribir_json(ruta: Path, datos: dict) -> None:
    """Escribe un JSON nuevo en UTF-8 con LF; lanza FileExistsError si ya existe."""
    with open(ruta, "x", encoding="utf-8", newline="\n") as archivo:
        json.dump(datos, archivo, ensure_ascii=False, indent=2)
        archivo.write("\n")
