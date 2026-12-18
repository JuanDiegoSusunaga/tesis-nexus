# Capítulo 2 — Marco Teórico y Estado del Arte

*Fundamentos y posicionamiento del trabajo*

> **Rol en el arco de la tesis.** Este capítulo provee los **fundamentos conceptuales** que el resto del documento usa y sitúa a NEXUS frente al estado del arte. Las definiciones formales rigurosas (retículos, Module-LWE, etc.) se enuncian aquí a nivel **expositivo** y se desarrollan con precisión en el **Capítulo 6**.

---

## 2.1 Blockchain, el trilema y las arquitecturas de capas

Una **blockchain** es un libro mayor distribuido y replicado, cuyo estado evoluciona mediante transacciones autenticadas por firmas digitales y ordenadas por un protocolo de **consenso**. Su diseño enfrenta el llamado **trilema de la blockchain**: la dificultad de lograr simultáneamente **escalabilidad**, **seguridad** y **descentralización**.

La respuesta dominante de la industria es la **arquitectura de capas** (*rollup-centric*): una capa base **L1** que provee consenso, finalidad y **disponibilidad de datos**, y capas de ejecución **L2** (*rollups*) que procesan transacciones a alta velocidad y asientan en L1 un compromiso de su estado, acompañado de una prueba (de **validez**, en los *ZK-rollups*, o impugnable, en los *optimistic rollups*) [Buterin21]. NEXUS adopta esta separación (Anchor L1 / Active L2; Cap. 3), pero por una razón adicional y específica: **amortizar el sobrecosto de las firmas post-cuánticas** (Cap. 3, sección 3.4).

## 2.2 La amenaza cuántica: Shor y Grover

Dos algoritmos cuánticos definen la amenaza:

- **Algoritmo de Shor (1997).** Resuelve la factorización de enteros y el logaritmo discreto en **tiempo polinómico**, rompiendo RSA, Diffie-Hellman y ECC. Para una blockchain, implica que un adversario cuántico puede **recuperar la clave privada** desde la pública expuesta y **falsificar firmas** (Cap. 1, sección 1.2).
- **Algoritmo de Grover (1996).** Ofrece una aceleración cuadrática para búsqueda no estructurada. Para búsqueda de claves o preimágenes ideales, el costo de consultas pasa de orden $2^b$ a $2^{b/2}$; esta interpretación no se aplica automáticamente a búsqueda de colisiones, al costo físico ni a todos los ataques reticulares. Las estimaciones de retículos y los supuestos específicos se tratan separadamente en la sección 6.4.3.

La combinación de ambos con el fenómeno **HNDL** (Cap. 1) hace que la migración a criptografía post-cuántica sea urgente para infraestructura de larga vida.

## 2.3 Criptografía post-cuántica basada en retículos

La familia post-cuántica más madura para firmas se basa en **retículos**. Un **retículo** es el conjunto de combinaciones enteras de un conjunto de vectores base; sobre él se definen problemas computacionales —hallar el vector más corto (SVP), o $n$ vectores cortos independientes (SIVP)— que se conjeturan **difíciles tanto clásica como cuánticamente** (a diferencia de la factorización, Shor **no** se les aplica; Cap. 6, sección 6.4.3).

La seguridad práctica se apoya en dos problemas promedio sobre **retículos de módulo**, eficientes en tamaño de clave:

- **Module-LWE** (*Learning With Errors*): distinguir $(\mathbf{A}, \mathbf{A}\mathbf{s}+\mathbf{e})$ de uniforme, con $\mathbf{s},\mathbf{e}$ "pequeños".
- **Module-SIS** (*Short Integer Solution*): hallar un vector corto no nulo en el núcleo de $\mathbf{A}$.

CRYSTALS-Dilithium y su estándar ML-DSA emplean Fiat–Shamir con abortos [Lyu09, Lyu12]. El capítulo 6 identifica MLWE, SelfTargetMSIS y MSIS, así como las condiciones de las reducciones de peor caso. La correspondencia de distribuciones y parámetros es parte de la obligación de validación; no se atribuye una cadena concreta completa al prototipo a partir de esas definiciones expositivas.

