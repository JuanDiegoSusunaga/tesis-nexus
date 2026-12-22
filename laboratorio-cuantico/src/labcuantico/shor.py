"""Búsqueda de orden y factorización con el algoritmo de Shor para N <= 63."""
from collections.abc import Iterable
from fractions import Fraction
from math import gcd

import numpy as np
from qiskit import ClassicalRegister, QuantumCircuit, QuantumRegister
from qiskit.circuit.library import QFTGate, UnitaryGate
from qiskit.quantum_info import Statevector
from qiskit_aer.noise import NoiseModel

from labcuantico.ruido import ejecutar_conteos

N_MAXIMO = 63


def validar(a: int, N: int) -> None:
    """Lanza ValueError si (a, N) no es un caso válido de búsqueda de orden."""
    if N < 3:
        raise ValueError("N debe ser al menos 3")
    if N > N_MAXIMO:
        raise ValueError(f"N no puede superar {N_MAXIMO}")
    if N % 2 == 0:
        raise ValueError("N debe ser impar")
    primo = next(d for d in range(3, N + 1, 2) if N % d == 0)
    resto = N
    while resto % primo == 0:
        resto //= primo
    if resto == 1:
        raise ValueError("N no puede ser primo ni potencia de un primo")
    if not 2 <= a <= N - 1:
        raise ValueError("a debe estar entre 2 y N - 1")
    if gcd(a, N) != 1:
        raise ValueError("a y N deben ser coprimos")


def _validar_t(t: int) -> None:
    if t < 1:
        raise ValueError("El registro de conteo necesita al menos un cúbit")


def orden_multiplicativo(a: int, N: int) -> int:
    """Menor r > 0 con a**r = 1 (mod N), calculado clásicamente."""
    validar(a, N)
    r, potencia = 1, a
    while potencia != 1:
        potencia = potencia * a % N
        r += 1
    return r


def matriz_multiplicacion(a: int, N: int, n: int) -> np.ndarray:
    """Permutación y -> a*y mod N en n cúbits; identidad para y >= N."""
    if N > 2**n:
        raise ValueError("N no cabe en el número de cúbits indicado")
    if gcd(a, N) != 1:
        raise ValueError("a y N deben ser coprimos")
    matriz = np.zeros((2**n, 2**n))
    for y in range(2**n):
        matriz[a * y % N if y < N else y, y] = 1
    return matriz


def _controlada(permutacion: np.ndarray) -> np.ndarray:
    """Versión controlada, con el control en el cúbit menos significativo."""
    dimension = len(permutacion)
    matriz = np.zeros((2 * dimension, 2 * dimension))
    matriz[0::2, 0::2] = np.eye(dimension)
    matriz[1::2, 1::2] = permutacion
    return matriz


def circuito_orden(
    a: int, N: int, t: int | None = None, medir: bool = True
) -> QuantumCircuit:
    """Estimación de fase de y -> a*y mod N; por defecto t = 2 * N.bit_length()."""
    validar(a, N)
    n = N.bit_length()
    if t is None:
        t = 2 * n
    _validar_t(t)
    conteo = QuantumRegister(t, "conteo")
    trabajo = QuantumRegister(n, "trabajo")
    circuito = QuantumCircuit(conteo, trabajo)
    circuito.x(trabajo[0])
    circuito.h(conteo)
    for j in range(t):
        matriz = matriz_multiplicacion(pow(a, 2**j, N), N, n)
        circuito.append(UnitaryGate(_controlada(matriz)), [conteo[j], *trabajo])
    circuito.append(QFTGate(t).inverse(), conteo[:])
    if medir:
        c = ClassicalRegister(t, "c")
        circuito.add_register(c)
        circuito.measure(conteo, c)
    return circuito


def orden_candidata(x: int, t: int, a: int, N: int) -> int | None:
    """Orden que sugiere la medida x por fracciones continuas, si es válido."""
    # No se prueban múltiplos de r: sería buscar el orden clásicamente.
    r = Fraction(x, 2**t).limit_denominator(N).denominator
    return r if pow(a, r, N) == 1 else None


def factores_desde_orden(a: int, N: int, r: int) -> tuple[int, int] | None:
    """Factores no triviales de N a partir del orden r de a, si los da."""
    if r % 2:
        return None
    raiz = pow(a, r // 2, N)
    if raiz == N - 1:
        return None
    p, q = sorted((gcd(raiz - 1, N), gcd(raiz + 1, N)))
    if p in (1, N) or q in (1, N):
        return None
    return p, q


def _tasas(pesos: Iterable[tuple[int, float]], a: int, N: int, t: int) -> dict:
    """Peso de las x que dan el orden real y de las que dan factores."""
    real = orden_multiplicativo(a, N)
    orden = factor = 0.0
    for x, peso in pesos:
        r = orden_candidata(x, t, a, N)
        if r == real:
            orden += peso
        if r is not None and factores_desde_orden(a, N, r) is not None:
            factor += peso
    return {"orden": float(orden), "factor": float(factor)}


def probabilidades_exactas(a: int, N: int, t: int) -> dict:
    """Probabilidades sin ruido de hallar el orden y de obtener factores."""
    circuito = circuito_orden(a, N, t, medir=False)
    probabilidades = Statevector(circuito).probabilities(qargs=list(range(t)))
    return _tasas(enumerate(probabilidades), a, N, t)


def muestrear_orden(
    a: int,
    N: int,
    t: int,
    disparos: int,
    semilla: int,
    ruido: NoiseModel | None = None,
) -> dict[int, int]:
    """Conteos {x: veces} del registro de conteo medido en el simulador."""
    if disparos < 1:
        raise ValueError("Se necesita al menos un disparo")
    circuito = circuito_orden(a, N, t, medir=True)
    conteos = ejecutar_conteos(circuito, disparos, semilla, ruido)
    return {int(clave, 2): veces for clave, veces in conteos.items()}


def tasas_desde_conteos(conteos: dict[int, int], a: int, N: int, t: int) -> dict:
    """Fracciones de disparos que hallan el orden y que dan factores."""
    validar(a, N)
    _validar_t(t)
    disparos = sum(conteos.values())
    if disparos < 1:
        raise ValueError("Se necesita al menos un disparo")
    tasas = _tasas(conteos.items(), a, N, t)
    return {clave: valor / disparos for clave, valor in tasas.items()}


def exito_muestreado_shor(
    a: int,
    N: int,
    t: int,
    disparos: int,
    semilla: int,
    ruido: NoiseModel | None = None,
) -> dict:
    """Igual que probabilidades_exactas, estimado a partir de los conteos."""
    conteos = muestrear_orden(a, N, t, disparos, semilla, ruido)
    return tasas_desde_conteos(conteos, a, N, t)
