# Venues de blockchain / DLT / criptografía financiera / ZK para la tesis NEXUS (corte: 3 de diciembre de 2026)

Convenciones de estas notas:
- **[OFICIAL]**: dato leído en la página oficial del venue (URL citada).
- **[OFICIAL vía buscador]**: dato de la página oficial según el resumen del buscador; el fetch directo falló (p. ej. HTTP 418 en el sitio de ICBC 2027).
- **[AGREGADOR]**: WikiCFP, myhuiban, PaperPilot, prensa cripto, etc. Confirmar antes de usarlo.
- **[INFERIDO]**: estimación propia a partir del ciclo 2025–2026. No es un dato.
- Salidas de la tesis: **(a)** paper IEEE de 6 páginas sobre la mecanización en Lean 4 de la solidez del verificador AIR/FRI; **(c)** arquitectura dual L1/L2 post-cuántica con prototipo en Rust.

---

## 1. Conferencias y talleres académicos: plazos 2027

### Takeaway
A hoy, el envío académico más urgente es **IEEE ICBC 2027** (Toronto, 31 may–4 jun 2027). Su página de convocatoria dice que el plazo vence **hoy, 3 dic 2026**, pero la portada oficial dice **14 dic 2026**, así que hay que confirmarlo ya en el sistema de envío. Hay tipo corto de 4 páginas y póster de 2. Después vienen, en este orden:
1. **WTSC'27**, taller de FC'27: plazo tardío el 4 ene 2027, en LNCS.
2. **FMBC 2027**, taller de ETAPS en Copenhague el 11 abr 2027: CFP sin publicar, plazo estimado a mediados de enero. Es el mejor encaje para (a).
3. **IEEE DAPPS 2027**: plazo estimado a mediados de marzo. Buen encaje para (c).
4. **AFT 2027**: plazo estimado a finales de mayo; tiene un tópico explícito de resiliencia cuántica.
5. **IEEE Blockchain 2027** y **CBT 2027** (ESORICS): plazos estimados a mediados de 2027.

FC'27 (track principal), MCP'27 y BRAIN 2027 ya cerraron.

### Cited Findings

