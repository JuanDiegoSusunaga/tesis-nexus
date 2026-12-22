# Laboratorio cuántico NEXUS: diseño

**Fecha:** 22 de diciembre de 2026 · **Estado:** diseño aprobado por el autor, incluida la conexión con QROM (opción A, decidida el mismo día).

## Propósito

Retomar el trabajo futuro «laboratorio cuántico con Qiskit» registrado en `Tesis/PENDIENTES.md` (decisión del 18 de octubre de 2026). Se busca darle a NEXUS una parte práctica que muestre, con experimentos pequeños y reproducibles, por qué hace falta criptografía poscuántica: qué rompe un computador cuántico, qué no rompe y qué tan lejos está hoy esa amenaza.

El destinatario no se ha fijado todavía. Por defecto, el material sirve para uso propio y queda listo para mostrarlo al director, en la sustentación o en el semillero.

## Objetivos

1. **Shor frente a la criptografía clásica.** Factorizar 15 y 21 en el simulador mediante búsqueda de orden. Comparar después con los recursos estimados en la literatura para romper una clave ECDSA de 256 bits; son las cifras de 2026 que la tesis cita en el capítulo 1. Así se ve por qué NEXUS deja ECDSA.
2. **Grover frente a los hashes y la cota QROM.** Buscar un nonce de `g` bits sobre oráculos aleatorios pequeños y medir la probabilidad de éxito según el número de consultas cuánticas, para observar la aceleración cuadrática. Comparar esa probabilidad con la cota de trabajo de la primera etapa QROM de la tesis y con la búsqueda clásica (sección «Relación con QROM»). Explicar después qué implica para SHA3-256, el hash de NEXUS: su resistencia a preimágenes baja a unos 128 bits.
3. **Efecto del ruido.** Repetir los experimentos 1 y 2 con modelos de ruido del simulador para mostrar cómo se degradan los resultados.

Cada experimento guarda sus resultados en JSON, con semillas, parámetros y versiones fijas, además de gráficas y un informe corto que dice qué demuestra y qué no.

## Fuera del alcance

- Hardware cuántico real o cuentas en la nube de IBM: todo corre en el simulador local.
- Cambios al manuscrito, a la formalización Lean o al repositorio `tesis-nexus`.
- Cualquier operación contra claves, firmas o sistemas reales.

## Lo que haría fallar el proyecto aunque funcione

- Presentar los ensayos como prueba de seguridad de ML-DSA, del verificador STARK o de las cotas QROM. Ilustran una amenaza; no demuestran seguridad.
- Dar la impresión de que tamaños de juguete equivalen a una amenaza actual. Cada cifra va acompañada de su escala real.
- Resultados que no puedan repetirse con las mismas semillas y versiones.

## Restricciones

- Windows 11; Python gestionado con uv; Qiskit y Qiskit Aer con versiones fijadas en el archivo de bloqueo.
- Solo se necesita red para instalar dependencias.
- Los documentos no mencionan las herramientas usadas para producirlos, igual que en la tesis.
- Las cifras de la literatura se citan con su fuente; no se presentan como medidas propias.

## Enfoques considerados

| Enfoque | Ventaja | Costo | Decisión |
|---|---|---|---|
| Carpeta propia junto a `Tesis` | No toca la edición en revisión ni su manifiesto | Hay que enlazarla a mano desde la tesis si se incorpora después | **Elegido** (propuesta aprobada) |
| Dentro del repositorio `tesis-nexus` | Todo en un solo lugar | Cambia el manifiesto y mezcla trabajo nuevo con la edición en revisión | Descartado |
| Cuadernos Jupyter sueltos | Exploración rápida | Difícil de reproducir y revisar; la tesis usa scripts con registros JSON | Descartado |

## Decisiones tomadas

- Ubicación: repositorio local aparte durante el desarrollo. El 22 de diciembre de 2026, ya terminado, el autor lo incorporó como carpeta `laboratorio-cuantico/` del repositorio `tesis-nexus`, que lo registra en su manifiesto.
- Herramientas: Python con uv, Qiskit y Qiskit Aer.
- Tres experimentos, uno por objetivo, con salidas JSON, gráficas e informe.

## A criterio de quien lo construya

- Estructura de carpetas, pruebas automatizadas y número de disparos por experimento.
- Construcción del circuito de exponenciación modular. Se admite una permutación compilada para N = 15 y 21 si se declara que no escala.
- Modelos de ruido concretos (por ejemplo, despolarizante y error de lectura) y sus parámetros.
- Si el laboratorio es un repositorio Git local, y cuándo publicarlo.

## Relación con QROM (decidida)

La primera etapa QROM de la tesis (`Tesis/Documentos/04-Administrativo-TG2/Avances/QROM-2026-09-23/`) deriva, a partir del Teorema 2 de DFM20, la cota `Pr[éxito] ≤ (2q' + 1)² / 2^g` para cualquier algoritmo de `q'` consultas cuánticas que busque un nonce de `g` bits. En NEXUS, `q' = Q + C_T`. En una búsqueda aislada no hay prefijo que reconstruir, así que se toma `q' = Q`.

El experimento 2 sigue las convenciones de esa etapa para que los resultados sean comparables:

- El oráculo es una tabla aleatoria `H` que escribe su salida completa por XOR. Una entrada está marcada si los `g` bits altos de su salida son cero.
- Cada iteración de Grover hace **dos consultas**: calcula `H`, cambia la fase de las salidas marcadas y descalcula `H`.
- La probabilidad se promedia sobre oráculos aleatorios, de modo que el número de entradas marcadas es binomial y no se fija.

Para cada configuración se registran cuatro valores:

1. el éxito medido en el simulador con Qiskit, con y sin ruido;
2. el valor exacto que calcula `scripts/analizar_qrom_tg2.py` de la tesis para las configuraciones que comparten;
3. la cota `(2Q + 1)² / 2^g`;
4. el éxito de una búsqueda clásica con el mismo número de consultas.

Lo que se espera ver es que Grover queda por debajo de la cota pero sigue su forma cuadrática: la pérdida de la cota viene del ataque, no de una prueba poco ajustada. El informe debe decir también qué no se demuestra: el experimento no prueba la cota, no cubre la omisión de parejas incorrectas (β^S), que sigue abierta, y no dice nada sobre SHA3 real.

La demostración de β^S (opción B) queda fuera de este proyecto.
