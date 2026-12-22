# Laboratorio cuántico NEXUS

## Qué es

Laboratorio pequeño y reproducible, hecho con Qiskit, para acompañar la tesis NEXUS con fines académicos. Ejecuta tres experimentos en un simulador local, sin acceso a equipos cuánticos remotos:

1. E1, Shor: búsqueda de orden y factorización de N = 15 y N = 21.
2. E2, Grover y QROM: éxito de Grover sobre tablas aleatorias pequeñas frente a la cota QROM que usa la tesis.
3. E3, ruido: cuánto baja el éxito de Shor y de Grover con modelos de ruido genéricos.

Cada experimento guarda sus datos en JSON y sus gráficas en PNG y SVG. El análisis de cada uno está en la carpeta `informes`.

## Relación con la tesis

1. Origen: este laboratorio retoma el trabajo futuro «laboratorio cuántico con Qiskit», registrado en [PENDIENTES.md](../PENDIENTES.md).
2. QROM: E2 se conecta con la primera etapa del análisis QROM, en [QROM-2026-09-23](../Documentos/04-Administrativo-TG2/Avances/QROM-2026-09-23/).

Por ahora es trabajo complementario: no hace parte del cierre activo de TG2 ni de las afirmaciones del manuscrito. El laboratorio solo lee los archivos de la tesis.

## Requisitos

1. Gestor: [uv](https://docs.astral.sh/uv/).
2. Python: 3.12 o superior. Los resultados versionados se obtuvieron con Python 3.12.13 en Windows 11.
3. Librerías: Qiskit 2.6, Qiskit Aer 0.18, NumPy y Matplotlib. Las versiones exactas están fijadas en `uv.lock`.

## Instalación

Los comandos de esta guía se ejecutan desde la carpeta `laboratorio-cuantico/`.

```
uv sync
```

## Pruebas

```
uv run pytest
```

## Experimentos

La carpeta de salida no debe existir, pues los resultados nunca se sobrescriben. Los siguientes comandos escriben en `resultados/nueva-ejecucion`:

```
uv run python -m labcuantico.experimentos.e1_shor --salida resultados/nueva-ejecucion/E1-Shor
uv run python -m labcuantico.experimentos.e2_grover_qrom --salida resultados/nueva-ejecucion/E2-Grover-QROM
uv run python -m labcuantico.experimentos.e3_ruido --salida resultados/nueva-ejecucion/E3-Ruido
```

Con la opción `--rapido` se ejecuta una configuración reducida de prueba. En el equipo usado, la ejecución completa de E2 tardó 188 segundos y la de E3, 67 segundos.

## Resultados

Ejecución del 22 de diciembre de 2026, con la semilla 20261222.

| Experimento | Cifra principal | Informe | Datos |
|---|---|---|---|
| E1, Shor | Éxito exacto en obtener factores: 0,5000 con N = 15 y 0,3222 con N = 21 (muestreado: 0,5027 y 0,3291, con 4096 disparos) | [E1](informes/E1-Shor.md) | [JSON](resultados/2026-12-22/E1-Shor/resultados.json) |
| E2, Grover y QROM | El éxito teórico de las 21 filas queda en la cota QROM o por debajo (con k = 0 coinciden, y las medias de una muestra finita de tablas pueden superarla por fluctuación); con 64 entradas y 8 consultas, el éxito teórico es 0,5493 y la media simulada 0,5448 | [E2](informes/E2-Grover-QROM.md) | [JSON](resultados/2026-12-22/E2-Grover-QROM/resultados.json) |
| E3, ruido | Grover con 16 entradas: 0,5639 sin ruido, 0,1395 con p2 = 10^-3 y 0,0607 con p2 = 10^-2 | [E3](informes/E3-Ruido.md) | [JSON](resultados/2026-12-22/E3-Ruido/resultados.json) |

En E3, Grover con ruido se simuló solo con 4 y 16 entradas, y Shor solo con N = 15. El caso de 64 entradas era demasiado grande para el límite de tiempo (54.828 puertas cx en promedio); su costo queda registrado en `costo_no_simulado`.

En E2, la media simulada es exacta: se calcula sobre el vector de estado de Aer en cada una de las 200 tablas. La columna muestreada de `resultados.json` y del informe E2 usa solo las primeras 20 tablas; con 64 entradas queda muy por debajo del valor teórico (0,1262 frente a 0,5493 con 8 consultas). El [informe E2](informes/E2-Grover-QROM.md) explica por qué.

## Qué no demuestra

Son simulaciones clásicas de tamaño de juguete. No prueban la seguridad de ML-DSA, de los STARK ni de la cota QROM, y tampoco son evidencia de que las claves reales estén hoy en riesgo.

1. E1: no es un ataque a claves reales. La exponenciación modular usa permutaciones compiladas para N = 15 y N = 21, que no escalan ni representan el costo de un circuito de Shor real.
2. E2: ilustra la cota en tamaños pequeños, donde vale 1 en la mayoría de las filas. No cubre la omisión de parejas incorrectas (β^S), que sigue abierta, ni dice nada sobre SHA3 real, pues el oráculo es una tabla aleatoria.
3. E3: usa modelos de ruido genéricos, no la calibración de un equipo concreto. El circuito de Shor viene de una síntesis genérica de permutaciones, y uno optimizado tendría menos puertas.
4. Escala real: las estimaciones citadas en los informes son publicadas, no mediciones propias, y suponen hardware tolerante a fallos que aún no existe, con corrección de errores. Este laboratorio no aplica ninguna corrección de errores.

## Estructura de carpetas

```
docs/diseno/        Diseño del laboratorio
informes/           Un informe por experimento
resultados/         JSON y gráficas de cada ejecución, por fecha
src/labcuantico/    Registro, teoría exacta, ruido, Grover y Shor
  experimentos/     Un módulo por experimento y el flujo común de salida
tests/              Pruebas y datos de referencia tomados de la tesis
```
