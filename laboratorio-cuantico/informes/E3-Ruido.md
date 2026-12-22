# E3: efecto del ruido

## Qué se hizo

Este experimento repite circuitos pequeños de Shor y de Grover en simulador, con modelos de ruido genéricos de intensidad creciente, y mide cuánto baja la probabilidad de éxito.

1. Niveles de ruido: p2 = 0, 10^-4, 10^-3 y 10^-2. En cada nivel hay despolarización p2 en las puertas cx, despolarización p2/10 en las puertas sx y x, y error de lectura p2.
2. Shor: N = 15, a = 7, con 8 cúbits de conteo. El éxito es la fracción de disparos que dan factores de 15.
3. Grover: tablas de 4 y 16 entradas (n = 2 y n = 4 bits de entrada), con salidas de 2 y 4 bits. El éxito es la media sobre 10 tablas aleatorias de la fracción de disparos que devuelven una entrada marcada.
4. Iteraciones de Grover: k es el valor entre 0 y 6 con mayor éxito teórico promedio (en empate, el menor). Resultó k = 1 con 4 entradas y k = 2 con 16.
5. Muestreo: 1024 disparos por circuito y nivel, con la semilla 20261222.
6. Tamaño del circuito: puertas cx y profundidad del circuito transpilado a la base cx, rz, sx y x. En Grover son la media de las 10 tablas, redondeada al entero; en Shor, las del único circuito.
7. Entorno: Python 3.12.13, Qiskit 2.6.3, Qiskit Aer 0.18.4 y NumPy 2.5.5.

Dos casos quedan fuera de la simulación con ruido:

1. Shor con N = 21: con la síntesis genérica tendría unas 19 veces más puertas cx (10.145 frente a 539, cálculo aparte) y se estimó que no cabría en el límite de tiempo previsto.
2. Grover con 64 entradas (n = 6, 6 bits, k = 4): su circuito tiene en promedio 54.828 puertas cx y profundidad 154.441. En la medición previa, una sola tabla con p2 = 10^-3 no terminó en 590 segundos, por lo que la ejecución completa habría superado el límite de 10 minutos.

Los datos completos están en `resultados/2026-12-22/E3-Ruido/resultados.json`.

## Resultados

| Caso | cx | Profundidad | p2 = 0 | p2 = 10^-4 | p2 = 10^-3 | p2 = 10^-2 |
|---|---|---|---|---|---|---|
| Grover, 4 entradas, k = 1 | 52 | 99 | 0,5976 | 0,5952 | 0,5751 | 0,4348 |
| Shor, N = 15, a = 7 | 539 | 1.936 | 0,5293 | 0,4639 | 0,4170 | 0,2754 |
| Grover, 16 entradas, k = 2 | 2.573 | 6.886 | 0,5639 | 0,4752 | 0,1395 | 0,0607 |

Las columnas de p2 muestran la probabilidad de éxito. La de p2 = 0 es el valor ideal de cada caso (`exito_ideal`) y se obtiene con los mismos disparos y tablas, por lo que difiere del promedio teórico sobre todas las tablas.

Gráficas: [PNG](../resultados/2026-12-22/E3-Ruido/E3-ruido.png) y [SVG](../resultados/2026-12-22/E3-Ruido/E3-ruido.svg).

## Lectura

1. Tamaño del circuito: el daño crece con el número de puertas. Con p2 = 10^-3, Grover de 4 entradas (52 cx) conserva el 96 % de su éxito ideal, Shor (539 cx) el 79 % y Grover de 16 entradas (2.573 cx) el 25 %.
2. Grover de 16 entradas: con p2 = 10^-2 queda en 0,0607, al nivel de elegir una entrada al azar (1/16 = 0,0625 en promedio sobre las tablas). El algoritmo ya no aporta ventaja.
3. Shor: con p2 = 10^-2 queda en 0,2754. Como referencia, una medida uniformemente al azar de los 8 cúbits de conteo daría factores en el 8,6 % de los casos (cálculo aparte, fuera de `resultados.json`).
4. Nivel 10^-3: es la tasa de error que la tesis cita de BZG+26 para hardware superconductor (menos de medio millón de cúbits físicos y una ejecución del orden de minutos). Con esa tasa y sin corrección de errores, un circuito de 2.573 cx ya pierde tres cuartas partes de su éxito.
5. Escala real: las estimaciones que cita la tesis (entre 1.200 y 1.450 cúbits lógicos y entre 70 y 90 millones de puertas Toffoli) suponen hardware tolerante a fallos que aún no existe, con corrección de errores. Las ejecuciones de este experimento no tienen ninguna corrección de errores. Por lo tanto, sus resultados muestran por qué esa corrección es necesaria y no permiten confirmar ni refutar las estimaciones.

## Qué no demuestra

1. Modelos de ruido genéricos, no la calibración de un equipo concreto.
2. El circuito de Shor viene de una síntesis genérica de permutaciones; un circuito optimizado tendría menos puertas.
3. El caso Grover n=6 bits=6 (64 entradas) no se simuló con ruido por su tamaño: su circuito tiene en promedio 54828 puertas cx.

## Cómo repetir

La carpeta de salida no debe existir. Para repetir sin borrar los resultados anteriores, se cambia la ruta de `--salida`. La ejecución completa tardó 67 segundos en el equipo usado.

```
uv run python -m labcuantico.experimentos.e3_ruido --salida resultados/2026-12-22/E3-Ruido
```
