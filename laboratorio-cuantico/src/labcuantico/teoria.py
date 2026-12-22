"""Teoría exacta de la búsqueda de Grover y cotas QROM y clásica, en fracciones."""
from fractions import Fraction
from math import comb


def _validar_busqueda(n: int, iteraciones: int) -> None:
    if n < 1 or n & (n - 1):
        raise ValueError("n debe ser una potencia de 2")
    if iteraciones < 0:
        raise ValueError("El número de iteraciones no puede ser negativo")


def _validar_cota(consultas: int, bits: int) -> None:
    if consultas < 0:
        raise ValueError("El número de consultas no puede ser negativo")
    if bits < 1:
        raise ValueError("Se necesita al menos un bit de salida")


def grover_exacto(n: int, marcados: int, iteraciones: int) -> Fraction:
    """Probabilidad de éxito con un número fijo de entradas marcadas."""
    _validar_busqueda(n, iteraciones)
    if not 0 <= marcados <= n:
        raise ValueError("El número de marcados debe estar entre 0 y n")
    # Amplitudes relativas a 1/sqrt(n) de las entradas marcadas y no marcadas.
    buena, mala = Fraction(1), Fraction(1)
    for _ in range(iteraciones):
        media = (-marcados * buena + (n - marcados) * mala) / n
        buena, mala = 2 * media + buena, 2 * media - mala
    return Fraction(marcados, n) * buena**2


def grover_promedio(n: int, bits: int, iteraciones: int) -> Fraction:
    """Éxito promedio sobre tablas aleatorias: el número de marcados es binomial."""
    _validar_busqueda(n, iteraciones)
    if bits < 1:
        raise ValueError("Se necesita al menos un bit de salida")
    p = Fraction(1, 2**bits)
    return sum(comb(n, m) * p**m * (1 - p) ** (n - m) * grover_exacto(n, m, iteraciones)
               for m in range(n + 1))


def cota_qrom(consultas: int, bits: int) -> Fraction:
    """Cota cuántica en el QROM: min(1, (2Q + 1)² / 2**bits)."""
    _validar_cota(consultas, bits)
    return min(Fraction(1), Fraction((2 * consultas + 1) ** 2, 2**bits))


def cota_clasica(consultas: int, bits: int) -> Fraction:
    """Cota clásica: min(1, (Q + 1) / 2**bits)."""
    _validar_cota(consultas, bits)
    return min(Fraction(1), Fraction(consultas + 1, 2**bits))
