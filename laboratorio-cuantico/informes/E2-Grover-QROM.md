# E2: Grover frente a la cota QROM

## Qué se hizo

Este experimento ejecuta la búsqueda de Grover en simulador sobre tablas aleatorias pequeñas y compara su probabilidad de éxito con la cota QROM que usa la tesis. Una entrada x está marcada si la tabla devuelve 0.

1. Configuraciones: N = 4, 16 y 64 entradas, con salidas de 2, 4 y 6 bits.
2. Iteraciones: k de 0 a 6. Cada iteración hace dos consultas a la tabla H, así que Q = 2k.
3. Tablas: 200 por configuración, con la semilla 20261222. Las mismas tablas se usan para todos los valores de k.
4. Éxito teórico: promedio exacto, en fracciones, sobre todas las tablas posibles.
5. Media simulada: éxito exacto sobre el vector de estado, promediado en las 200 tablas, con su error estándar (ee).
6. Muestreada: 1024 disparos sin ruido en cada una de las primeras 20 tablas.
7. Entorno: Python 3.12.13, Qiskit 2.6.3, Qiskit Aer 0.18.4 y NumPy 2.5.5.

Los datos completos están en `resultados/2026-12-22/E2-Grover-QROM/resultados.json`.

## Relación con la cota QROM de la tesis

La primera etapa QROM de la tesis acota el éxito de cualquier algoritmo cuántico que busque un nonce de g bits:

`Pr[éxito] ≤ (2(Q + C_T) + 1)² / 2^g`

1. Origen: DFM20, Teorema 2 (J. Don, S. Fehr y C. Majenz, *The Measure-and-Reprogram Technique 2.0: Multi-Round Fiat-Shamir and More*, arXiv:2003.05207v3).
2. Prefijo: en este experimento no hay prefijo que reconstruir, así que C_T = 0 y la cota queda en (2Q + 1)² / 2^g, limitada a 1.
3. Referencia clásica: (Q + 1) / 2^g, también limitada a 1.

## Resultados

| N | Bits | k | Q | Teórico | Media simulada ± ee | Muestreada | Cota QROM | Cota clásica |
|---|---|---|---|---|---|---|---|---|
| 4 | 2 | 0 | 0 | 0,2500 | 0,2475 ± 0,0158 | 0,1982 | 0,2500 | 0,2500 |
| 4 | 2 | 1 | 2 | 0,5312 | 0,5175 ± 0,0312 | 0,5746 | 1,0000 | 0,7500 |
| 4 | 2 | 2 | 4 | 0,2500 | 0,2475 ± 0,0158 | 0,2027 | 1,0000 | 1,0000 |
| 4 | 2 | 3 | 6 | 0,2500 | 0,2475 ± 0,0158 | 0,2027 | 1,0000 | 1,0000 |
| 4 | 2 | 4 | 8 | 0,5312 | 0,5175 ± 0,0312 | 0,5768 | 1,0000 | 1,0000 |
| 4 | 2 | 5 | 10 | 0,2500 | 0,2475 ± 0,0158 | 0,2027 | 1,0000 | 1,0000 |
| 4 | 2 | 6 | 12 | 0,2500 | 0,2475 ± 0,0158 | 0,2027 | 1,0000 | 1,0000 |
| 16 | 4 | 0 | 0 | 0,0625 | 0,0663 ± 0,0045 | 0,0810 | 0,0625 | 0,0625 |
| 16 | 4 | 1 | 2 | 0,3990 | 0,4138 ± 0,0242 | 0,4863 | 1,0000 | 0,1875 |
| 16 | 4 | 2 | 4 | 0,5642 | 0,5591 ± 0,0303 | 0,5616 | 1,0000 | 0,3125 |
| 16 | 4 | 3 | 6 | 0,4327 | 0,4153 ± 0,0305 | 0,3622 | 1,0000 | 0,4375 |
| 16 | 4 | 4 | 8 | 0,2730 | 0,2858 ± 0,0216 | 0,3135 | 1,0000 | 0,5625 |
| 16 | 4 | 5 | 10 | 0,2117 | 0,2306 ± 0,0207 | 0,3010 | 1,0000 | 0,6875 |
| 16 | 4 | 6 | 12 | 0,2147 | 0,2092 ± 0,0266 | 0,2476 | 1,0000 | 0,8125 |
| 64 | 6 | 0 | 0 | 0,0156 | 0,0155 ± 0,0011 | 0,0057 | 0,0156 | 0,0156 |
| 64 | 6 | 1 | 2 | 0,1293 | 0,1284 ± 0,0088 | 0,0521 | 0,3906 | 0,0469 |
| 64 | 6 | 2 | 4 | 0,3037 | 0,3010 ± 0,0190 | 0,0999 | 1,0000 | 0,0781 |
| 64 | 6 | 3 | 6 | 0,4631 | 0,4585 ± 0,0266 | 0,1209 | 1,0000 | 0,1094 |
| 64 | 6 | 4 | 8 | 0,5493 | 0,5448 ± 0,0303 | 0,1262 | 1,0000 | 0,1406 |
| 64 | 6 | 5 | 10 | 0,5462 | 0,5444 ± 0,0315 | 0,1468 | 1,0000 | 0,1719 |
| 64 | 6 | 6 | 12 | 0,4776 | 0,4781 ± 0,0313 | 0,1798 | 1,0000 | 0,2031 |