**Financial Cryptography 2027 (FC'27): track principal cerrado**
- FC'27 es la 31.ª edición: del 8 al 12 de febrero de 2027 en el Accra Beach Hotel & Spa, Barbados. Program chairs: Roger Wattenhofer y Arantxa Zapico. Se organiza en cooperación con la IACR. [OFICIAL] — [FC'27](https://ifca.ai/fc27/)
- El envío de papers vencía el 17 sep 2026 y se extendió al 24 sep 2026 ("firm!"). La notificación fue el 5/12 nov 2026 y la versión final de pre-proceedings vence el 22 dic 2026. Es decir, **el track principal ya cerró**. [OFICIAL] — [FC'27 CFP](https://ifca.ai/fc27/cfp.html)
- Formato [OFICIAL] — [FC'27 CFP](https://ifca.ai/fc27/cfp.html):
  - LNCS (plantillas de Springer), solo PDF.
  - Regular: 15 págs + referencias/apéndices. Short paper: 8 págs, sin apéndices, con el título empezando por "Short Paper:". SoK: 20 págs.
  - Envío anónimo; se permite publicar en arXiv/ePrint.
  - Los pósters son solo por invitación (referral desde el track principal).
  - Hay una **rump session** de charlas informales de 5 minutos sobre trabajo en curso.
  - Cada paper exige al menos una inscripción general o académica. El open access es opcional y con costo.
- Entre los tópicos del CFP están "Post-quantum cryptography", "Zero-knowledge succinct arguments", "Distributed consensus protocols" y "Blockchain protocols". [OFICIAL] — [FC'27 CFP](https://ifca.ai/fc27/cfp.html)
- Talleres de FC'27 [OFICIAL] — [FC'27 Workshops](https://ifca.ai/fc27/workshops.html):
  - CAAW'27 (Cryptoasset Analytics)
  - CoDecFin'27
  - DeFi'27
  - MCP'27 (1st Workshop on Multiple Concurrent Proposers)
  - PREDICT'27 (Prediction Markets)
  - Voting'27
  - WTSC'27 (11th Workshop on Trusted Smart Contracts)

**WTSC'27, taller de FC'27 (12 feb 2027, Barbados): todavía abierto**
- Fechas (23:59 AoE) [OFICIAL] — [WTSC'27 CFP](https://ifca.ai/fc27/wtsc/cfp.html):
  - Ronda temprana: abstract 5 nov 2026, envío 20 nov 2026, notificación 7 dic 2026.
  - **Ronda tardía: registro del abstract el 30 dic 2026, envío el 4 ene 2027, notificación el 20 ene 2027.**
- Formato [OFICIAL] — [WTSC'27 CFP](https://ifca.ai/fc27/wtsc/cfp.html):
  - Hasta 15 págs en LNCS, sin contar referencias ni apéndices.
  - Proceedings en Springer LNCS.
  - Envío anónimo.
  - **Exige una declaración de uso de IA antes de la bibliografía.**
  - Acepta además short papers, work-in-progress, demos y pósters; los detalles se piden a los organizadores.
- Tópicos que tocan la tesis: "layer 2++ models, frameworks and applications", la verificación (formal) de propiedades y "consensus and proof-of mechanisms". El CFP **no menciona** post-cuántica ni ZK de forma explícita; lo más cercano es "privacy-preserving contracts". [OFICIAL] — [WTSC'27 CFP](https://ifca.ai/fc27/wtsc/cfp.html)
- Chairs: Andrea Bracciali (Turín) y Massimiliano Sala (Trento). Las ediciones WTSC'17–'25 salieron en LNCS. [OFICIAL] — [WTSC'27](https://ifca.ai/fc27/wtsc/)

**MCP'27, taller de FC'27: cerrado**
- El envío vencía el 24 nov y el 1 dic 2026 (AoE). Notificación el 22 dic 2026, camera-ready el 12 ene 2027 y taller el 12 feb 2027. [OFICIAL] — [MCP'27 CFP](https://ifca.ai/fc27/mcp/cfp.html)
- Tiene dos modalidades [OFICIAL] — [MCP'27 CFP](https://ifca.ai/fc27/mcp/cfp.html):
  - "Talk": 4 págs LNCS, **no archival**, no anónima. Admite trabajo publicado en otro lado.
  - "Paper": 15 págs LNCS, anónimo, con proceedings.
- Tópicos: consenso, disponibilidad de datos, selección de validadores, etc. No menciona post-cuántica. [OFICIAL] — [MCP'27 CFP](https://ifca.ai/fc27/mcp/cfp.html)

**IEEE ICBC 2027: urgente**
- Es la 9.ª IEEE International Conference on Blockchain and Cryptocurrency, presencial, del 31 may al 4 jun 2027 en Toronto. La patrocina IEEE ComSoc. [OFICIAL vía buscador] — [ICBC 2027](https://icbc2027.ieee-icbc.org/); [ComSoc](https://www.comsoc.org/conferences-events/ieee-international-conference-blockchain-and-cryptocurrency-2027)
- **El plazo es contradictorio:**
  - La convocatoria oficial y ComSoc dicen **3 dic 2026**. — [Call for Papers](https://icbc2027.ieee-icbc.org/authors/call-papers); [ComSoc en X](https://x.com/ComSoc/status/2114385754159734797)
  - La portada oficial dice **14 dic 2026** para papers y pósters. — [ICBC 2027](https://icbc2027.ieee-icbc.org/) [OFICIAL vía buscador]
  - WikiCFP y PaperPilot repiten el 3 dic; myhuiban dice 14 ene 2027. — [WikiCFP](http://www.wikicfp.com/cfp/servlet/event.showcfp?copyownerid=90704&eventid=203412); [PaperPilot](https://www.getpaperpilot.com/deadlines/icbc-2027.html); [myhuiban](https://www.myhuiban.com/conference/2955.md) [AGREGADOR]
- Notificación el 19 feb 2027; camera-ready e inscripción el 26 mar 2027. [OFICIAL vía buscador / WikiCFP] — [ICBC 2027](https://icbc2027.ieee-icbc.org/)
- Formato: IEEE a dos columnas [OFICIAL vía buscador] — [CFP ICBC 2027](https://icbc2027.ieee-icbc.org/authors/call-papers):
  - **Full paper: 8 págs. Short paper: 4 págs. Póster: 2 págs. SoK: 16 págs.** Todos sin contar referencias.
  - Revisión doble ciego **con rebuttal**.
  - También hay demos y tutoriales.

**FMBC 2027 (Formal Methods for Blockchains)**
- 11 abr 2027 en Copenhague, como taller de **ETAPS 2027**. Organizan Elvira Albert y Alejandro Hernández-Cerezo (Complutense de Madrid). [OFICIAL] — [FMBC 2027](https://fmbc.gitlab.io/2027/)
- Proceedings previstos en Dagstuhl **OASIcs** (open access, "to be confirmed"). Los mejores papers se invitan a un número especial de JLAMP. [OFICIAL] — [FMBC 2027](https://fmbc.gitlab.io/2027/)
- Entre los tópicos están **"Zero-knowledge proof and its applications in a blockchain setting"**, "blockchain-specific cryptographic primitives or protocols" y los modelos formales de consenso. [OFICIAL] — [FMBC 2027](https://fmbc.gitlab.io/2027/)
- **Plazos 2027 todavía sin publicar.** [OFICIAL] — [FMBC 2027](https://fmbc.gitlab.io/2027/)
- Referencia del ciclo 2026: abstract el 8 ene 2026, paper el 15 ene 2026, taller el 11 abr 2026 en Turín (ETAPS). — [FMBC 2026, 2nd CfP](https://mailman.zih.tu-dresden.de/groups/public/dl/2025/006860.html); [EasyChair FMBC26](https://1www.easychair.org/cfp/FMBC26)

**ACM AFT 2027 (Advances in Financial Technologies)**
- La lista de ediciones dice "AFT 2027: details TBA". No hay CFP, sede ni fechas. [OFICIAL] — [AFT editions](https://aft.ifca.ai/editions.html)
- Referencia del ciclo AFT 2026 (LSE, Londres, 6–9 oct 2026) [OFICIAL] — [AFT'26 CFP](https://aft.ifca.ai/aft26/CFP.html):
  - Registro del abstract el 20 may 2026, paper el 27 may 2026, notificación el 15 jul 2026.
  - Hasta 20 págs en **LIPIcs** (open access), anonimizado.
  - Acepta SoK. Los autores aceptados pueden pedir un "extended abstract" de 3 págs en los proceedings con enlace al paper completo.
  - Entre los tópicos está **"Quantum-resilience in financial technologies"**.
  - El CFP no menciona becas de viaje.
- Ranking: myhuiban la da como CORE B / CCF C. [AGREGADOR] — [myhuiban AFT](https://www.myhuiban.com/conference/4357.md)

**IEEE DAPPS 2027 (Decentralized Applications and Infrastructures)**
- No apareció el CFP 2027. — [CFP dAPPS26](https://cisose.fit.ac.jp/dapps/wp-content/uploads/2026/01/CFP_dAPPS26.pdf)
- Ediciones anteriores [OFICIAL] — [DAPPS (sitio)](https://cisose.fit.ac.jp/dapps/?p=183); [IEEE CS CFP DAPPS 2025](https://www.computer.org/conferences/cfp-dapps-2025):
  - 2026: Fukuoka, 27–30 jul 2026; papers y pósters hasta el 15 mar 2026.
  - 2025: Tucson; plazo el 15 mar 2025.
- Formato: IEEE a doble columna. Regular 10 págs, short 6 págs, póster 2 págs. Doble ciego. [OFICIAL] — mismas fuentes.

**IEEE Blockchain 2027 (serie iThings/GreenCom/CPSCom/SmartData)**
- No encontré el CFP 2027.
- La edición 2026 (9.ª) fue en Exeter (Reino Unido) del 28 al 30 oct 2026: papers de hasta 8 págs en formato IEEE CS, doble ciego estricto. [OFICIAL vía buscador; la página devolvió 404 al pedirla directamente] — [Blockchain 2026 CFP](https://hpcn.exeter.ac.uk/blockchain2026/call4paper.php)

**BRAIN 2027 (taller en IEEE PerCom 2027): cerrado**
- Plazo el 17 nov 2026, extendido al 30 nov 2026. Notificación el 8 ene 2027.
- 6 págs IEEE incluyendo referencias, doble ciego, solo presencial. El taller es el 8 o el 12 de marzo de 2027.
- Tópicos: escalabilidad y pagos layer-2. [OFICIAL] — [BRAIN 2027](https://sites.google.com/unipi.it/brain-2027)

**BRAINS (Blockchain Research & Applications for Innovative Networks and Services)**
- No hay datos de 2027.
- Ediciones anteriores [AGREGADOR] — [myhuiban BRAINS](https://www.myhuiban.com/conference/2956.md); [BRAINS 2025](https://www.blockchain.uzh.ch/events/brains2025/):
  - 2026: Florencia, 13 oct 2026; plazo el 17 may 2026.
  - 2025: Zúrich, 18–21 nov 2025.

**CBT (Cryptocurrencies and Blockchain Technology, taller de ESORICS)**
- La 10.ª edición fue en Roma el 17 sep 2026, junto a ESORICS 2026. Plazo el 17 jun 2026, notificación el 22 jul y camera-ready el 24 ago. Sitio: cbtworkshop.org. No hay CFP 2027. — [CFP CBT 2026 (lista fmindia)](https://mail.cmi.ac.in/mailman3/hyperkitty/list/fmindia@cmi.ac.in/thread/TFAX3MORN7SPXLZLHEPNEQ4AZVNH3XAI/)

**Taller DLT (serie italiana, dltgroup.it)**
- La 8.ª edición fue en Pula (Cerdeña) del 4 al 6 jun 2026, con escuela científica. Plazos entre marzo y mayo de 2026.
- Acepta **papers regulares, short papers y "PhD reports"**, revisados por tres revisores.
- La edición 2025 invitó versiones extendidas a un número especial de revista.
- No hay CFP 2027. — [EasyChair DLT2026](https://easychair.org/cfp/DLT2026); [DLT2026](https://convegni.unica.it/dlt2026/dlt-workshop/)

**BSCI (ACM AsiaCCS)**
- La 7.ª edición fue un taller de AsiaCCS 2025 (Hanoi, 25–29 ago 2025). No encontré datos de 2026 ni de 2027. — [Resultado del buscador (BIT Pure, BSCI 2022)](https://pure.bit.edu.cn/en/publications/bsci-2022-the-4th-acm-international-symposium-on-blockchain-and-s/)

**SBC (Science of Blockchain Conference)**
- SBC 2026 fue en Stanford del 27 al 29 jul 2026. Un listado da el **13 mar 2026 como plazo de propuestas de charla** y el 13 may como fecha de notificación (fuente única). [AGREGADOR] — [CriptoNoticias](https://www.criptonoticias.com/calendario-eventos/the-science-of-blockchain-conference-2026/)
- Tiene talleres satélite, por ejemplo MEV-SBC'26. — [Flashbots collective](https://collective.flashbots.net/t/the-mev-workshop-at-the-science-of-blockchain-conference-2026-mev-sbc-26/5636)
- SBC 2025 fue en Berkeley (IC3, Stanford CBR y Berkeley RDI). — [SBC25](https://rdi.berkeley.edu/SBC25/)

**MARBLE**
- La 7.ª edición fue en Chipre del 16 al 18 sep 2026, con plazo el 28 jun 2026. Full papers de 16 págs y short de 8, en LNCS, doble ciego.
- Es un venue de economía y tokenomics: encaje bajo con NEXUS. Sin CFP 2027. — [EasyChair MARBLE2026](https://easychair.org/cfp/MARBLE2026)
- No encontré ninguna conferencia "Tokenomics 2026/2027".

### Inferences
- **ICBC 2027 short (4 págs) o póster (2 págs)**:
  - Es la opción con mejor relación probabilidad/beneficio para (c) en el corto plazo.
  - Si el plazo real es el 14 dic, el paper IEEE de 6 págs de (a) se puede recortar a 4 (short) o reconvertir.
  - Para (c) cabe un short de 4 págs: "amortización de firmas ML-DSA vía L2 + pruebas STARK + registro de claves", con métricas del prototipo.
  - El doble ciego con rebuttal favorece a un autor de pregrado: no pesa la afiliación.
  - Hay que entrar al sistema de envío hoy para ver cuál plazo rige.
- **WTSC'27 (4 ene 2027)**:
  - Es viable, pero el encaje temático es solo medio: el taller trata de smart contracts y no menciona post-cuántica.
  - Exige 15 págs LNCS, más que el draft de 6 págs.
  - Obliga a viajar a Barbados el 12 feb, con inscripción. Es caro para un estudiante colombiano.
  - Pide declaración de uso de IA.
- **FMBC 2027** es el **mejor encaje para (a)**:
  - El tópico explícito de ZK en blockchain coincide con una mecanización en Lean 4 de la solidez de un verificador STARK.
  - Los proceedings son OASIcs, open access y sin APC para autores.
  - Plazo probable: abstract alrededor del 7–8 ene y paper alrededor del 14–15 ene 2027 [INFERIDO a partir de 2026].
  - Copenhague es más barato y accesible que Barbados.
  - No sé si FMBC tiene una modalidad corta de solo presentación en 2027: verificarlo en cuanto salga el CFP.
- **DAPPS 2027**:
  - Plazo probable alrededor del 15 mar 2027 [INFERIDO: el mismo día en 2025 y 2026].
  - Encaja con (c): arquitectura dApp/infraestructura, con short de 6 págs.
  - Es probablemente el venue IEEE más accesible para un autor de pregrado.
- **AFT 2027**:
  - Plazo probable a finales de mayo de 2027 [INFERIDO].
  - Encaje temático alto: "Quantum-resilience in financial technologies".
  - Pero son 20 págs LIPIcs con nivel exigente. Solo tiene sentido si (c) madura con una evaluación cuantitativa sólida: costo de L1 frente a la amortización en L2.
- **IEEE Blockchain 2027**:
  - Plazo probable entre mayo y julio de 2027, con conferencia en otoño de 2027 [INFERIDO; no se pudo verificar el plazo de 2026].
  - 8 págs IEEE, doble ciego. Encaje medio-alto para (c).
- **CBT 2027**: plazo probable a mediados de junio de 2027 [INFERIDO a partir de CBT 2026]. Encaje alto para (c): seguridad y escalabilidad.
- **DLT 2027 (Italia)**:
  - Plazos probables entre marzo y mayo de 2027 [INFERIDO].
  - La modalidad "PhD report" y la escuela científica lo hacen amigable para estudiantes.
  - Encaje medio: es un venue sobre todo italiano.
- **SBC 2027**: plazo probable de charlas en marzo de 2027 [INFERIDO]. Es un venue de charlas sin proceedings formales, con mucha visibilidad entre investigadores de la industria.

### Gaps
- No pude confirmar cuál plazo de ICBC 2027 rige (3 o 14 dic 2026): el fetch directo del sitio oficial devolvió HTTP 418. Tampoco encontré si ICBC 2027 tiene PhD forum ni becas de viaje para estudiantes.
- No encontré la página de viaje de FC'27 ni información de becas de viaje: el CFP no las menciona.
- No apareció información de 2027 para AFT, DAPPS, IEEE Blockchain, BRAINS, BSCI, CBT, DLT, SBC ni MARBLE.
- No hay tasas de aceptación verificadas para ningún venue.
- No revisé los CFP de CoDecFin'27, DeFi'27, Voting'27 ni PREDICT'27: su encaje temático con NEXUS es bajo.

---

## 2. Revistas (alcance, indexación, OA/APC, tiempos)

### Takeaway
Ninguna revista de blockchain tiene plazos. Sirven para una **versión extendida** de (c) después de una conferencia.
- La de más prestigio es **ACM DLT: Research and Practice**, publicación trimestral y sin costo si no se elige open access.
- La de más impacto métrico es **Blockchain: Research and Applications** (Elsevier, open access, JCR Q1 según agregadores, APC de alrededor de USD 1.600 sin verificar).
- **Frontiers in Blockchain** está en Scopus y en el ESCI, con IF de 2,4 y APC de alrededor de USD 1.150 [AGREGADOR].
- **MDPI Blockchains** es rápida, pero no confirmé que esté en Scopus.
- **MDPI Cryptography** ya publicó en 2026 un paper de arquitectura de blockchains cuántico-resilientes: es una señal directa de encaje.
- **Ledger** y **Cryptoeconomic Systems** tienen un estado incierto.

### Cited Findings
- **ACM Distributed Ledger Technologies: Research and Practice (DLT)**
  - Revista interdisciplinaria trimestral sobre investigación, despliegue y evaluación de DLT. Recibe envíos por mc.manuscriptcentral.com/dlt. — [ACM author submissions](https://www.acm.org/publications/authors/submissions-bottom); [ACM 2021 press release](https://www.acm.org/media-center/2021/september/dlt-cfp)
  - La política general de ACM es no cobrar por enviar ni por publicar; solo hay APC si se elige open access. No encontré una política específica de DLT, y dl.acm.org devolvió 403. — [ACM author submissions](https://www.acm.org/publications/authors/submissions-bottom)
  - Una nota de prensa de 2022 la llama "Transactions on Distributed Ledger Technologies". — [ACM 2022](https://www.acm.org/media-center/2022/october/dlt-inaugural-issue)
- **Blockchain: Research and Applications (Elsevier)**
  - Open access, ISSN 2666-9536, indexada en DOAJ. — [DOAJ](https://doaj.org/toc/2666-9536); [Elsevier shop](https://shop.elsevier.com/journals/blockchain-research-and-applications/2096-7209)
  - Factor de impacto 2025 de 5,6 (5 años: 6,2), JCR Q1. [AGREGADOR] — [journalmetrics](https://www.journalmetrics.org/journal/blockchain-research-and-applications-2)
  - Otros agregadores dan IF de 8,42 con APC de USD 1.600, e IF de 6,5 con clasificación CCF B. Son cifras contradictorias. — [journalsinsights](https://journalsinsights.com/journals/blockchain-research-and-applications); [myhuiban](https://www.myhuiban.com/journal/1225?lang=en_us)
- **Frontiers in Blockchain**
  - La página propia lista Scopus, Web of Science ESCI y DOAJ, con **Impact Factor 2,4 y CiteScore 5,6**. Cobra APC después de la aceptación, con apoyo para instituciones socias. — [Frontiers in Blockchain – about](https://www.frontiersin.org/journals/blockchain/about)
  - El APC sería de USD 1.150. [AGREGADOR] — [researcher.life](https://researcher.life/amp/journal/frontiers-in-blockchain/13825)
- **MDPI Blockchains** (ISSN 2813-5288)
  - Open access, trimestral. Vol. 4, n.º 3 (sep 2026) con 10 artículos. — [Blockchains](https://mdpi.com/journal/blockchains); [Vol 4(3)](https://www.mdpi.com/2813-5288/4/3)
  - Un flyer de julio de 2026 reporta una mediana de 5,7 días hasta la publicación en el primer semestre de 2026. Hay cupones de descuento de APC. — [flyer](https://mdpi-res.com/journals/516/flyer.pdf)
  - No encontré el monto del APC ni confirmación de indexación en Scopus.
- **MDPI Cryptography** (ISSN 2410-387X): publicó "Architecting Quantum-Resilient Blockchains: A Systems Framework for Post-Quantum Security, Governance, and Migration" (10(4):53, 2026). — [MDPI Cryptography](https://www.mdpi.com/2410-387X/10/4/53)
- **Ledger (Pitt)**: la publica Pitt Open Library Publishing y tiene página de envíos activa. Los ítems más recientes visibles son de 2024, así que su actividad es incierta. — [Ledger – submissions](https://ledger.pitt.edu/ojs/ledger/about/submissions); [Ledger – about](https://ledger.pitt.edu/ojs/ledger/about)
- **Cryptoeconomic Systems**: la revista dejó el MIT DCI y pasó a Metagov; las guías de envío del MIT probablemente están desactualizadas. — [MIT DCI – CES](https://www.dci.mit.edu/projects/cryptoeconomic-systems-journal)

### Inferences
- **Ruta recomendada para (c)**:
  1. Primero, una conferencia: ICBC, DAPPS o IEEE Blockchain.
  2. Después, una versión extendida (más de 30 % nuevo) a **ACM DLT**, sin costo en la vía no open access, o a **Frontiers in Blockchain** si se quiere open access con APC moderado.
- **Blockchain: Research and Applications** tiene las mejores métricas, pero el APC (alrededor de USD 1.600, sin verificar) es una barrera sin financiamiento institucional.
- **MDPI Cryptography** es plausible para un artículo de sistemas post-cuánticos y blockchain. Conviene sopesar la percepción de MDPI en el comité.
- No recomiendo **MDPI Blockchains** como primera opción mientras no se confirme Scopus.

### Gaps
- No verifiqué en Scimago el cuartil de ninguna revista: hubo resultados del buscador, pero no fuentes oficiales.
- No investigué los números especiales de IEEE TNSM ni las secciones de blockchain de IEEE Access.
- No encontré tiempos de revisión verificados de ACM DLT ni de Blockchain: Research and Applications.
- No confirmé el APC de Frontiers in Blockchain ni el de MDPI Blockchains en sus páginas oficiales.

---

## 3. Salidas comunitarias e industriales (ethresear.ch, grants, charlas)

### Takeaway
La salida inmediata, sin plazo y con más visibilidad real es un **post en ethresear.ch** con la etiqueta *post-quantum*: el hilo de agregación de firmas post-cuánticas está activo en 2026 y la tesis dialoga directamente con él. Además:
- El **grupo de trabajo "Verified Verifier" de ZKProof** encaja casi a la medida con (a). ZKProof 9 se celebra en 2027, con fecha por anunciar.
- La EF tiene un **equipo post-cuántico desde enero de 2026**. La **Academic Grants Round 2026** abrió del 20 ene al 24 mar 2026 (fuente: página de vista previa), lo que sugiere una ronda 2027 en el mismo periodo [INFERIDO].
- No encontré grants post-cuánticos abiertos de la Solana Foundation.
- EthCC[10] tiene formulario de charlas abierto, sin plazo visible.

### Cited Findings
- **ethresear.ch, etiqueta post-quantum**
  - Lista hilos hasta finales de septiembre de 2026, entre ellos "Post-Quantum Lattice or Hash-Based: One Question, Two Right Answers" y "What if post-quantum Ethereum doesn't need signatures at all?". — [ethresear.ch/tag/post-quantum](https://ethresear.ch/tag/post-quantum)
  - Hilos centrales para NEXUS:
    - "Post Quantum Signature Aggregation: a Folding Approach" (XMSS para conjuntos grandes de validadores). — [ethresear.ch](https://ethresear.ch/t/post-quantum-signature-aggregation-a-folding-approach/23639)
    - "Lattice-based signature aggregation" (Falcon con LaBRADOR, alrededor de 74 KB por 10.000 firmas). — [ethresear.ch](https://ethresear.ch/t/lattice-based-signature-aggregation/22282)
    - "Revisiting Falcon signature aggregation for PQ mempools". — [ethresear.ch](https://ethresear.ch/t/revisiting-falcon-signature-aggregation-for-pq-mempools/24431)
  - Contexto adicional:
    - Una encuesta en hackmd (26 ago 2026) sostiene que la recursión de pruebas es hoy la única ruta de agregación post-cuántica que escala de forma creíble. — [hackmd](https://hackmd.io/@goatresearch/H1G2tOCwGx)
    - El borrador EIP-8292 define el rol de agregador. — [EIP-8292](https://eips.ethereum.org/EIPS/eip-8292)
- **Ethereum Foundation, equipo post-cuántico**
  - En enero de 2026 formó un equipo post-cuántico y anunció un premio de investigación de USD 1M. La prensa discrepa sobre el monto total: USD 1M o USD 2M. [SECUNDARIA] — [The Block](https://www.theblock.co/news/ecosystems/2026-01-24-ethereum-foundation-forms-post-quantum-security-team-adds-1-million-research-prize-386938); [CoinGape](https://coingape.com/ethereum-foundation-allocates-2m-for-post-quantum-defense)
  - La asignación de grants del Q1 2026 incluyó esquemas resistentes a la computación cuántica, análisis de Poseidon y verificación de zkVM. [SECUNDARIA] — [crypto.news](https://crypto.news/ethereum-foundation-q1-2026-grants-double-down-on-zk-cryptography-and-core-protocol-infrastructure/)
- **EF ESP (Ecosystem Support Program)**
  - La página de solicitantes no muestra rondas abiertas, wishlist ni RFP en este momento.
  - Pide trabajo "open-source, non-commercial", lo revisa en 3–6 semanas y paga en ETH. No menciona elegibilidad de estudiantes. [OFICIAL] — [ESP applicants](https://esp.ethereum.foundation/applicants)
- **Academic Grants Round 2026 (AGR26)**
  - Aplicaciones del 20 ene al 24 mar 2026 y anuncios en mayo de 2026.
  - Elegibles: académicos de instituciones acreditadas, investigadores independientes y equipos.
  - Áreas: core protocol, seguridad criptográfica y escalabilidad.
  - Fuente: una URL de *deploy-preview*, no la página final. — [AGR26 (preview)](https://deploy-preview-494--ecosystem-support.netlify.app/rounds/agr26); antecedente: [Academic Grants Round 2025](https://blog.ethereum.org/2025/01/21/academic-round-25)
- **EF PhD Fellowship 2026**: USD 24.000 por becario. Es **solo para doctorado** y cerró el 1 o el 22 abr 2026 (las fuentes discrepan). — [EF blog](https://blog.ethereum.org/2026/02/05/phd-fellowship); [ESP phdfp26](https://esp.ethereum.foundation/rounds/phdfp26)
- **Solana**
  - Anza y Firedancer convergieron en **Falcon** (anuncio del 27 abr 2026). No hay cambio inmediato, pero sí un plan por fases. [OFICIAL] — [Solana quantum readiness](https://solana.com/news/quantum-readiness)
  - No encontré ningún programa de grants post-cuánticos de la Solana Foundation ni de Anza. Project Eleven hizo un testnet post-cuántico para Solana en diciembre de 2025. — [AAP/Cision](https://www.aap.com.au/aapreleases/cision20251216ae47843)
- **ZKProof**
  - ZKProof 8 fue en Roma el 9 y 10 may 2026, con 41 charlas. **ZKProof 9 está anunciado para 2027, con fecha por definir.**
  - Grupos de trabajo: Σ-protocols, PLONK-ish y **"Verified Verifier"**.
  - Invitan a enviar propuestas, investigación e implementaciones a los talleres, y a contribuir en docs.zkproof.org y community.zkproof.org. [OFICIAL] — [zkproof.org](https://zkproof.org/)
- **zkSummit**
  - ZK14 fue en Roma el 7 may 2026. En zkSummit13 las solicitudes de charla cerraron el 15 mar. Es bianual; 2027 sigue sin anunciar. — [zkSummit14](https://zeroknowledge.fm/zksummit14/); [ZK newsletter zkSummit13](https://zeroknowledge.substack.com/p/zksummit13)
- **EthCC[10]**
  - El formulario de charlas está activo y lo revisa un comité. Charlas de 20 min y talleres de 35–55 min.
  - Días 12 al 15 de abril, con tracks "Applied Cryptography", "Core Protocol & Research" y "Security". La página no indica año ni plazo. [OFICIAL] — [EthCC speakers](https://ethcc.io/forms/speakers)
  - Un agregador ubica EthCC 2027 en el Palais des Festivals de Cannes. [AGREGADOR] — [cryptoticker](https://cryptoticker.io/en/crypto-events/ethcc/)

### Inferences
- **ethresear.ch (ya)**:
  - Un post del tipo "Amortizing ML-DSA signatures via an L2 with STARK validity proofs + key registry for rotatable keys", con números del prototipo (415 tests, testbed BFT con ML-DSA-65), cuesta poco y deja un rastro público citable.
  - Encaja con el debate EIP-8141/8292 y lean Ethereum.
  - Recomiendo publicarlo **después** de enviar a cualquier venue doble ciego, o redactarlo sin datos que rompan el anonimato.
- **ZKProof "Verified Verifier"**:
  - El paper (a), con un verificador STARK mecanizado en Lean 4 sin depender de la conjetura de proximity gaps, es justo lo que persigue ese grupo de trabajo.
  - Conviene escribir en community.zkproof.org y estar atento al CFP de ZKProof 9 [INFERIDO: por el ciclo de ZKProof 8, la convocatoria podría salir a inicios de 2027].
- **EF Academic Grants 2027**: probablemente abra entre enero y marzo de 2027 [INFERIDO a partir de AGR25 y AGR26]. La elegibilidad pide institución acreditada o "independent researcher with demonstrated expertise"; un egresado de pregrado con director podría aplicar mejor en equipo con su director.
- **EthCC (abril de 2027)**: aplicar al track "Applied Cryptography" o "Core Protocol & Research". Hay que confirmar el plazo en ethcc.io: históricamente cierra 2 o 3 meses antes [INFERIDO].
- **zkSummit**: si repite el patrón, la convocatoria de charlas cerraría hacia marzo de 2027 [INFERIDO]. Es un público ZK muy técnico, bueno para (a).

### Gaps
- No investigué grants de Starknet/StarkWare ni Devconnect 2026/2027 (las consultas no cupieron en el presupuesto de búsquedas).
- No encontré ningún RFP post-cuántico abierto en el ESP hoy, ni detalles del premio de USD 1M de la EF (bases, plazo, quién puede participar).
- No encontré la fecha ni la sede de ZKProof 9 ni de zkSummit 2027. El año y el plazo de EthCC[10] no son explícitos en la página oficial.

---

## 4. Detalles prácticos por venue (formato, anonimato, ranking, apoyo a estudiantes)

### Takeaway
Hay tres familias de formato:
- **LNCS** (FC, WTSC, MCP, MARBLE): 15 págs regular, 8 short.
- **IEEE a dos columnas** (ICBC, DAPPS, IEEE Blockchain, BRAIN): 4 a 10 págs según el tipo.
- **LIPIcs/OASIcs** (AFT, FMBC): open access sin APC para autores.

Casi todos son doble ciego. ICBC suma rebuttal. Las únicas facilidades para estudiantes que verifiqué son la rump session de FC, los pósters y short papers de ICBC y DAPPS, y los PhD reports de DLT. Los rankings CORE solo los obtuve de agregadores.

### Cited Findings

| Venue | Formato y extensión | Anonimato | Plazo (2027 o estimado) | Fuente |
|---|---|---|---|---|
| ICBC 2027 | IEEE 2 col.; full 8, short 4, póster 2, SoK 16 (sin refs.) | Doble ciego + rebuttal | 3 o 14 dic 2026 (conflicto) | [OFICIAL vía buscador](https://icbc2027.ieee-icbc.org/authors/call-papers) |
| WTSC'27 | LNCS 15 págs + refs.; short/WIP/demo/póster a consultar | Anónimo; declaración de IA | Tardío: 30 dic (abstract) / 4 ene 2027 | [OFICIAL](https://ifca.ai/fc27/wtsc/cfp.html) |
| FC'27 principal | LNCS 15 / short 8 / SoK 20 | Anónimo; arXiv permitido | Cerrado (24 sep 2026) | [OFICIAL](https://ifca.ai/fc27/cfp.html) |
| MCP'27 | LNCS charla 4 (no archival) / paper 15 | Paper anónimo; charla no | Cerrado (1 dic 2026) | [OFICIAL](https://ifca.ai/fc27/mcp/cfp.html) |
| FMBC 2027 | OASIcs (por confirmar) | Sin publicar | Estimado: mediados de ene 2027 [INFERIDO] | [OFICIAL](https://fmbc.gitlab.io/2027/) |
| AFT 2027 | LIPIcs 20 págs (2026) | Anónimo (2026) | Estimado: finales de may 2027 [INFERIDO] | [AFT'26 CFP](https://aft.ifca.ai/aft26/CFP.html) |
| DAPPS 2027 | IEEE; regular 10, short 6, póster 2 (2025–26) | Doble ciego | Estimado: alrededor del 15 mar 2027 [INFERIDO] | [DAPPS](https://cisose.fit.ac.jp/dapps/?p=183) |
| IEEE Blockchain 2027 | IEEE CS 8 págs (2026) | Doble ciego estricto | Estimado: mediados de 2027 [INFERIDO] | [Blockchain 2026](https://hpcn.exeter.ac.uk/blockchain2026/call4paper.php) |
| BRAIN 2027 (PerCom) | IEEE 6 págs incl. refs. | Doble ciego | Cerrado (30 nov 2026) | [OFICIAL](https://sites.google.com/unipi.it/brain-2027) |
| CBT 2027 (ESORICS) | Sin datos | Sin datos | Estimado: mediados de jun 2027 [INFERIDO] | [CBT 2026](https://mail.cmi.ac.in/mailman3/hyperkitty/list/fmindia@cmi.ac.in/thread/TFAX3MORN7SPXLZLHEPNEQ4AZVNH3XAI/) |
| DLT 2027 (Italia) | Regular / short / PhD report | Sin datos | Estimado: mar–may 2027 [INFERIDO] | [DLT2026](https://easychair.org/cfp/DLT2026) |
| MARBLE | LNCS 16 / 8 | Doble ciego | Estimado: alrededor de jun 2027 [INFERIDO] | [MARBLE2026](https://easychair.org/cfp/MARBLE2026) |

- **Rankings, todos sin verificar en el portal de CORE:**
  - AFT figura como "CORE B / CCF C" en un agregador. — [myhuiban AFT](https://www.myhuiban.com/conference/4357.md)
  - ICBC figura como "CORE C" en otro. — [myhuiban ICBC](https://www.myhuiban.com/conference/2955.md)
  - Un documento de envío de CORE 2023 (Data_Addrank_1957) aparece asociado a ICBC con un rango *solicitado* A. No es un rango asignado y no confirmé que el documento sea de ICBC. — [CORE portal PDF](https://portal.core.edu.au/core/media/2023/conference_submission/Data_Addrank_1957.pdf)
  - No obtuve el ranking CORE de FC.
- **Facilidades para estudiantes verificadas:**
  - FC'27 tiene rump session de 5 min sobre trabajo en curso y pósters solo por referral. — [FC'27 CFP](https://ifca.ai/fc27/cfp.html)
  - ICBC 2027 acepta pósters de 2 págs y short de 4. — [ICBC CFP](https://icbc2027.ieee-icbc.org/authors/call-papers)
  - DLT acepta "PhD reports". — [EasyChair DLT2026](https://easychair.org/cfp/DLT2026)
  - AFT permite extended abstracts de 3 págs en los proceedings. — [AFT'26 CFP](https://aft.ifca.ai/aft26/CFP.html)

### Inferences
- Para un autor único de pregrado, las tasas de aceptación implícitas probablemente van de más alta a más baja así [INFERIDO; no hay cifras verificadas]:
  1. Póster ICBC y short DAPPS.
  2. Short ICBC, IEEE Blockchain, DLT y FMBC.
  3. WTSC y CBT.
  4. AFT y FC.
- **Poner al director de la tesis como coautor** aumenta la credibilidad. Es lo usual en estos venues y no cambia la condición de primer autor del estudiante.
- Los formatos LIPIcs y OASIcs (AFT, FMBC) son open access sin costo para el autor. LNCS y los proceedings IEEE exigen inscripción presencial, que es el costo principal: estimo entre USD 400 y 900 de inscripción académica más el viaje [INFERIDO; no verificado].

### Gaps
- No obtuve rankings CORE oficiales: el portal de CORE no se consultó directamente.
- No hay tasas de aceptación verificadas.
- No verifiqué becas de viaje para estudiantes en ningún venue (FC tiene página "Travel" que no revisé; ICBC y AFT no las mencionan en lo consultado).

---

## 5. Dónde se publicaron en 2025–2026 los trabajos sobre blockchains post-cuánticas, agregación de firmas y rollups con STARK (señales de encaje)

### Takeaway
La investigación de punta sobre **firmas post-cuánticas para consenso** se publica:
- en **IACR Communications in Cryptology** (el paper de multifirmas basadas en hash para Ethereum post-cuántico, base de leanSig/leanXMSS);
- en **ePrint y arXiv como preprints**;
- y se discute en **ethresear.ch y los EIP**.

En venues de blockchain el rastro es más débil: un artículo de arquitectura cuántico-resiliente en **MDPI Cryptography** (2026) y varios preprints de 2026 sin venue confirmado. El tópico explícito "Quantum-resilience" de AFT'26 y el de post-cuántica de FC'27 confirman que ambos venues lo consideran dentro de su alcance.

### Cited Findings
- **"Hash-Based Multi-Signatures for Post-Quantum Ethereum"** (Drake, Khovratovich, Kudinov, Wagner) se publicó en **IACR Communications in Cryptology**, vol. 2, n.º 1 (2025), DOI 10.62056/aey7qjp10. Es la versión de ePrint 2025/055. — [ePrint 2025/055](https://eprint.iacr.org/2025/055); [CiC](https://cic.iacr.org/p/2/1/13/pdf)
- Su seguimiento, la instanciación concreta **LeanSig** para la capa de consenso, está en ePrint 2025/1332. — [ePrint 2025/1332](https://eprint.iacr.org/2025/1332)
- "Post-Quantum Blockchains with Agility in Mind" (ePrint 2026/609) evalúa ECDSA, Falcon-512 y ML-DSA sobre 30.000 bloques y 11 M de transacciones. No tiene venue confirmado. — [ePrint 2026/609](https://eprint.iacr.org/2026/609)
- "Evaluating Post-Quantum and Hybrid Signatures for Blockchains" (arXiv 2611.34229) compara 13 configuraciones, entre ellas ML-DSA-44/65/87, Falcon y SLH-DSA. No tiene venue confirmado. — [arXiv 2611.34229](https://arxiv.org/html/2611.34229v1)
- "Quantum Cadence: Post-Quantum Consensus with Multiple Concurrent Proposers" (arXiv 2610.32803) no tiene venue confirmado. — [arXiv 2610.32803](https://arxiv.org/pdf/2610.32803)
- La SoK "Quantum Disruption", sobre cómo los atacantes post-cuánticos reconfiguran la seguridad de blockchain, salió en arXiv en diciembre de 2025. — [arXiv 2512.13333](https://arxiv.org/pdf/2512.13333)
- Una SoK de más de 30 esquemas de agregación post-cuántica multipartita (2021–2026) está en ePrint 2026/2222. — [ePrint 2026/2222](https://eprint.iacr.org/2026/2222)
- "Domain Specific Post Quantum Signatures for Blockchains" (arXiv 2609.24689). — [arXiv 2609.24689](https://arxiv.org/pdf/2609.24689)
- "Architecting Quantum-Resilient Blockchains" se publicó en **MDPI Cryptography** 10(4):53 (2026). — [MDPI](https://www.mdpi.com/2410-387X/10/4/53)
- La agregación de Falcon con LaBRADOR y el plegado de XMSS se discutieron en ethresear.ch; EIP-8292 es un borrador. — [ethresear.ch lattice](https://ethresear.ch/t/lattice-based-signature-aggregation/22282); [folding](https://ethresear.ch/t/post-quantum-signature-aggregation-a-folding-approach/23639); [EIP-8292](https://eips.ethereum.org/EIPS/eip-8292)

### Inferences
- El trabajo de referencia de Ethereum post-cuántico salió en **IACR CiC**, una revista de criptografía y no de blockchain. Eso sugiere que (a) y la parte criptográfica de (c) se valoran más en venues IACR o de criptografía aplicada (los cubre otro investigador) que en venues de blockchain de nivel medio.
- "Quantum Cadence" coincide temáticamente con el taller MCP'27 de FC, pero no confirmé si se envió ahí.
- Muchos trabajos post-cuánticos de 2026 están **solo como preprint**. Hay espacio para que un paper de sistemas como (c) entre en ICBC, DAPPS o IEEE Blockchain con una evaluación cuantitativa propia: tamaño de firma frente a costo en L1 frente a amortización por pruebas STARK.
- Recomiendo **subir (a) y (c) a arXiv o ePrint** cuanto antes. FC, AFT y WTSC lo permiten explícitamente, y es la forma estándar de visibilidad en esta comunidad.

### Gaps
- No pude verificar en qué venue se aceptaron los preprints post-cuánticos de 2026: no revisé las listas de aceptados de ICBC 2026, AFT 2026 ni FC'27.
- No busqué papers específicos de rollups con STARK publicados en 2025–2026 en venues de blockchain; las consultas se enfocaron en firmas post-cuánticas.
