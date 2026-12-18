# Venues de métodos formales, asistentes de prueba y criptografía mecanizada para el artículo Lean 4 de NEXUS (AIR/FRI en el ROM clásico finito), al 3 de diciembre de 2026

Convenciones de este documento:
- **[V-oficial]** = leído en la página oficial del venue (URL citada).
- **[V-snippet]** = sale de un resultado de búsqueda (resumen del buscador). No se abrió la página fuente completa.
- **[Inferido]** = estimación o razonamiento propio a partir de ciclos anteriores. No es un dato.
- "6 págs. IEEE" = el borrador actual (doble columna). Equivalencia aproximada **[Inferido]**: 6 págs. IEEE de dos columnas ≈ 11–14 págs. en LIPIcs/OASIcs/LNCS (una columna).

---

## P1. ¿Qué conferencias y workshops encajan y cuáles son sus próximos plazos (ediciones 2027)?

### Takeaway
Hay tres plazos reales y alcanzables en las próximas 10 semanas: **FMBC 2027** (resumen 8 ene / artículo 15 ene 2027; acepta explícitamente ZK y tiene categoría de 6 págs.), **CSF 2027, ciclo de invierno** (28 ene 2027; formato IEEE de 12 págs., el mismo formato del borrador) e **ITP 2027** (resumen 8 feb / artículo 15 feb 2027, Glasgow; LIPIcs con artefacto Lean esperado). CAV 2027 (20 ene) y NFM 2027 (11 ene) también están abiertos, pero encajan peor. Los de ETAPS 2027 (TACAS/iFS, 15 oct 2026) y CPP 2027 (10 sep 2026) ya cerraron. Para el segundo semestre de 2027 quedan FM 2027 (Atenas, CFP aún no publicado), CPP 2028 y ETAPS 2028 (ambos estimados).

### Cited Findings