La dureza cuántica de estos problemas es una conjetura. En noviembre de 2026 se publicó un algoritmo cuántico asintótico para la versión de búsqueda de Module-LWE con rango fijo y grado del anillo grande; el propio repositorio que lo publica declara que no es práctico para los parámetros de ML-DSA [Ant-Lat26]. La sección 6.4.3 lo sitúa frente a los supuestos de esta tesis.

## 2.4 El panorama PQC y la estandarización NIST

El NIST estandarizó en 2024 los primeros esquemas post-cuánticos, con un cuarto en camino:

**Tabla 2.1 — El panorama PQC y la estandarización NIST.**

| Estándar | Esquema | Tipo | Estado |
|---|---|---|---|
| FIPS 203 | ML-KEM (Kyber) | KEM reticular (cifrado) | final (2024) |
| **FIPS 204** | **ML-DSA (Dilithium)** | **firma reticular** | **final (2024)** — *usado por NEXUS* |
| FIPS 205 | SLH-DSA (SPHINCS+) | firma hash-based | final (2024) |
| FIPS 206 | FN-DSA (Falcon) | firma reticular (NTRU) | estandarización en curso [NIST-PQC26] |

Estos esquemas difieren en sus compromisos (tamaño de firma, conservadurismo, facilidad de implementación). El **Capítulo 4, sección 4.6** desarrolla la comparativa y justifica la elección de Dilithium para NEXUS frente a Falcon (firma menor) y a los esquemas hash-based (más conservadores).

El NIST mantiene además un proceso de firmas adicionales para diversificar los supuestos de seguridad. En mayo de 2026 avanzaron nueve candidatos a su tercera ronda [NIST-R3-26]. El único basado en retículos, HAWK, fue retirado por su equipo en julio de 2026, después de la publicación de un ataque de recuperación de clave que reduce el problema a SVP en dimensión $n/2+1$ y baja el costo estimado de HAWK-512 de $2^{150}$ a $2^{108}$ [Ant-HAWK26]. El ataque explota la estructura propia de HAWK; según su anuncio, no afecta a Falcon ni a ML-DSA. El episodio muestra que un candidato puede caer durante la evaluación y respalda la preferencia por un esquema ya estandarizado.

## 2.5 Aleatoriedad, entropía y derivación de claves

La seguridad de toda clave depende de la calidad de la **aleatoriedad** de la que nace. La medida pertinente **no** es la entropía de Shannon de una muestra, sino la **min-entropía de la fuente**, $H_\infty(X) = -\log_2 \max_x \Pr[X{=}x]$, que captura la imprevisibilidad en el peor caso. El estándar **NIST SP 800-90B** define la **estimación de min-entropía** y las **pruebas de salud en línea** (*Repetition Count Test*, *Adaptive Proportion Test*) que vigilan la degradación de un generador. A partir de una fuente sana, una **función de derivación de claves (KDF)** con separación de dominio (HKDF, RFC 5869 / SHAKE256) produce semillas para las claves. Estos fundamentos sustentan la gestión activa de claves del **Capítulo 5**.

## 2.6 Pruebas de conocimiento cero y su coherencia post-cuántica

Las **pruebas de conocimiento cero** (ZK) permiten demostrar la validez de una afirmación sin revelar su contenido, y son el mecanismo que hace que un *ZK-rollup* pueda asentar en L1 una prueba sucinta de que un *batch* de transacciones es correcto (Cap. 3, sección 3.4). Dos familias son relevantes:

- **SNARKs de emparejamientos** (p. ej. Groth16): pruebas muy pequeñas (~200 B), pero su seguridad descansa en el logaritmo discreto en curvas → **rotas por Shor** (no post-cuánticas).
- **STARKs** (basados en compromisos hash y pruebas de proximidad como FRI): permiten construir argumentos transparentes sin emparejamientos. Su seguridad poscuántica requiere justificar los compromisos, la compilación Fiat–Shamir, las distribuciones de retos y los parámetros en el modelo cuántico. La denominación STARK no acredita por sí sola una implementación, un nivel de seguridad ni conocimiento cero.