1. Cota: el éxito teórico de las 21 filas queda en la cota QROM o por debajo de ella. Con k = 0 la cota coincide con la teoría, así que las medias de una muestra finita de tablas pueden superarla por fluctuación (en N = 16, 0,0663 simulada y 0,0810 muestreada frente a 0,0625).
2. Coincidencia con la tesis: las 12 filas con k ≤ 3 tienen exactamente la misma fracción que el cálculo de la tesis. Para k > 3 no hay valor de referencia.
3. Concordancia estadística: las 21 filas cumplen `dentro_de_3_errores`, es decir, la media simulada está a 3 errores estándar o menos del valor teórico.
4. Alcance de la comparación: en estos tamaños la cota vale 1 en la mayoría de las filas y ahí no restringe nada. Solo queda por debajo de 1 con k = 0 (donde coincide con el valor teórico) y en N = 64 con k = 1 (0,3906 frente a un éxito de 0,1293).
5. Forma cuadrática: en N = 64 el éxito teórico pasa de 0,0156 a 0,1293 y 0,3037 con 0, 2 y 4 consultas. Sigue al principio la forma cuadrática (Q + 1)² / 64 (0,0156; 0,1406 y 0,3906), que es la aproximación de ángulo pequeño (2k + 1)² · E[M] / N, con M el número de entradas marcadas y E[M] = 1 en este caso, y se separa de ella al acercarse a su máximo, siempre por debajo de la cota QROM. Con 2 y 4 consultas supera a la cota clásica.
6. Exceso de iteraciones: el éxito no crece indefinidamente. En N = 16 alcanza 0,5642 con Q = 4 y después baja. Con Q = 6 (0,4327) queda apenas por debajo de la expresión (Q + 1) / 2^g = 0,4375, que es una cota y no el éxito de una búsqueda: la mejor estrategia clásica logra 1 − (15/16)^7 ≈ 0,364. Desde Q = 8 queda también por debajo de esa estrategia (0,2730 frente a 0,441).
7. Ruido: el diseño pedía el éxito con y sin ruido, pero este experimento solo lo mide sin ruido. [E3](E3-Ruido.md) cubre con ruido únicamente el k óptimo con 4 y 16 entradas.

### Sobre la columna «Muestreada»

En N = 64 la columna muestreada queda muy por debajo del valor teórico (por ejemplo, 0,1262 frente a 0,5493 con Q = 8). La causa son las 20 tablas usadas para el muestreo:

1. Entradas marcadas: suman 9, cuando lo esperado es 20.
2. Tablas sin ninguna entrada marcada: son 16 de 20, cuando lo esperado es cerca de 7. En esas tablas el éxito es 0 para cualquier k.
3. Probabilidad: una tabla queda vacía con probabilidad (63/64)^64 ≈ 0,365, así que obtener 16 o más vacías entre 20 tiene una probabilidad cercana a 9·10^-5.
4. Comprobación: el éxito exacto sobre esas mismas 20 tablas difiere del muestreo en menos de 0,005 en las 7 filas de N = 64.

Por lo tanto, la diferencia proviene de una muestra de tablas muy atípica con esta semilla y no del simulador. La comparación con la teoría debe hacerse con la media de las 200 tablas. La prueba `tests/test_e2.py` genera de nuevo las tablas con la misma semilla y reproduce los recuentos, la media de las 200 tablas y la comprobación.

Gráficas: [PNG](../resultados/2026-12-22/E2-Grover-QROM/E2-cota-qrom.png) y [SVG](../resultados/2026-12-22/E2-Grover-QROM/E2-cota-qrom.svg).

## Qué implica para SHA3-256

Si SHA3-256 se modela como un oráculo aleatorio con g = 256, las cotas indican cuántas consultas se necesitan como mínimo para que un éxito de 1/2 en una preimagen sea posible:

1. Búsqueda cuántica: (2Q + 1)² / 2^256 ≥ 1/2 exige Q del orden de 2^127 (cerca de 2^126,5).
2. Búsqueda clásica: (Q + 1) / 2^256 ≥ 1/2 exige Q cercano a 2^255.

Frente a un atacante cuántico, contando consultas, la resistencia a preimágenes de SHA3-256 baja entonces a unos 128 bits. Estas cifras salen de las fórmulas de las cotas, no de la simulación.

## Qué no demuestra

1. No demuestra la cota: la ilustra en tamaños pequeños.
2. No cubre la omisión de parejas incorrectas (β^S), que sigue abierta.
3. No dice nada sobre SHA3 real: el oráculo es una tabla aleatoria.

## Cómo repetir

La carpeta de salida no debe existir. Para repetir sin borrar los resultados anteriores, se cambia la ruta de `--salida`. La ejecución completa tardó 188 segundos en el equipo usado.

```
uv run python -m labcuantico.experimentos.e2_grover_qrom --salida resultados/2026-12-22/E2-Grover-QROM
```
