# E1: Shor frente a la criptografía clásica

## Qué se hizo

Este experimento ejecuta la búsqueda de orden del algoritmo de Shor en simulador, para N = 15 y N = 21. A partir del orden se obtienen los factores de N.

1. Casos: N = 15 con a = 7 y t = 8 (12 cúbits), y N = 21 con a = 2 y t = 10 (15 cúbits), donde t es el tamaño del registro de conteo.
2. Éxito exacto: probabilidad sin ruido calculada sobre el vector de estado.
3. Éxito muestreado: fracción de 4096 disparos por caso, con la semilla 20261222.
4. Criterios: «orden» cuenta las medidas que, por fracciones continuas, entregan el orden real. «Factor» cuenta las que entregan un exponente válido del que salen factores no triviales.
5. Entorno: Python 3.12.13, Qiskit 2.6.3, Qiskit Aer 0.18.4 y NumPy 2.5.5.

Los datos completos están en `resultados/2026-12-22/E1-Shor/resultados.json`.

## Resultados

| N | a | t | Cúbits | Orden | Factores | Orden exacto | Orden muestreado | Factor exacto | Factor muestreado |
|---|---|---|---|---|---|---|---|---|---|
| 15 | 7 | 8 | 12 | 4 | 3 y 5 | 0,5 | 0,502685546875 | 0,5 | 0,502685546875 |
| 21 | 2 | 10 | 15 | 6 | 3 y 7 | 0,3220746902 | 0,3291015625 | 0,3222198217 | 0,3291015625 |

1. N = 15: solo aparecen cuatro valores medidos: 0 (989 veces), 64 (1053), 128 (1048) y 192 (1006). El orden sale de 64 y 192.
2. N = 21: aparecen 89 valores distintos, concentrados alrededor de múltiplos de 1024/6.
3. Diferencia entre orden y factor: en N = 21 algunas medidas poco probables sugieren el exponente 18, múltiplo del orden, que también da factores. Por eso el factor exacto es un poco mayor.
4. Concordancia: los valores muestreados quedan a menos de 0,03 de los exactos.

Histogramas: [PNG](../resultados/2026-12-22/E1-Shor/E1-histogramas.png) y [SVG](../resultados/2026-12-22/E1-Shor/E1-histogramas.svg).

## Escala real

Las siguientes cifras son estimaciones publicadas para el logaritmo discreto en curvas de 256 bits, como secp256k1, usada en ECDSA. Corresponden a un problema distinto y mucho mayor que los casos simulados aquí.

1. Recursos lógicos: entre 1.200 y 1.450 cúbits lógicos y entre 70 y 90 millones de puertas Toffoli.
2. Hardware superconductor: con tasa de error 10^-3, menos de medio millón de cúbits físicos y una ejecución del orden de minutos (BZG+26, *PRX Quantum* 7, 031001, 2026).
3. Iones atrapados: 19.397 cúbits físicos y unos 26 días (HTY+26, IACR ePrint 2026/1916).
4. Alcance: son estimaciones para hardware tolerante a fallos que aún no existe.

## Qué demuestra

1. Recorrido completo: el circuito de estimación de fase, seguido de fracciones continuas, recupera el orden y los factores en los dos casos.
2. Coherencia: el muestreo en el simulador coincide con el cálculo exacto dentro de la tolerancia indicada.
3. Carácter probabilístico: una sola ejecución no siempre basta, pues el éxito fue cercano a 0,5 en N = 15 y a 0,32 en N = 21.

En cuanto a NEXUS, la tesis explica por qué deja ECDSA: si una clave pública clásica queda expuesta, un atacante con suficiente capacidad cuántica podría recuperar la clave privada mediante el algoritmo de Shor y falsificar firmas. Por eso estudia su sustitución por ML-DSA. Esto no significa que las claves actuales estén hoy en riesgo.

## Qué no demuestra

1. Simulación clásica de circuitos pequeños; no es un ataque a claves reales.
2. La exponenciación modular usa permutaciones compiladas para N = 15 y 21; no escala ni representa el costo de un circuito de Shor real.
3. Las cifras de escala real son estimaciones publicadas, no mediciones propias.

## Cómo repetir

La carpeta de salida no debe existir. Para repetir sin borrar los resultados anteriores, se cambia la ruta de `--salida`.

```
uv run python -m labcuantico.experimentos.e1_shor --salida resultados/2026-12-22/E1-Shor
```