**ITP 2027 (Interactive Theorem Proving), CORE B**
- [V-oficial] Será en la University of Strathclyde (Glasgow, Escocia) del 3 al 6 de agosto de 2027. Resumen: 8 feb 2027 (AoE). Artículo: 15 feb 2027 (AoE). Notificación: 26 abr 2027. Camera-ready: 25 may 2027. Sitio: itp-conference-2027.github.io. — [ITP 2027 CFP (Rocq Discourse, 23-nov-2026)](https://discourse.rocq-prover.org/t/itp-2027-call-for-papers/3207)
- [V-oficial] Regular: hasta 16 págs. sin contar referencias y sin apéndice. Short paper: hasta 6 págs. sin contar referencias, puede ser un extended abstract, con el subtítulo "Short paper"; se publica en los proceedings principales y se presenta como charla corta. Formato LIPIcs (lipics-v2021, v2021.1.3), envío por HotCRP, revisión lightweight double-blind. Dos revisores en la primera ronda: dos reseñas negativas pueden llevar a un rechazo temprano. Máximo 4 envíos por autor. — [ITP 2027 CFP](https://discourse.rocq-prover.org/t/itp-2027-call-for-papers/3207)
- [V-oficial] Se *espera* material suplementario anonimizado con evidencia verificable de la implementación (por ejemplo, los fuentes del asistente de pruebas). — [ITP 2027 CFP](https://discourse.rocq-prover.org/t/itp-2027-call-for-papers/3207)
- [V-oficial] Política de IA: el uso sustantivo de IA debe declararse en el texto principal, dentro del límite de páginas; si se viola, el envío puede rechazarse sin revisión. Los revisores no pueden usar GenAI. Chairs: Dmitriy Traytel (U. Copenhague) y Stephanie Weirich (UPenn). Proceedings LIPIcs en acceso abierto dorado, CC-BY-4.0. — [ITP 2027 CFP](https://discourse.rocq-prover.org/t/itp-2027-call-for-papers/3207)
- [V-oficial] Los temas incluyen "formal specification and verification of hardware and software", industrial applications y formalization of mathematics. No mencionan criptografía de forma explícita. — [ITP 2027 CFP](https://discourse.rocq-prover.org/t/itp-2027-call-for-papers/3207)
- [V-oficial] Hay una Call for Workshops de ITP 2027 (25-nov-2026), así que habrá workshops satélite. No se leyó su contenido. — [ITP 2027 call for bids, temas relacionados](https://discourse.rocq-prover.org/t/itp-2027-call-for-bids/2917)
- [V-oficial] Ranking ICORE2026: ITP = **B**. — [CORE portal (búsqueda "Interactive Theorem")](https://portal.core.edu.au/conf-ranks/?search=Interactive+Theorem&by=all&source=all)

**FMBC 2027 (8th Workshop on Formal Methods for Blockchains), satélite de ETAPS 2027**
- [V-oficial] 11 abr 2027, Copenhague (Dinamarca), co-ubicado con ETAPS 2027. Resumen: 8 ene 2027. Artículo: 15 ene 2027. Notificación: 26 feb 2027. Camera-ready: 15 mar 2027 (AoE). Envío por EasyChair (conf=fmbc27). — [FMBC 2027 CfP](https://fmbc.gitlab.io/2027/cfp.html)
- [V-oficial] Categorías: full papers de 12 págs.; short y tool papers de 6 págs. En ambos casos se excluyen la bibliografía y un apéndice corto de hasta 5 págs. Los extended abstracts (hasta 2 págs.) no van a los proceedings, pero algunos se invitan a una lightning talk. Estilo OASIcs (Dagstuhl). Al menos 3 revisores por envío. — [FMBC 2027 CfP](https://fmbc.gitlab.io/2027/cfp.html)
- [V-oficial] Entre los temas están "Formal methods for blockchain-specific cryptographic primitives or protocols" y "Zero-knowledge proofs and their blockchain applications". Proceedings en OASIcs (marcado como "to be confirmed" en la portada). Los artículos seleccionados podrán ir a un special issue de la revista JLAMP. PC co-chairs: Elvira Albert y Alejandro Hernández-Cerezo (Universidad Complutense de Madrid). — [FMBC 2027 CfP](https://fmbc.gitlab.io/2027/cfp.html); [FMBC 2027 home](https://fmbc.gitlab.io/2027/index.html)
- [V-snippet] FMBC 2026 (Turín, 11 abr 2026) recibió **10 envíos**. Sus editores fueron Massimo Bartoletti y Diego Marmsoler. — [Frontmatter OASIcs vol. 142](https://drops.dagstuhl.de/storage/01oasics/oasics-vol142-fmbc2026/OASIcs.FMBC.2026.0/OASIcs.FMBC.2026.0.pdf)
- [V-oficial] FMBC 2026 tuvo como charla invitada "Verifying zkEVMs: Making Large Scale Formal Verification Work", de Alexander Hicks (Ethereum Foundation). — [OASIcs.FMBC.2026.2](https://drops.dagstuhl.de/entities/document/10.4230/OASIcs.FMBC.2026.2)

**CSF 2027 (40th IEEE Computer Security Foundations Symposium), CORE A**
- [V-oficial] 13–17 sep 2027, Tokio. Tres ciclos: verano (3 ago 2026, cerrado), otoño (15 oct 2026, cerrado) e **invierno: 28 ene 2027**, con notificación el 5 abr 2027 (AoE). — [CSF 2027 CFP](https://www.ieee-security.org/TC/CSF2027/cfp.html)
- [V-oficial] Plantilla IEEE de dos columnas (IEEEtran, conference). Máximo 12 págs. sin contar el agradecimiento sobre uso de IA, la bibliografía y los apéndices marcados. Se exigen números de línea. Revisión double-blind. Decisiones posibles: accept, reject o major revision (una major revision puede llegar a 16 págs.). Se pueden subir proof scripts como suplemento anonimizado. Cada artículo debe incluir una discusión ética y declarar el uso de IA. Política de reserve reviewer: un autor senior debe aceptar revisar hasta 3 artículos. — [CSF 2027 CFP](https://www.ieee-security.org/TC/CSF2027/cfp.html)
- [V-oficial] Temas: "computer-aided cryptography", "formal methods and verification", "security protocols" y "applied cryptography". La página no describe evaluación de artefactos ni apoyos para estudiantes. — [CSF 2027 CFP](https://www.ieee-security.org/TC/CSF2027/cfp.html)
- [V-oficial] ICORE2026: CSF = **A**. — [CORE portal (búsqueda "Security Foundations")](https://portal.core.edu.au/conf-ranks/?search=Security+Foundations&by=all&source=all)

**CAV 2027 (Computer Aided Verification), CORE A\***
- [V-oficial] Artículo completo: 20 ene 2027, 23:59 AoE (sin plazo aparte para el resumen). Early rejection: 4 mar. Rebuttal: 5–8 abr. Notificación: 23 abr. Camera-ready: 18 may 2027. Conferencia: 21–23 jul 2027 (con workshops, 19–23 jul) en KIT, Ámsterdam. — [CAV 2027 CFP](https://conferences.i-cav.org/2027/cfp/)
- [V-oficial] Formato LNCS. Regular: 18 págs. (20 en la versión final), double-blind, artefacto opcional. Tool: 18 págs., single-blind, artefacto obligatorio. **Application/Industrial/Case Study: 10 págs. (12 en la versión final), single-blind, artefacto opcional.** Registro de artefactos para regular y application: 26 abr 2027. Máximo 5 envíos por autor. Se pide no subir a arXiv desde 1 semana antes hasta 1 mes después del plazo. — [CAV 2027 CFP](https://conferences.i-cav.org/2027/cfp/)
- [V-oficial] Los temas incluyen proof assistants and deductive methods y formal methods for security. La página enlaza un Mentoring Workshop y una página de Financial Support, pero no se leyó su contenido. — [CAV 2027 CFP](https://conferences.i-cav.org/2027/cfp/)
- [V-oficial] ICORE2026: CAV = **A\***. — [CORE portal (búsqueda "Verification")](https://portal.core.edu.au/conf-ranks/?search=Verification&by=all&source=all)

**NFM 2027 (19th NASA Formal Methods Symposium)**
- [V-oficial] Resumen: 4 ene 2027. Artículo: 11 ene 2027. Notificación: 26 feb. Camera-ready: 19 mar 2027 (AoE). Simposio: 11–13 may 2027 en la University of Houston Clear Lake (Texas). Formato LNCS (subserie Formal Methods), envío por Microsoft CMT. — [NFM 2027](https://conf.researchr.org/home/nfm-2027)
- [V-oficial] Regular: 16 págs. más referencias. Short: 8 págs. más referencias, en dos modalidades: tool papers (herramienta pública) y case studies (aplicación completa a un sistema real con artefactos públicos). Theorem proving figura en los temas; seguridad y criptografía no. **Sin cuota de inscripción.** Se aceptan no ciudadanos de EE. UU. — [NFM 2027](https://conf.researchr.org/home/nfm-2027)
- [V-oficial] NFM (NASA) no aparece en ICORE2026; solo figuran entradas antiguas con nombres parecidos (LARC ERA2010 C; "Northern Formal Methods Workshops" ERA2010 C). — [CORE portal (búsqueda "NASA")](https://portal.core.edu.au/conf-ranks/?search=NASA&by=all&source=all)

**ETAPS 2027 (Copenhague): TACAS, iFS y satélites**
- [V-snippet] ETAPS 2027 se celebra del 10 al 15 abr 2027 en Copenhague: conferencias principales del 12 al 15 y satélites del 10 al 11. El plazo de casi todas las conferencias principales fue el **15 oct 2026 (cerrado)**. — [ETAPS 2027 Joint CFP](https://etaps.org/2027/cfp)
- [V-snippet] iFM terminó con su 20.ª edición (2025) y se fusionó con FASE en **iFS** (Foundations and Formal Methods for Software and Systems). Su primera edición es en ETAPS 2027, con plazo el 15 oct 2026 (cerrado). — [iFS en ETAPS 2027](https://etaps.org/2027/conferences/ifs/); [EasyChair CFP iFS'27](https://easychair.org/cfp/ifs27)
- [V-oficial] Satélites de ETAPS 2027 relacionados: FMBC 2027, VerifyThis 2027, UP 2027 (Understanding Proofs), QUAAA 2027 (Quality and Alignment in Agentic Autoformalization) y EMW 2027 (ETAPS Mentoring Workshop, 11 abr). Ningún satélite trata específicamente de criptografía ni de asistentes de prueba. — [ETAPS 2027 Satellite Events](https://etaps.org/2027/sat-events)
- [V-oficial] ICORE2026: TACAS = **A**. — [CORE portal (búsqueda "Tools and Algorithms")](https://portal.core.edu.au/conf-ranks/?search=Tools+and+Algorithms&by=all&source=all)

**CPP 2027 / CPP 2028 (Certified Programs and Proofs, ACM SIGPLAN, con POPL), CORE B**
- [V-oficial] CPP 2027 se celebra el 11–12 ene 2027 en Ciudad de México, junto a POPL 2027. Sus plazos fueron resumen el 3 sep y artículo el 10 sep 2026 (**cerrado**); notificación el 10 nov 2026. Formato ACM acmart/sigplan, 12 págs. sin bibliografía ni apéndices, lightweight double-blind, envío por HotCRP. Se recomienda mucho incluir proof scripts como archivo suplementario. Hubo 28 aceptados, ninguno sobre criptografía, ZK, STARK ni FRI. Alrededor del 10 % recibe el distinguished paper. El dinero de los patrocinadores subsidia sobre todo la asistencia de estudiantes (exención de inscripción). — [CPP 2027](https://popl27.sigplan.org/home/CPP-2027)
- [V-oficial] ICORE2026: CPP = **B**. — [CORE portal (búsqueda "Proof")](https://portal.core.edu.au/conf-ranks/?search=Proof&by=all&source=all)

**FM 2027 (28th International Symposium on Formal Methods), CORE B**
- [V-oficial] 18–22 oct 2027, Atenas (Grecia), en el Conference Centre de la Eugenides Foundation. Co-ubicado con FMICS 2027, con un track ligado a TAP (Tests and Proofs) e Industry Day. Al 3-dic-2026 la página dice "No calls yet". — [FM 2027](https://conf.researchr.org/home/fm-2027)
- [V-oficial] ICORE2026: FM = **B**, FMICS = C, TAP = C. — [CORE portal (búsqueda "Formal")](https://portal.core.edu.au/conf-ranks/?search=Formal&by=all&source=all)

**SEFM, ATVA, CICM y otros**
- [V-snippet] No se encontró un CFP de SEFM 2027. SEFM 2026 fue del 23 al 27 nov 2026 y aceptaba short papers. — [SEFM 2026 CFP](https://sefm-conference.github.io/2026/callforpapers)
- [V-snippet] FormaliSE 2027 será el 26–27 abr 2027 en Dublín, con ICSE 2027; su CFP figura como TBA. FSEN 2027 es el 24–25 may 2027 en Enschede, con plazo el 28 oct 2026 (cerrado). — [FormaliSE 2027](https://conf.researchr.org/home/Formalise-2027); [FSEN 2027](https://conf.researchr.org/track/fsen-2027/fsen-2027-papers)
- [V-oficial] ICORE2026: SEFM = B, ATVA = B, iFM = B (serie ya cerrada), FMCAD = B, CICM = **C**, VMCAI = B, IJCAR = A, LICS = A\*, FSCD = B. — [CORE portal](https://portal.core.edu.au/conf-ranks/?search=Formal&by=all&source=all); [CORE "Verification"](https://portal.core.edu.au/conf-ranks/?search=Verification&by=all&source=all); [CORE "Mathematics"](https://portal.core.edu.au/conf-ranks/?search=Mathematics&by=all&source=all); [CORE "Automated Reasoning"](https://portal.core.edu.au/conf-ranks/?search=Automated+Reasoning&by=all&source=all)
- [V-snippet] Un agregador da para ATVA 2027 un plazo del 20 o 22 may 2027, pero marcado "[EST.]", es decir, sin confirmar. — resultado de búsqueda (agregador, no oficial)

**Workshops de Lean y de criptografía verificada**
- [V-oficial] El Lean Workshop de FLoC 2026 (Lisboa, 25 jul 2026, satélite de ITP) solo tuvo charlas, sin proceedings. Se enviaba un resumen de 100–500 palabras para charlas de 20 o 30 min. Los temas incluían software verification y proof engineering for large formalisations. — [FLoC 2026 Lean Workshop](https://leanprover-community.github.io/floc-2026-lean-workshop/)
- [V-snippet] Lean Together 2026 fue virtual por Zoom del 19 al 23 ene 2026. No se encontró la página de Lean Together 2027. — [Lean Together 2026](https://leanprover-community.github.io/lt2026)
- [V-snippet] HACS 2027 (High Assurance Crypto Software) se co-ubica con Real World Crypto en Seattle. En 2024 fue por invitación, aunque se aceptaron autopostulaciones. — [HACS Workshop](https://hacs-workshop.github.io)
- [V-oficial] El ranking muestra workshops históricos de criptografía formal ya sin edición activa: FCC (Formal and Computational Cryptography, CORE2018 C) y FMSE (ACM Workshop on Formal Methods in Security Engineering, CORE2018 C). — [CORE portal "Formal"](https://portal.core.edu.au/conf-ranks/?search=Formal&by=all&source=all)

### Inferences
- [Inferido] **CPP 2028** (con POPL 2028) tendría su plazo hacia la primera quincena de septiembre de 2027, a juzgar por CPP 2027 (3/10 sep 2026). Entra en la ventana de 12 meses.
- [Inferido] **ETAPS 2028** (TACAS/iFS y satélites) tendría su plazo principal hacia mediados de octubre de 2027, y FMBC 2028 hacia mediados de enero de 2028, ya fuera de la ventana.
- [Inferido] **FM 2027** (Atenas, octubre) tendría su plazo hacia abril–mayo de 2027, pero la página todavía no publica el CFP. Hay que revisarla en enero.
- [Inferido] **CSF 2028** abriría de nuevo un ciclo de verano hacia comienzos de agosto de 2027, como en el ciclo 2027.
- [Inferido] **ITP 2027** tendrá probablemente un Lean workshop o algún workshop de proof engineering co-ubicado, igual que en FLoC 2026, porque ya hay una call for workshops. Sería un sitio de bajo riesgo para presentar el trabajo sin que cuente como publicación.
- [Inferido] Calendario de CICM y ATVA según el patrón histórico (no verificado en esta sesión): CICM suele cerrar en primavera y celebrarse en verano; ATVA cierra hacia mayo y se celebra en octubre o noviembre. Ninguno de los dos encaja especialmente bien con este trabajo.

### Gaps
- No se encontraron los CFP oficiales de SEFM 2027, ATVA 2027, CICM 2027 ni Lean Together 2027. Las fechas de esos eventos son estimaciones.
- No se leyó la call for workshops de ITP 2027 (rocq-prover discourse, 25-nov-2026), así que no se sabe si habrá un Lean workshop en Glasgow.
- No se encontró ningún workshop dedicado específicamente a la verificación de ZK o de pruebas criptográficas mecanizadas con CFP abierto para 2027. Los más cercanos son FMBC, HACS y CSF.

---

## P2. Detalles prácticos por venue: formato, reformateo del borrador IEEE de 6 págs., artefactos, ranking, aceptación y apoyos para estudiantes

### Takeaway
El borrador de 6 págs. IEEE solo encaja sin reformatear en **CSF** (misma plantilla IEEE, pero hay que duplicar la extensión hasta ≤12 págs.). En los demás casos hay que pasar a **LIPIcs** (ITP), **OASIcs** (FMBC), **LNCS** (CAV, NFM, FM) o **ACM acmart** (CPP). Hay evaluación formal de artefactos en CAV, y ITP y CPP esperan los fuentes de la formalización como material suplementario. Los apoyos concretos para estudiantes encontrados son NFM sin cuota de inscripción, exenciones de inscripción para estudiantes en CPP, el mentoring workshop y el apoyo financiero de CAV, y el EMW y las becas de ETAPS.

### Cited Findings
- [V-oficial] ITP 2027: LIPIcs, 16 págs. (regular) o 6 págs. (short, en proceedings), sin apéndice. Material suplementario con los fuentes "expected". — [ITP 2027 CFP](https://discourse.rocq-prover.org/t/itp-2027-call-for-papers/3207)
- [V-oficial] LIPIcs (ITP) es acceso abierto dorado con CC-BY-4.0. — [ITP 2026 CFP](https://itp-conference-2026.github.io/cfp)
- [V-oficial] FMBC 2027: OASIcs, 12 págs. (full) o 6 págs. (short/tool), más 5 págs. de apéndice corto. Extended abstract de 2 págs. fuera de los proceedings. — [FMBC 2027 CfP](https://fmbc.gitlab.io/2027/cfp.html)
- [V-oficial] CSF 2027: IEEE de dos columnas, 12 págs. más bibliografía y apéndices. Proof scripts como suplemento. No describe evaluación de artefactos. — [CSF 2027 CFP](https://www.ieee-security.org/TC/CSF2027/cfp.html)
- [V-oficial] CAV 2027: LNCS. La categoría Case Study tiene 10 págs. (≈ el contenido de 6 págs. IEEE, comprimido). Evaluación de artefactos con registro el 26 abr 2027. — [CAV 2027 CFP](https://conferences.i-cav.org/2027/cfp/)
- [V-oficial] NFM 2027: LNCS. Short case study de 8 págs. con artefactos públicos. Sin cuota de inscripción. — [NFM 2027](https://conf.researchr.org/home/nfm-2027)
- [V-oficial] CPP 2027: ACM acmart/sigplan, 12 págs. Proof scripts "strongly encouraged". No tiene un track de artefactos aparte. Los patrocinadores subsidian la asistencia de estudiantes con exenciones de inscripción. — [CPP 2027](https://popl27.sigplan.org/home/CPP-2027)
- [V-snippet] **ACM es de acceso abierto total desde el 1-ene-2026.** Los autores de instituciones que no participan en ACM Open pagan un APC salvo que tengan exención. En 2026 hubo una tarifa subsidiada de USD 250 (miembros) o USD 350 (no miembros) para conferencias. Esto afecta a CPP (proceedings ACM). — [ACM's Transition to Full Open Access](https://www.acm.org/special-interest-groups/volunteer-resources/acms-transition-to-open-access)
- [V-oficial] ETAPS 2027 incluye un Mentoring Workshop (EMW, 11 abr 2027). — [ETAPS 2027 Satellite Events](https://etaps.org/2027/sat-events)
- [V-snippet] ETAPS ha dado "student scholarships" en ediciones anteriores (página de 2025). Las de 2027 "se anunciarán más adelante". — [ETAPS 2025 Student Scholarship](https://www.etaps.org/2025/student-scholarship)
- [V-oficial] Rankings ICORE2026: CAV A\*, CSF A, TACAS A, ITP B, CPP B, FM B, SEFM B, ATVA B, CICM C, FMBC no rankeado (workshop), NFM no figura. — [CORE portal](https://portal.core.edu.au/conf-ranks/)
- [V-snippet] Tasas de aceptación: FMBC 2026 recibió solo 10 envíos (no se encontró cuántos aceptó). CPP 2027 aceptó 28 artículos (no se encontró el número de envíos). — [Frontmatter FMBC 2026](https://drops.dagstuhl.de/storage/01oasics/oasics-vol142-fmbc2026/OASIcs.FMBC.2026.0/OASIcs.FMBC.2026.0.pdf); [CPP 2027](https://popl27.sigplan.org/home/CPP-2027)

### Inferences
- [Inferido] Esfuerzo de reformateo del borrador (6 págs. IEEE ≈ 12–13 págs. de una columna):
  - FMBC full (12 págs. OASIcs) es el que menos trabajo exige: basta pasar a OASIcs y el contenido actual cabe más o menos tal cual, con el apéndice de 5 págs. para detalles del parser y del ROM.
  - FMBC short o ITP short (6 págs. de una columna) obligarían a recortar a la mitad. No conviene, porque se perderían los teoremas.
  - ITP regular (16 págs.) y CSF (12 págs. IEEE ≈ 24 de una columna) exigen ampliar: más detalle de la formalización (estructura de los 347 submódulos, ejemplos de enunciados Lean, lecciones de proof engineering) para ITP, y más análisis criptográfico (la cota, comparación con BCS/Fiat–Shamir y con Isabelle/STARK) para CSF.
  - CAV case study (10 págs. LNCS) exige recortar un poco.
- [Inferido] CSF tiene rechazo duro y exige tener un autor senior como reserve reviewer, lo que en la práctica pide que el director o un coautor senior firme. CAV (A\*) es muy competitivo para un pregrado como primer autor. Son apuestas de alto riesgo.
- [Inferido] Como el artefacto es axiom-clean (2.709 declaraciones, mathlib), conviene declararlo como fortaleza en ITP y CPP, que piden los fuentes, y someterlo a evaluación de artefactos donde exista (CAV).
- [Inferido] La política de IA de ITP 2027 obliga a declarar en el texto cualquier uso sustantivo de IA en la formalización o en la redacción. Hay que revisarlo frente a la política del proyecto antes de enviar.
- [Inferido] Apoyo económico: si la universidad no está en ACM Open, CPP implicaría un APC (en 2026, USD 250–350 subsidiado). LIPIcs y OASIcs suelen cobrar al organizador, no al autor, y LNCS no cobra en la modalidad estándar. Esto no se verificó venue por venue.

### Gaps
- No se obtuvieron tasas de aceptación oficiales de ITP, CSF, CAV ni NFM.
- No se leyeron las páginas de Financial Support y Mentoring de CAV 2027 ni la de becas de ETAPS 2027 (aún no publicada).
- No se verificó si SIGPLAN PAC (fondos de viaje para estudiantes) sigue vigente en 2027 ni sus requisitos.
- No se verificó si ACM mantiene en 2027 la tarifa subsidiada de APC ni si Colombia califica para exención automática.
- No se verificó la cuota que LIPIcs u OASIcs cobra por artículo ni quién la paga en ITP y FMBC.

---

## P3. ¿Qué revistas encajan? (alcance, indexación, acceso abierto/APC, tiempos)

### Takeaway
Las opciones más realistas y baratas son las **diamante** (sin APC): **LMCS** (Episciences) y **Journal of Formalized Reasoning** (Scopus; dudas sobre su actividad). **JAR** (Springer) es la revista clásica del área: JCR 2025 IF 0,7, Q4 en JCR CS-AI, pero SJR Q2. **Formal Aspects of Computing** pasó a ACM y a acceso abierto dorado. **JLAMP** es la vía natural si el artículo entra en FMBC (special issue). Los cuartiles de Scimago no se pudieron leer directamente porque Cloudflare bloqueó la página.

### Cited Findings
- [V-snippet] **LMCS**: según DOAJ, no cobra publication fees (APC) y usa licencia CC BY. Su FAQ confirma acceso libre y sin page charges. Se aloja en Episciences y está en el consorcio KOALA (financiación 2024–2026). — [DOAJ LMCS](https://doaj.org/toc/1860-5974); [LMCS FAQ](https://lmcs.episciences.org/page/faq); [Episciences sponsors](https://www.episciences.org/sponsors?cat=2377)
- [V-oficial] **Journal of Formalized Reasoning (JFR)**: su alcance son los esfuerzos significativos de formalización automatizada o semiautomatizada (matemática, algoritmos formales, verificación de programas) y anima a adjuntar los scripts formales. Es acceso abierto inmediato bajo CC-BY 3.0, sin APC ni cuota de envío. Está indexada en Scopus, DOAJ, DBLP, MathSciNet y zbMATH. Filtro editorial en 15 días y luego dos revisores que responden en unos 2 meses; las revisiones menores tienen un mes. La página no deja ver el año del último número. — [JFR About](https://jfr.unibo.it/about)
- [V-snippet] **Journal of Automated Reasoning (Springer)**: Journal Metrics da un JCR 2025 de IF 0,7 (publicado en junio de 2026), Q4 en CS-AI (Letpub coincide en Q4 WoS). SciJournal da un SJR 2025 de 0,313 y researcher.life lo pone en Q2 SJR. No se encontró su APC. Las fuentes secundarias no coinciden entre sí. — [Journal Metrics JAR](https://www.journalmetrics.org/journal/journal-of-automated-reasoning); [SciJournal JAR](https://scijournal.org/j-autom-reasoning); [Letpub JAR](https://www.letpub.com/journal-selector/journal/4189); [researcher.life JAR](https://researcher.life/journal/journal-of-automated-reasoning/170)
- [V-snippet] **Formal Aspects of Computing (ACM)**: el editorial de los nuevos editores dice que FAC es ahora una revista de acceso abierto dorado. La lista general de precios de ACM pone el APC de artículo de revista en USD 1.800 (USD 1.300 para miembros), pero no se confirmó que aplique a FAC. ACM es de acceso abierto total desde el 1-ene-2026. — [Editorial FAC 2026 (IRIS-CNR)](https://iris.cnr.it/retrieve/d55a90ad-2bd3-449c-a329-7425e41125de/FAC26EiC.pdf); [ACM Open Access](https://acm.org/publications/openaccess)
- [V-oficial] **JLAMP** (Journal of Logical and Algebraic Methods in Programming): los artículos seleccionados de FMBC 2027 podrán ir a un special issue sobre Formal Methods for Blockchains. — [FMBC 2027 CfP](https://fmbc.gitlab.io/2027/cfp.html)

### Inferences
- [Inferido] Para un primer artículo de pregrado, lo más eficiente es publicar primero en conferencia o workshop (ITP o FMBC) y después extender a revista: el special issue de JLAMP si entra en FMBC, o LMCS o JAR con la versión completa, incluyendo los detalles que la conferencia no deja (estructura del parser, la tabla ROM bajo Q consultas, la cota completa).
- [Inferido] LMCS y JFR evitan cualquier APC, algo relevante sin financiación institucional. JFR conviene confirmarlo antes, porque no se ve actividad reciente.
- [Inferido] FMSD (Springer), TOPLAS (ACM), MSCS (Cambridge) y Journal of Computer Security encajan peor. FMSD y TOPLAS apuntan a herramientas y lenguajes, MSCS a teoría, y JCS es de seguridad general y no premia el artefacto Lean. Son opciones secundarias.

### Gaps
- Scimago (cuartiles SJR) bloqueó el acceso automatizado (desafío de Cloudflare), así que no se verificaron los cuartiles oficiales de LMCS, FAC, FMSD, JFR, MSCS, TOPLAS ni JLAMP.
- No se encontraron tiempos de revisión publicados de JAR, LMCS, FAC ni FMSD.
- No se confirmó el APC de FAC ni la política de APC híbrido de JAR y FMSD (Springer).
- No se confirmó si la financiación de LMCS (KOALA) sigue después de 2026.

---

## P4. ¿Dónde se publicaron las formalizaciones recientes de FRI/STARK/ZK (Lean 4, Isabelle, extracción Rust→Lean)?

### Takeaway
Los dos antecedentes **publicados** más cercanos salieron en **CPP 2022** (AIR de Cairo en Lean 3, StarkWare) y **CSF 2024** (protocolo sumcheck en Isabelle/HOL). Casi todo el trabajo de 2025–2026 (S-two AIR en Lean 4, Isabelle/STARK, ArkLib, FRI más allá de la cota de Johnson, pipeline Rust→Lean) sigue en arXiv, ePrint o GitHub sin venue. El más parecido a NEXUS es **Isabelle/STARK** (Marmsoler, arXiv ago-2026, v3 nov-2026): solidez de un STARK en el **ROM clásico** con Fiat–Shamir adaptativo, FRI y Merkle. Hay que citarlo y compararlo sí o sí.

### Cited Findings
- [V-oficial] "A verified algebraic representation of Cairo program execution" (Avigad, Goldberg, Levit, Seginer, Titelman) verifica en **Lean 3** la codificación AIR de Cairo respecto del sistema STARK. Se presentó en **CPP 2022**, sesión "Security and Distributed Systems". — [Programa CPP 2022](https://popl22.sigplan.org/details/CPP-2022-papers/6/A-verified-algebraic-representation-of-Cairo-program-execution); [arXiv 2109.14534](https://arxiv.org/abs/2109.14534)
- [V-oficial] "Formal Verification of the Sumcheck Protocol" (Garvía Bosshard, Bootle, Sprenger) está en Isabelle/HOL. El campo de comentarios de arXiv dice "Full version of **CSF 2024** paper". — [arXiv 2402.06093](https://arxiv.org/abs/2402.06093)
- [V-oficial] "Formal verification of the S-two AIR" (Avigad, Ganor, Goldberg, Levit, Nir, Seginer, Titelman, 3-jun-2026) prueba en **Lean 4** la solidez de la codificación AIR de Cairo para el prover S-two (circle STARK). Es un preprint de arXiv (cs.CR, cs.LO, cs.PL) sin venue declarado. — [arXiv 2606.04311](https://arxiv.org/abs/2606.04311)
- [V-oficial] "Isabelle/STARK: A Formalization of zk-STARK in Isabelle/HOL" (D. Marmsoler; v1 3-ago-2026, v3 26-nov-2026) es una prueba de solidez de un STARK en Isabelle/HOL. Cubre productores Fiat–Shamir adaptativos y aleatorizados, correlated agreement de FRI, autenticación Merkle y contabilidad del muestreador. Cota concreta: campo primo de 192 bits, traza de 1024 y 640 repeticiones de consulta, con aceptación falsa ≤ 2^-137 en el **ROM clásico** para productores dentro de un límite de llamadas al oráculo. No cubre ZK, extracción, QROM ni la implementación desplegada. Es un preprint de arXiv sin venue. — [arXiv 2608.01965](https://arxiv.org/abs/2608.01965)
- [V-snippet] ePrint 2026/858, "FRI Soundness Above the Johnson Bound via Threshold Halving" (Chai y Fan): un teorema de solidez para FRI, STIR y WHIR por encima de la cota de Johnson, con un desarrollo en Lean 4 y Mathlib. Según los propios autores, quedan axiomas pendientes (isomorfismo RS). Es un preprint. — [IACR ePrint 2026/858](https://eprint.iacr.org/2026/858.pdf)
- [V-snippet] ArkLib (proyecto Verified-zkEVM) es una biblioteca Lean 4 de argumentos de conocimiento basada en interactive oracle reductions. No se encontró un artículo de ArkLib con venue. El PR #992 añade la solidez de extremo a extremo de un IOP FRI computable. — [ArkLib (lean-lang use case)](https://lean-lang.org/use-cases/arklib); [ArkLib PR #992](https://github.com/Verified-zkEVM/ArkLib/pull/992); [ArkLib blueprint](https://verified-zkevm.github.io/ArkLib//blueprint.pdf)
- [V-snippet] "A Rust-to-Lean Verification Pipeline with AI Provers: An Experience Report" (Runtime Verification, arXiv 2605.30106, may-2026) combina Charon/Aeneas o hax con ArkLib y CompPoly. No se vio un venue. — [arXiv 2605.30106](https://arxiv.org/abs/2605.30106)
- [V-snippet] Repositorios sin artículo arbitrado: CertiFRI (verificador FRI con prueba de solidez en Lean 4; solo el verificador está certificado), zksecurity/simple-rbr-fri (Lean 4, formaliza el Teorema 5.2 de solidez round-by-round de Garreta–Mohnblatt–Wagner) y zksecurity/CompStark (STARK sobre Plonky3 en Lean 4, con knowledge soundness como IOP). — [CertiFRI](https://github.com/argumentcomputer/CertiFRI); [simple-rbr-fri](https://github.com/zksecurity/simple-rbr-fri); [CompStark](https://github.com/zksecurity/CompStark)
- [V-snippet] "Soundness of the GKR Protocol for Sparse-Merkle Updates, with a Machine-Checked Core" (arXiv 2610.05335) es otro preprint de 2026 del mismo nicho. No se revisó su venue. — [arXiv 2610.05335](https://arxiv.org/pdf/2610.05335)
- [V-oficial] FMBC 2026 publicó en OASIcs la charla invitada de Hicks (EF) sobre la verificación de zkEVMs. — [OASIcs.FMBC.2026.2](https://drops.dagstuhl.de/entities/document/10.4230/OASIcs.FMBC.2026.2)

### Inferences
- [Inferido] **Señal de encaje**: CPP (STARK y AIR en Lean) y CSF (protocolo de pruebas interactivas en Isabelle, con un enfoque de seguridad) ya aceptaron trabajos de este nicho, y FMBC trae a la comunidad zkEVM, con charla invitada del EF y un co-editor de 2026 que es el autor de Isabelle/STARK. ITP no tiene un precedente STARK concreto encontrado, pero su temario y la exigencia de artefacto premian una formalización grande en Lean 4 con mathlib.
- [Inferido] **Diferenciación frente a Isabelle/STARK** (crítica para cualquier revisor): NEXUS trabaja a **nivel de bytes**, con parser canónico, sobre Goldilocks y con grinding/PoW. Su selector de consultas está acotado (40 pares distintos en 512 extracciones). Y conecta la formalización con el endurecimiento de un verificador Rust real (eliminó un fallo de aceptación heredado). Ninguno de los dos depende de la conjetura de proximity gaps; hay que revisarlo leyendo la versión v3. Isabelle/STARK no cubre "la corrección de una implementación desplegada", y ese es el hueco que NEXUS aprovecha.
- [Inferido] Como varios competidores (S-two AIR, Isabelle/STARK, ePrint 2026/858) siguen como preprints de 2026, la ventana de novedad sigue abierta, pero se está cerrando. Conviene enviar en el ciclo ene–feb 2027 y no esperar a CPP 2028.

### Gaps
- No se verificaron los venues de Aeneas, Charon, hax ni zkLean. Por lo que recuerdo, Aeneas salió en ICFP 2022 (PACMPL), pero no se comprobó en esta sesión.
- No se encontró ningún artículo arbitrado de ArkLib ni del proyecto Verified-zkEVM con venue identificado.
- No se comprobó si Isabelle/STARK o S-two AIR están en revisión en algún venue de 2027. Si fuera FMBC o ITP, el artículo competiría directamente con ellos.

---

## P5. ¿Hay programas financiados o competencias para ZK verificado que acepten o premien este trabajo?

### Takeaway
El programa relevante es el **zkEVM Formal Verification Project de la Ethereum Foundation** (Verified-zkEVM, unos USD 20 M), que ha dado grants a equipos (por ejemplo, Least Authority para el blueprint Lean de STIR y WHIR). No se encontró una convocatoria abierta, un RFP ni una competencia vigente para individuos o estudiantes. La vía práctica es contribuir a ArkLib o contactar al equipo, no presentarse a un concurso.

### Cited Findings
- [V-snippet] El blog del EF (18-dic-2025) describe el zkEVM Formal Verification Project como una iniciativa de unos USD 20 M para verificar formalmente componentes criptográficos críticos. Fija hitos de seguridad demostrable: "Glamsterdam" (fin de mayo de 2026, 100 bits) y "H-star" (fin de 2026, 128 bits más un argumento formal de seguridad de la arquitectura de recursión). — [EF blog: zkEVM security foundations](https://blog.ethereum.org/2025/12/18/zkevm-security-foundations)
- [V-snippet] Least Authority recibió un grant del programa Verified zkEVM del EF para construir un blueprint en Lean de STIR y WHIR. No se confirmó la fecha. — [Least Authority: Advancing zkVMs with Formal Verification](https://leastauthority.com/?p=9690)
- [V-oficial] Alexander Hicks (EF) presentó en FMBC 2026 la verificación a gran escala de zkEVMs, lo que muestra que la comunidad EF participa en ese workshop. — [OASIcs.FMBC.2026.2](https://drops.dagstuhl.de/entities/document/10.4230/OASIcs.FMBC.2026.2)
- [V-snippet] La página pq.ethereum.org/blog/formal-verification-zkevm aparecía en la búsqueda, pero devolvió 404 al abrirla. — [pq.ethereum.org (404 al consultar)](https://pq.ethereum.org/blog/formal-verification-zkevm/)

### Inferences
- [Inferido] El trabajo de NEXUS (solidez de un verificador FRI y AIR a nivel de bytes en Lean 4 con mathlib, más el endurecimiento de Rust) toca de lleno el objetivo de Verified-zkEVM. Un contacto directo (issue o PR en ArkLib, o un correo al equipo) o presentarlo en FMBC 2027 podría abrir una vía de grant o de colaboración. No hay evidencia de un mecanismo formal de postulación individual.
- [Inferido] Al ser Goldilocks y no el stack de un zkEVM concreto, lo más vendible ante el EF es la metodología ("la formalización guía el endurecimiento del verificador Rust") y la ausencia de dependencia de la conjetura de proximity gaps, que coincide con el énfasis del EF en la seguridad *demostrable*.

### Gaps
- No se encontró una lista oficial de convocatorias abiertas ni de beneficiarios de grants Verified-zkEVM en 2026.
- No se investigaron las iniciativas de verificación formal de ZKProof, los grants de la Starknet Foundation o de Polygon, ni las bug bounties de verificación. Quedan sin cubrir.

---

## P6. Juicio de encaje para un artículo de pregrado como primer autor y secuencia recomendada (12 meses)

### Takeaway
La mejor relación entre encaje y probabilidad es **ITP 2027 (regular, 15 feb 2027)** como objetivo principal, más un **extended abstract de 2 págs. en FMBC 2027 (15 ene)**, que no va a proceedings y por lo tanto no debería generar conflicto de doble envío, para ganar visibilidad ante la comunidad ZK y EF. La alternativa, si no se quiere ampliar a 16 págs., es **FMBC 2027 full paper (12 págs. OASIcs)**. CSF (A) y CAV (A\*) quedan como apuestas ambiciosas. FM 2027 y CPP 2028 son el plan de respaldo para el segundo semestre de 2027.

### Cited Findings
- [V-oficial] Las ventanas que siguen abiertas se solapan: NFM (11 ene), FMBC (15 ene), CAV (20 ene), CSF invierno (28 ene) e ITP (15 feb). Las notificaciones son FMBC el 26 feb, NFM el 26 feb, CSF el 5 abr, CAV el 23 abr e ITP el 26 abr. — [NFM 2027](https://conf.researchr.org/home/nfm-2027); [FMBC 2027 CfP](https://fmbc.gitlab.io/2027/cfp.html); [CAV 2027 CFP](https://conferences.i-cav.org/2027/cfp/); [CSF 2027 CFP](https://www.ieee-security.org/TC/CSF2027/cfp.html); [ITP 2027 CFP](https://discourse.rocq-prover.org/t/itp-2027-call-for-papers/3207)
- [V-oficial] Los extended abstracts de FMBC 2027 no se incluyen en los proceedings. — [FMBC 2027 CfP](https://fmbc.gitlab.io/2027/cfp.html)
- [V-oficial] ITP permite preprints y charlas sobre el trabajo. — [ITP 2026 CFP](https://itp-conference-2026.github.io/cfp)

### Inferences
- [Inferido] **Ranking de encaje** (de mayor a menor), con probabilidad cualitativa para un primer autor de pregrado bien dirigido:
  1. **ITP 2027 regular**: encaje alto, con mathlib, Lean 4 y un artefacto axiom-clean grande; el revisor típico valora el proof engineering. Probabilidad media. CORE B, LIPIcs de acceso abierto. Hay que ampliar a 16 págs. LIPIcs.
  2. **FMBC 2027 full**: encaje alto en tema (ZK y primitivas criptográficas de blockchain), comunidad pequeña (10 envíos en 2026) y revisores con contexto. Probabilidad media-alta. Workshop sin ranking CORE, pero en OASIcs y con vía a JLAMP. Requiere poco reformateo.
  3. **CPP 2028** (plazo estimado sep 2027): encaje alto, con precedente STARK y AIR en 2022. Probabilidad media. CORE B. Formato ACM de 12 págs. y posible APC de ACM Open.
  4. **CSF 2027 invierno**: encaje medio-alto (computer-aided cryptography, precedente sumcheck en 2024), pero el revisor de seguridad exigirá un análisis criptográfico fino de la cota en el ROM y la comparación con Isabelle/STARK. Probabilidad baja-media. CORE A. Mantiene la plantilla IEEE, pero pide 12 págs.
  5. **NFM 2027 short case study**: encaje medio; theorem proving sí, pero sin enfoque en seguridad. Probabilidad media. Sin cuota de inscripción. Requiere LNCS de 8 págs.
  6. **CAV 2027 case study**: encaje medio y probabilidad baja (A\*, muy competitivo). Requiere LNCS de 10 págs.
  7. **FM 2027** (plazo estimado abr–may 2027): encaje medio. CORE B, con un track de Tests and Proofs.
  8. **SEFM, ATVA, CICM**: encaje bajo-medio. Sirven de respaldo.
- [Inferido] **Secuencia sugerida, sin doble envío**:
  - **Opción A** (máxima calidad del venue): extended abstract en FMBC (15 ene), que no cuenta como publicación (confirmar con los chairs), más ITP regular (15 feb). Si ITP rechaza (26 abr), ir a FM 2027 (≈ may) o CPP 2028 (≈ sep), incorporando las reseñas.
  - **Opción B** (mínimo esfuerzo de reformateo): FMBC full (15 ene). Si rechaza (26 feb), ITP ya no es viable por los plazos; ir a FM 2027 o CPP 2028. Si acepta, extender después a JLAMP o LMCS.
  - CSF y CAV solo si el director o un coautor senior se compromete. CSF exige un reserve reviewer senior y una discusión ética.
- [Inferido] Riesgos específicos para revisores:
  1. La comparación obligatoria con Isabelle/STARK (ROM clásico, Fiat–Shamir adaptativo, FRI) y con S-two AIR y ArkLib.
  2. Explicar con precisión qué cubre la "solidez en el ROM clásico finito" y qué no (QROM, ZK, extracción).
  3. La política de IA de ITP 2027, que obliga a declarar el uso sustantivo de IA en el texto principal.
  4. Anonimizar el repositorio público del artefacto: hay que subir una copia anónima como suplemento en ITP, CPP, CSF y CAV, porque el repositorio actual identifica al autor.
- [Inferido] Las partes (b) gestión de claves ML-DSA y (c) arquitectura blockchain de doble capa no encajan en estos venues salvo FMBC (blockchain), y solo si se aportara una formalización o verificación. Sin ese componente formal no son publicables en FM.

### Gaps
- No se confirmó con los chairs de FMBC que un extended abstract no proceedings cuente como "no publicado" para la política de doble envío de ITP. La inferencia se basa en que no va a proceedings.
- No hay datos públicos de la tasa de aceptación de autores de pregrado en estos venues.
