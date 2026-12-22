"""Modelos de ruido del simulador y transpilación a la base física."""
from qiskit import QuantumCircuit, transpile
from qiskit_aer import AerSimulator
from qiskit_aer.noise import NoiseModel, ReadoutError, depolarizing_error

BASE = ["cx", "rz", "sx", "x"]


def modelo_ruido(p2: float) -> NoiseModel:
    """Despolarización p2 en cx, p2/10 en sx y x, y error de lectura p2.

    La puerta rz no lleva error. Con p2 = 0 el modelo queda ideal.
    """
    if not 0 <= p2 < 1:
        raise ValueError("El nivel de ruido p2 debe estar en el intervalo [0, 1)")
    modelo = NoiseModel()
    if p2 == 0:
        return modelo
    modelo.add_all_qubit_quantum_error(depolarizing_error(p2, 2), ["cx"])
    modelo.add_all_qubit_quantum_error(depolarizing_error(p2 / 10, 1), ["sx", "x"])
    modelo.add_all_qubit_readout_error(ReadoutError([[1 - p2, p2], [p2, 1 - p2]]))
    return modelo


def transpilar(circuito: QuantumCircuit, semilla: int) -> QuantumCircuit:
    """Lleva el circuito a la base BASE de forma reproducible."""
    # El nivel 1 se mantiene fijo: niveles mayores cancelan puertas cx.
    return transpile(
        circuito, basis_gates=BASE, optimization_level=1, seed_transpiler=semilla
    )


def conteo_cx(circuito: QuantumCircuit) -> int:
    """Número de puertas cx del circuito."""
    return circuito.count_ops().get("cx", 0)


def ejecutar_conteos(
    circuito: QuantumCircuit,
    disparos: int,
    semilla: int,
    ruido: NoiseModel | None = None,
) -> dict[str, int]:
    """Transpila según haya ruido o no, ejecuta en Aer y devuelve los conteos."""
    if ruido is None:
        simulador = AerSimulator()
        compilado = transpile(circuito, simulador, seed_transpiler=semilla)
    else:
        simulador = AerSimulator(noise_model=ruido)
        compilado = transpilar(circuito, semilla)
    resultado = simulador.run(compilado, shots=disparos, seed_simulator=semilla).result()
    return resultado.get_counts()