La coherencia del diseño exige que la capa de pruebas tenga garantías compatibles con la amenaza poscuántica. Solidez, extracción y conocimiento cero son propiedades distintas: un AIR demostrativo y FRI no prueban automáticamente las tres. La validación de NEXUS las delimita en la sección 6.7.

## 2.7 Estado del arte y posicionamiento de NEXUS

Los sistemas blockchain poscuánticos constituyen un área de investigación [Yang23]. Las referencias de diseño analizadas incluyen dos líneas de preparación, consultadas en fuentes primarias el 12 de octubre de 2026 y actualizadas el 1 de diciembre de 2026:

- **Ethereum.** Su hoja de ruta plantea firmas hash-based y agregación por pruebas dentro del programa Lean Ethereum. Los hitos publicados son objetivos de migración, no una afirmación de que la transición completa esté operativa [Eth-PQ26].
- **Solana.** Anza estudia Falcon y las modificaciones necesarias para incorporar firmas poscuánticas [Anza-PQ26]. Su nuevo consenso, Alpenglow, se activó en mainnet-beta el 21 de octubre de 2026 [Decrypt26], y Anza publicó Quantumglow, un diseño de investigación que sustituye las primitivas de curva elíptica de Alpenglow por alternativas poscuánticas [Anza-QG26]. Esa preparación no acredita una adopción completa de firmas poscuánticas en producción.
- **Magnitud de la amenaza.** Las estimaciones de recursos de 2026 para el logaritmo discreto en curvas de 256 bits, una de ellas firmada con investigadores de la Ethereum Foundation, se resumen en la sección 1.2 [BZG+26; HTY+26].
- **Verificación formal de argumentos basados en FRI.** Existen una formalización en Lean 4 de la solidez de FRI con parámetros concretos [ZkLin26], una formalización en Isabelle/HOL de un protocolo tipo STARK con solidez acotada por consultas en un ROM clásico [Mar26] y una cadena de herramientas que extrae a Lean 4 componentes de verificadores Rust de producción, como el plegado FRI de Plonky3 [KCT26]. La formalización de la sección 6.7.9 se distingue por su objeto: el verificador de bytes de NEXUS, con su lector canónico, la tabla ROM compartida, el trabajo del nonce y el selector acotado. No demuestra la equivalencia universal con el ejecutable Rust, problema que la tercera línea aborda para otros sistemas.
- **Supuestos de dureza.** Las conjeturas de brechas de proximidad «hasta la capacidad» para códigos Reed–Solomon, usadas para fijar parámetros de FRI, fueron refutadas [CS25; KKH26]. La cota mecanizada de la sección 6.7.9 no las usa como hipótesis, y la tesis no acredita una cifra de bits basada en ellas. En retículos, el resultado cuántico asintótico de noviembre de 2026 para Module-LWE se discute en la sección 6.4.3 [Ant-Lat26].
- **Custodia de claves.** Conservar la semilla permite regenerar claves ML-DSA, por lo que su protección forma parte del modelo. R5 distingue tamaño serializado, representaciones en memoria y política de residencia (sección 5.6). Los ataques de canal lateral contra ML-DSA publicados en 2026 añaden una limitación a la política de reexpansión (sección 5.6.5) [BD26; ZHC+26]. Las propuestas de atestación y señuelos quedan como trabajo futuro complementario; el corpus bibliográfico no demuestra la inexistencia de otras soluciones ni garantiza indistinguibilidad del sistema propuesto.

**Posicionamiento.** NEXUS aporta una síntesis de arquitectura, firmas y gestión de claves para sistemas en general. La comparación externa contextualiza las decisiones; las garantías del prototipo dependen de la correspondencia, derivaciones y evidencia propias de los capítulos 5 y 6. Coincidir con una hoja de ruta no valida la seguridad ni la ejecución del sistema completo.

## 2.8 Síntesis del marco

Este capítulo estableció: el contexto de capas L1/L2 (sección 2.1), la amenaza cuántica concreta (sección 2.2), los fundamentos reticulares y de Dilithium (sección 2.3), el panorama de estándares (sección 2.4), la entropía y derivación de claves (sección 2.5), el papel y la coherencia post-cuántica de las pruebas ZK (sección 2.6), y el estado del arte que contextualiza y posiciona a NEXUS (sección 2.7). Sobre estos fundamentos se construyen el diseño (Cap. 3), el núcleo criptográfico (Cap. 4), la gestión de claves (Cap. 5) y la validación formal (Cap. 6).

