"""Circuitos de Grover con un oráculo de tabla y dos consultas por iteración."""
import numpy as np
from qiskit import ClassicalRegister, QuantumCircuit, QuantumRegister
from qiskit_aer import AerSimulator
from qiskit_aer.noise import NoiseModel

from labcuantico.ruido import ejecutar_conteos


def tabla_aleatoria(n_entrada: int, bits: int, rng: np.random.Generator) -> list[int]:
    """Tabla de 2**n_entrada valores uniformes en [0, 2**bits)."""
    return rng.integers(0, 2**bits, size=2**n_entrada).tolist()


def _validar_tabla(tabla: list[int], bits: int, iteraciones: int) -> None:
    if len(tabla) < 2 or len(tabla) & (len(tabla) - 1):
        raise ValueError("La tabla debe tener una potencia de 2 (al menos 2) de entradas")
    if bits < 1:
        raise ValueError("Se necesita al menos un bit de salida")
    if any(not 0 <= valor < 2**bits for valor in tabla):
        raise ValueError("Los valores de la tabla deben estar en [0, 2**bits)")
    if iteraciones < 0:
        raise ValueError("El número de iteraciones no puede ser negativo")


def _z_multicontrolada(circuito: QuantumCircuit, registro: QuantumRegister) -> None:
    """Cambia la fase del estado con todos los cúbits del registro en 1."""
    if len(registro) == 1:
        circuito.z(registro[0])
        return
    circuito.h(registro[-1])
    circuito.mcx(registro[:-1], registro[-1])
    circuito.h(registro[-1])


def _consulta(
    circuito: QuantumCircuit, tabla: list[int], x: QuantumRegister, h: QuantumRegister
) -> None:
    """Oráculo XOR: |x>|y> pasa a |x>|y XOR tabla[x]>."""
    for x0, valor in enumerate(tabla):
        if valor == 0:
            continue
        ceros = [x[i] for i in range(len(x)) if not x0 >> i & 1]
        if ceros:
            circuito.x(ceros)
        for j in range(len(h)):
            if valor >> j & 1:
                circuito.mcx(x[:], h[j])
        if ceros:
            circuito.x(ceros)


def _fase_cero(circuito: QuantumCircuit, h: QuantumRegister) -> None:
    """Cambia la fase del estado con el registro de salida en cero."""
    circuito.x(h)
    _z_multicontrolada(circuito, h)
    circuito.x(h)


def _difusion(circuito: QuantumCircuit, x: QuantumRegister) -> None:
    """Inversión respecto a la media sobre el registro de entrada."""
    circuito.h(x)
    circuito.x(x)
    _z_multicontrolada(circuito, x)
    circuito.x(x)
    circuito.h(x)


def circuito_grover(
    tabla: list[int], bits: int, iteraciones: int, medir: bool
) -> QuantumCircuit:
    """Grover que marca las x con tabla[x] == 0; si medir, mide x en c."""
    _validar_tabla(tabla, bits, iteraciones)
    x = QuantumRegister(len(tabla).bit_length() - 1, "x")
    h = QuantumRegister(bits, "h")
    circuito = QuantumCircuit(x, h)
    circuito.h(x)
    for _ in range(iteraciones):
        _consulta(circuito, tabla, x, h)
        _fase_cero(circuito, h)
        _consulta(circuito, tabla, x, h)  # descalcula h
        _difusion(circuito, x)
    if medir:
        c = ClassicalRegister(len(x), "c")
        circuito.add_register(c)
        circuito.measure(x, c)
    return circuito


def exito_exacto(tabla: list[int], bits: int, iteraciones: int) -> float:
    """Probabilidad exacta de medir una x con tabla[x] == 0."""
    circuito = circuito_grover(tabla, bits, iteraciones, medir=False)
    circuito.save_statevector()
    # Aer aplica mcx de forma nativa; Statevector(circuito) la descompone y
    # tarda segundos con 6 bits de entrada y 6 de salida.
    estado = AerSimulator(method="statevector").run(circuito).result().get_statevector()
    n_entrada = len(tabla).bit_length() - 1
    probabilidades = estado.probabilities(qargs=list(range(n_entrada)))
    return float(sum(p for p, valor in zip(probabilidades, tabla) if valor == 0))


def exito_muestreado(
    tabla: list[int],
    bits: int,
    iteraciones: int,
    disparos: int,
    semilla: int,
    ruido: NoiseModel | None = None,
) -> float:
    """Fracción de disparos del simulador que devuelven una x marcada."""
    if disparos < 1:
        raise ValueError("Se necesita al menos un disparo")
    circuito = circuito_grover(tabla, bits, iteraciones, medir=True)
    conteos = ejecutar_conteos(circuito, disparos, semilla, ruido)
    aciertos = sum(
        veces
        for clave, veces in conteos.items()
        if tabla[int(clave, 2)] == 0
    )
    return aciertos / disparos