---

## Referencias del capítulo

> *Índice local del capítulo; la **Bibliografía** consolidada al final del documento reúne todas las obras bajo clave única.*

- [Buterin21] V. Buterin. *An Incomplete Guide to Rollups*. 2021.
- [Sho97] P. Shor. *Polynomial-Time Algorithms for Prime Factorization and Discrete Logarithms on a Quantum Computer*. SIAM J. Comput. 1997.
- [Gro96] L. Grover. *A Fast Quantum Mechanical Algorithm for Database Search*. STOC 1996.
- [Lyu09] V. Lyubashevsky. *Fiat-Shamir with Aborts*. ASIACRYPT 2009. · [Lyu12] *Lattice Signatures without Trapdoors*. EUROCRYPT 2012.
- NIST. *FIPS 203 (ML-KEM) / 204 (ML-DSA) / 205 (SLH-DSA)*, 2024; *FN-DSA (Falcon)*, estandarización en curso [NIST-PQC26].
- NIST. *SP 800-90B* (fuentes de entropía); H. Krawczyk, *HKDF* (RFC 5869).
- [Yang23] Z. Yang et al. *A Survey and Comparison of Post-Quantum and Quantum Blockchains*. IEEE Communications Surveys & Tutorials, 2023.
- [Eth-PQ26] Ethereum Foundation. *Roadmap — Future-proofing: Quantum resistance* (Lean Consensus / leanXMSS; leanVM; EIP-7702, EIP-8141). ethereum.org/roadmap/future-proofing/quantum-resistance. Acceso: jun. 2026.
- [Anza-PQ26] Solana / Anza. *Quantum Readiness* (Falcon; Winternitz Vault) y *Alpenglow* (Votor/Rotor). 2026. Acceso: jun. 2026.
- [RFC9881] J. Massimo, P. Kampanakis, S. Turner, B. Westerbaan. *RFC 9881: Internet X.509 PKI — Algorithm Identifiers for ML-DSA*. IETF, 2025.
- [JR13] A. Juels, R. L. Rivest. *Honeywords: Making Password-Cracking Detectable*. ACM CCS 2013.
- [US10521584] N. Sharifi Mehr (Amazon Technologies). *Computer Threat Analysis Service*. Patente US 10,521,584 B1, 2019.
- [Ant-Lat26] Anthropic. *Four papers on lattices: a Lean 4 formalization*. 2026. · [Ant-HAWK26] Anthropic. *Discovering cryptographic weaknesses with Claude*. 2026. · [NIST-R3-26] NIST. *Round 3 Additional Signatures*. 2026.
- [BZG+26] R. Babbush et al. *Securing Elliptic Curve Cryptocurrencies against Quantum Vulnerabilities*. PRX Quantum, 2026. · [HTY+26] T. Häner et al. IACR ePrint 2026/1916.
- [CS25] E. Crites, A. Stewart. *On Reed–Solomon Proximity Gaps Conjectures*. 2025. · [KKH26] D. Krachun, S. Kazanin, U. Haböck. *Failure of proximity gaps close to capacity*. 2026.
- [ZkLin26] Math Inc. *ZkLinalg*. 2026. · [Mar26] D. Marmsoler. *Isabelle/STARK*. 2026. · [KCT26] N. Klaus, J. Conejero, P. Tolmach. *A Rust-to-Lean Verification Pipeline*. 2026.
- [BD26] L. Backlund, E. Dubrova. IACR ePrint 2026/2643. · [ZHC+26] Y. Zhao et al. ACM CCS 2026.
- [Anza-QG26] Q. Kniep, K. Sliwinski, R. Wattenhofer. *Quantumglow*. Anza, 2026. · [Decrypt26] Decrypt. *Solana Alpenglow Goes Live*. 2026 (fuente periodística).
- Puffer Finance. *Secure-Signer / RAVe* (claves de validador en SGX + atestación on-chain), 2023–2025; Flashbots. *Rollup-Boost* (builder de L2 en TEE, Unichain), 2025.
