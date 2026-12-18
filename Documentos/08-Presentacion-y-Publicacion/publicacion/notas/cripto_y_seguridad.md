# Venues de criptografía y seguridad para los resultados de NEXUS (estado al 2026-12-03)

Convenciones de esta nota:
- **(oficial)** = verificado hoy en la página oficial del evento o publicador (URL al lado).
- **(agregador)** = tomado de un rastreador de deadlines (sec-deadlines.github.io, sslab.skku.edu, DOAJ, Researcher.Life, etc.). Es confiable en la práctica, pero hay que confirmarlo en la página oficial antes de enviar.
- **(estimación)** = no hay CFP 2027 publicado. La fecha se proyecta desde el ciclo 2026 y no es un hecho.
- **(inferido)** = criterio propio o conocimiento general no verificado en esta sesión (rankings CORE, cuartiles, perfil de revistas).
- Todas las fechas son AoE (UTC-12) salvo que se diga lo contrario.

Resultados por publicar (resumen): **(a)** mecanización en Lean 4 de la solidez (soundness) de un verificador STARK/FRI (ROM clásico finito, Fiat–Shamir, grinding, sin la conjetura de proximity gaps) más endurecimiento del verificador en Rust; **(b)** ciclo de vida de llaves ML-DSA: almacenamiento solo de la semilla (seed-only), KeyGen por firma, métrica W, pruebas de salud SP 800-90B, rotación forward-secure por épocas, bloqueo de emergencia y el diseño del Deception Engine; **(c)** arquitectura blockchain de doble capa (el resto la cubre otro investigador).

---

## 1. Venues IACR y su calendario 2027 (PQCrypto, PKC, CHES/TCHES, Euro/Crypto/Asiacrypt, CiC, ToSC/FSE, ACNS y talleres, RWC, Africacrypt, SAC, LATINCRYPT, etc.)

### Takeaway
Las ventanas más cómodas del ciclo 2027 ya cerraron: PQCrypto 2027 (24-nov-2026), PKC 2027 (16-ago-2026), Eurocrypt 2027 (17-sep-2026), CT-RSA 2027 (22-oct-2026) y las propuestas de charla de RWC 2027 (15-oct-2026). Las opciones IACR abiertas y realistas para los próximos meses son ACNS 2027 ciclo 2 (21-ene-2027), TCHES 2027/3 (15-ene-2027) y 2027/4 (15-abr-2027), IACR Communications in Cryptology (rondas trimestrales, acceso abierto diamante), SAC 2027 (~8-feb-2027), Africacrypt 2027 (fecha en conflicto: 15-ene o 19-feb-2027) y, si se celebra, LATINCRYPT 2027. Eurocrypt, Crypto y Asiacrypt son demasiado ambiciosos para (a) y (b) en su forma actual.

### Cited Findings

**Calendario general IACR (lista de eventos)**
- PKC 2027: 1–4 mar 2027, Taipéi. Deadline 16-ago-2026 (**ya pasó**), notificación 26-nov-2026 (oficial) — [IACR Events](https://iacr.org/events/)
- Eurocrypt 2027: 11–15 abr 2027, Eindhoven. Deadline 17-sep-2026 (**ya pasó**), notificación 18-ene-2027 (oficial) — [IACR Events](https://iacr.org/events/)
- CT-RSA 2027: 5–8 abr 2027, San Francisco. Deadline 22-oct-2026 (**ya pasó**) (oficial) — [IACR Events](https://iacr.org/events/)
- FSE 2027 (ToSC): 24–28 may 2027, Maastricht. Último deadline ToSC 23-nov-2026, con envío continuo (agregador) — [IACR Events](https://iacr.org/events/); [sec-deadlines](https://sec-deadlines.github.io/). ToSC es criptografía simétrica y no encaja con (a) ni con (b) (inferido).
- PQConf: 6–7 may 2027, Seattle. Deadline 30-nov-2026 (**ya pasó**) (oficial) — [IACR Events](https://iacr.org/events/)
- Asiacrypt 2027: 13–17 dic 2027, Nagoya. Deadline no publicado (oficial) — [IACR Events](https://iacr.org/events/). Asiacrypt 2026 tuvo su deadline el 22-may-2026 (agregador) — [sec-deadlines](https://sec-deadlines.github.io/). **Estimación:** Asiacrypt 2027 cerrará hacia mayo de 2027.
- Crypto 2027: no aparece en la lista de IACR. Crypto 2026 cerró el 12-feb-2026 (agregador) — [sec-deadlines](https://sec-deadlines.github.io/). **Estimación:** Crypto 2027 cerrará hacia mediados de febrero de 2027.
- WISTP 2027 (Workshop in Information Security Theory and Practice): 19–21 mar 2027, Gabès (Túnez). Deadline **2-ene-2027** (oficial, lista IACR) — [IACR Events](https://iacr.org/events/); [sitio](https://wistp2027.roc.cnam.fr)
- Escuelas para estudiantes: PQCSA Summer School, 5–9 abr 2027, Eindhoven ([pqcsa.eu](https://pqcsa.eu/events.html)), y la escuela de invierno de Cryptography and Machine Learning, 25–28 ene 2027, Milán (oficial) — [IACR Events](https://iacr.org/events/)
- 7.ª NIST PQC Standardization Conference: 9–11 jun 2027, Gaithersburg (lista IACR). El CFP no se ha publicado — [IACR Events](https://iacr.org/events/). Ver también la sección 3.

**PQCrypto 2027**
- 12–14 may 2027, Waterloo (Canadá). Resúmenes 17-nov-2026, artículos completos **24-nov-2026 (ya pasó, sin extensión anunciada)**. Primera notificación 18-ene-2027, rebuttal 25-ene, notificación final 3-feb, versión final 24-feb-2027. El sitio tiene una sección de "Financial Support" con estipendios, pero los montos no aparecen en la portada (oficial) — [pqcrypto2027.ca](https://pqcrypto2027.ca)
- **Estimación:** la siguiente edición (PQCrypto 2028) abriría su CFP a finales de 2027. La periodicidad no está confirmada.

**CHES 2027 / TCHES (deadlines trimestrales)**
- CHES 2027: 6–9 sep 2027, Cancún (México) (oficial) — [CHES 2027](https://ches.iacr.org/2027/)
- Calendario TCHES 2027, marcado como "tentative" (oficial) — [CHES 2027](https://ches.iacr.org/2027/):
  - 2027/1: envío 15-jul-2026 (pasó)
  - 2027/2: envío 15-oct-2026 (pasó), notificación 15-dic-2026
  - **2027/3: envío 15-ene-2027**, rebuttal 23–28 feb, notificación 15-mar-2027, versión final 14-abr-2027
  - **2027/4: envío 15-abr-2027**, rebuttal 23–28 may, notificación 15-jun-2027, versión final 14-jul-2027
- Tiene evaluación de artefactos ("Artifact evaluation is online") (oficial) — [CHES 2027](https://ches.iacr.org/2027/)
- La página de envíos de TCHES (tches.iacr.org) devolvió un bloqueo anti-bots, así que no se pudieron verificar el límite de páginas ni la política de acceso abierto. Por conocimiento general, TCHES es acceso abierto sin APC (diamante) y los artículos aceptados se presentan en CHES (inferido).
- Trabajo relacionado que muestra que CHES/TCHES es el hogar natural de los canales laterales de ML-DSA: el ePrint 2026/056 presenta un ataque de canal lateral sin perfilado contra ML-DSA y muestra que el modo hedged no da protección en ese escenario — [ePrint 2026/056](https://eprint.iacr.org/2026/056)

**IACR Communications in Cryptology (CiC)**
- Acceso abierto **diamante**: "This journal is diamond open access" (oficial) — [cic.iacr.org](https://cic.iacr.org/)
- Última ronda publicada: Vol. 3, número 4, con envío el 26-oct-2026, rebuttal del 30-nov al 4-dic, notificación 22-dic-2026 y versión final 15-ene-2027. **No se han publicado las fechas del Vol. 4 (2027)** (oficial) — [CiC CFP](https://cic.iacr.org/callforpapers)
- Ciclo de unas 8 semanas entre envío y notificación, con rebuttal. Ejemplo: el Vol. 3, número 1 iba del 2-feb-2026 al 31-mar-2026 (oficial) — [cic.iacr.org](https://cic.iacr.org/). **Estimación:** el Vol. 4, número 1 cerraría a inicios de febrero de 2027.
- Formato: artículos regulares de 20 páginas sin contar la bibliografía, artículos largos sin límite (más de 40 páginas puede diferirse), clase LaTeX `iacrcc`, envío anónimo. Admite "secure implementation and optimization in hardware or software" y "real-world aspects of cryptography". El preprint en ePrint no cuenta como publicación previa (oficial) — [CiC CFP](https://cic.iacr.org/callforpapers)

**ACNS 2027 y talleres satélite**
- 28-jun a 1-jul-2027, Royal Holloway (Egham, Reino Unido). Ciclo 1: 24-sep-2026 (pasó). **Ciclo 2: envío 21-ene-2027 AoE, notificación 25-mar-2027 AoE.** Actas en Springer LNCS (oficial) — [ACNS 2027](https://acns2027.isg.rhul.ac.uk/)
- **Premio al mejor artículo estudiantil: EUR 1.500** para el mejor artículo (co)escrito por un estudiante, patrocinado por Springer (oficial) — [ACNS 2027](https://acns2027.isg.rhul.ac.uk/)
- La portada no menciona límite de páginas, anonimato, artefactos ni becas de viaje (oficial, por ausencia) — [ACNS 2027](https://acns2027.isg.rhul.ac.uk/)
- Talleres 2027 (11): AIHWS, AIoTS, CIMSS, CyberAccess, HybridPETS, ISC (Intelligent and Secure Computing), PrivAI-RCPS, RE:VIEW, SiMLA, SPARC y SURFER. **Ninguno trata PQC, gestión de llaves, blockchain ni engaño.** Hay un premio al mejor artículo de taller elegido entre todos los talleres. Cada taller publica su propio calendario (oficial) — [ACNS 2027 Workshops](https://acns2027.isg.rhul.ac.uk/workshops). URLs: [AIoTS](https://aiots2027.github.io), [SiMLA](https://simla-acns.github.io/simla2027/), [ISC](https://acns-isc2027.github.io). No aparece SCI en 2027.

**RWC 2027**
- 5–7 abr 2027, Seattle. Deadline de charlas contribuidas: 15-oct-2026 (**pasó**). **Solicitud de estipendio estudiantil: hasta el 8-ene-2027.** La página no muestra montos (oficial) — [RWC 2027](https://rwc.iacr.org/2027/)
- RWC se presenta como charla, sin actas tradicionales (inferido; la página no lo detalla).

**Africacrypt 2027**
- 7–9 jul 2027, Hôtel Palm Club, Abiyán (Costa de Marfil). Actas Springer LNCS, doble ciego, "all areas of cryptology and information security". Notificación 15-abr-2027. Escuela de verano el 6–7 jul con 60 cupos para posgrado e investigadores jóvenes (oficial) — [Africacrypt 2027](https://africacrypt2027.ci/)
- **Conflicto de fechas:** la sección "Key Dates" dice 15-ene-2027 como fecha firme, mientras que la sección de noticias dice que el deadline se movió del 5-feb al **19-feb-2027** y que "will not move again" — [Africacrypt 2027](https://africacrypt2027.ci/). sec-deadlines registra el 15-ene-2027 — [sec-deadlines](https://sec-deadlines.github.io/). Hay que confirmarlo con los organizadores.

**SAC 2027 (Selected Areas in Cryptography)**
- 23–27 ago 2027 en Victoria, BC (Canadá), con deadline 8-feb-2027 (agregador) — [sec-deadlines](https://sec-deadlines.github.io/). La sede es la University of Victoria (oficial, anuncio) — [sacworkshop.org](https://sacworkshop.org/). El CFP 2027 no está publicado.
- SAC 2026 tuvo dos ciclos: el primero el 2-feb-2026 y el segundo en mayo de 2026 — [SAC 2026 CFP](https://sacworkshop.org/SAC26/cfp.html). **Estimación:** ciclo 1 a comienzos de febrero de 2027 y ciclo 2 hacia mayo de 2027.

**LATINCRYPT**
- No se encontró CFP para 2027. La edición 2025 (9.ª) fue en **Medellín, Colombia**, en octubre de 2025. Su deadline fue el 16-may-2025, con límite de 30 páginas incluidas referencias y apéndices, envío anónimo, actas LNCS y **convocatoria de pósters** — [Latincrypt 2025 CFP](https://ciencias.medellin.unal.edu.co/eventos/latincrypt/call-for-papers.html); [Call for posters 2025](https://ciencias.medellin.unal.edu.co/eventos/latincrypt/images/Call_for_posters_-_Latincrypt_2025.pdf)
- **Estimación:** LATINCRYPT ha sido bienal en años impares, así que una edición 2027 cerraría hacia mayo de 2027. No está anunciada.

**Otros (Indocrypt, CANS, Inscrypt, SPACE)**
- INDOCRYPT 2026 (13–16 dic 2026, Bangalore) cerró el 15-ago-2026. SPACE 2026 es del 16 al 19 de diciembre de 2026 (oficial) — [IACR Events](https://iacr.org/events/). **Estimación:** INDOCRYPT 2027 cerraría hacia agosto de 2027.
- CANS 2027 e Inscrypt 2027 no aparecen en la lista IACR ni en sec-deadlines (ver Gaps).

### Inferences
- **(b) en IACR:** ACNS 2027 ciclo 2 (21-ene) es el mejor equilibrio entre prestigio y realismo para un artículo aplicado de sistemas y criptografía. El premio estudiantil de EUR 1.500 es un incentivo concreto. Pasar del borrador IEEE a LNCS cuesta poco.
- **TCHES** encaja con (b) solo si el artículo se reorienta hacia la seguridad de implementación: medir W junto con la superficie de ataque por canal lateral o volcado de memoria (cold boot, swap, core dumps) del sk expandido frente a la semilla, más benchmarks reproducibles con artefacto. Con un overhead de +0,75 ms por firma y una huella 187× menor como resultados principales, TCHES probablemente lo vería como incremental. Realismo bajo-medio; 2027/4 (15-abr) da más tiempo que 2027/3 (15-ene).
- **CiC** es el destino IACR más natural para **(a)**: acepta artículos largos, es diamante (sin APC), tiene rebuttal, encaja con pruebas formales sobre protocolos y responde en unas 8 semanas. El borrador de 6 páginas debe crecer a unas 15–20 páginas con detalle del modelo y de la mecanización. También sirve para una versión extendida de (b).
- **Eurocrypt/Crypto/Asiacrypt/PKC:** demasiado ambiciosos. (a) es una mecanización de una cota conocida, no un resultado teórico nuevo, y (b) es ingeniería de gestión de llaves. Para un primer artículo de pregrado la probabilidad de aceptación es muy baja. No se recomiendan.
- **PQCrypto:** el ciclo 2027 se perdió. Si se lanza un CFP 2028 a finales de 2027, (b) con el estudio de rotación y SP 800-90B podría encajar en un track de implementación y despliegue. Se recomienda vigilarlo.
- **LATINCRYPT 2027**, si se confirma, es la opción más amigable: es regional, la edición previa fue en Colombia, tiene pósters y actas LNCS. El póster es casi seguro.
- **WISTP 2027** (2-ene) encaja temáticamente con (b), porque trata seguridad práctica, módulos y dispositivos, pero el plazo es muy corto (30 días).

### Gaps
- No se verificaron los límites de páginas ni la política de APC de TCHES (bloqueo anti-bots en tches.iacr.org), ni las tasas de aceptación de ningún venue IACR.
- No hay CFP publicado para Crypto 2027, Asiacrypt 2027, SAC 2027, LATINCRYPT 2027, CANS 2027, Inscrypt 2027 ni INDOCRYPT 2027.
- No se pudo confirmar el estipendio de PQCrypto 2027 (sección "Financial Support" sin detalle visible) ni los montos del estipendio de RWC.
- Rankings CORE: no se verificaron en portal.core.edu.au en esta sesión. Por conocimiento general (CORE2023), Eurocrypt y Crypto son A*, mientras que Asiacrypt, CHES, PKC y FSE son A, y ACNS y SAC son B. PQCrypto, Africacrypt, INDOCRYPT y LATINCRYPT tienen rango bajo o no están rankeados (inferido; **verificar**).
- El estado de los talleres ACNS SCI 2027 no aparece en la lista oficial; probablemente no hay edición 2027.

---

## 2. Conferencias generales de seguridad (EuroS&P, AsiaCCS, ESORICS, ACSAC, CCS, USENIX Security, NDSS, DIMVA, SECRYPT, ARES, SecDev, CSF y afines)

### Takeaway
Para (b), las ventanas abiertas con mejor realismo son SECRYPT 2027 (16-feb-2027 y, para position papers, 25-mar-2027), ACISP 2027 (1-mar-2027), SecureComm 2027 (1-feb-2027), ICICS 2027 (28-feb-2027) y ESORICS 2027 (estimación: ~9-ene y ~21-abr-2027). Para (a) destaca **IEEE CSF 2027 (28-ene-2027)**, que es la venue de seguridad con más tradición en pruebas formales y mecanizadas. Las "Big Four" (CCS 2027 ~15-ene, USENIX Security 2027 ciclo 2 26-ene, NDSS 2028, S&P 2028) están abiertas, pero no son realistas para estos resultados en su estado actual. EuroS&P 2027 cerró el 2-dic-2026 y AsiaCCS 2027 ciclo 2 cierra el 11-dic-2026, lo que es inviable.

### Cited Findings

**IEEE EuroS&P 2027**
- Madrid, 5–9 jul 2027. Registro de resumen 25-nov-2026 y envío **2-dic-2026 (pasó; deadline único)**. Notificación 18-mar-2027 (oficial) — [EuroS&P 2027 CFP](https://eurosp2027.ieee-security.org/cfp.html)
- Hasta 13 páginas de cuerpo, referencias y apéndices ilimitados, plantilla IEEE en A4. Anónimo, sin GitHub ni Google Drive (sugieren Anonymous GitHub). Tiene track SoK. Se espera liberar los artefactos con licencia abierta. Cada artículo aceptado da charla y póster, con presentación presencial obligatoria. Exige declarar el contenido generado por herramientas generativas en los agradecimientos (oficial) — [EuroS&P 2027 CFP](https://eurosp2027.ieee-security.org/cfp.html)

**ACM AsiaCCS 2027**
- Macao, 12–16 jul 2027. Ciclo 1: 21-ago-2026. **Ciclo 2: envío 11-dic-2026 AoE**, rechazo temprano 5-feb-2027, rebuttal 8–12 mar y notificación 31-mar-2027 (oficial) — [AsiaCCS 2027 CFP](https://asiaccs2027.cityu.edu.mo/call-for-papers/)
- 12 páginas sin bibliografía ni apéndices, más hasta 10 páginas adicionales. Formato ACM sigconf a doble columna, doble ciego (se permite arXiv). Apéndice de Open Science y de ética obligatorio (media página), sin evaluación formal de artefactos. Hay ORCID obligatorio, 7 tracks técnicos y una página aparte de Call for Posters (oficial) — [AsiaCCS 2027 CFP](https://asiaccs2027.cityu.edu.mo/call-for-papers/)

**ACM CCS 2027**
- Atlanta, 11–15 oct 2027. Primer deadline 15-ene-2027 (agregador) — [sec-deadlines](https://sec-deadlines.github.io/). Otro rastreador da el 14-ene-2027 y un segundo ciclo ~29-abr-2027, ambos como "expected" (agregador vía búsqueda; [sslab](https://sslab.skku.edu/deadlines.html), sitio caído al consultarlo).
- **El CFP oficial 2027 no está publicado**: la URL esperada devolvió 404. SIGSAC todavía aceptaba propuestas de organización — [SIGSAC CCS proposals](https://sigsac.org/proposal/ccs.html). En el CFP 2026 había un máximo de 7 artículos por autor y por ciclo y no se aceptaban SoK — [CCS 2026 CFP](https://sigsac.org/ccs/CCS2026/call-for/call-for-papers.html)

**USENIX Security 2027**
- Denver, 11–13 ago 2027. Ciclo 1: 25-ago-2026 (pasó), notificación 3-dic-2026. **Ciclo 2: registro obligatorio 19-ene-2027, envío 26-ene-2027 y artefactos 29-ene-2027**. Rechazo temprano 9-mar, rebuttal 8–15 abr y notificación 6-may-2027 (oficial) — [USENIX Sec 27 CFP](https://www.usenix.org/conference/usenixsecurity27/call-for-papers)
- 13 páginas de cuerpo (camera-ready de 20 páginas en total), plantilla obligatoria, anónimo. **Apéndice "Open Science" obligatorio** con enlaces anónimos (anonymous.4open.science, ID "SEC27"), evaluación opcional de artefactos tras la aceptación y máximo 7 artículos por ciclo (oficial) — [USENIX Sec 27 CFP](https://www.usenix.org/conference/usenixsecurity27/call-for-papers)

**NDSS e IEEE S&P**
- NDSS 2027: Seúl, 22–26 mar 2027, último deadline 19-ago-2026 (pasó). NDSS 2028 no está listado (agregador) — [sec-deadlines](https://sec-deadlines.github.io/); [NDSS 2027 CFP](https://www.ndss-symposium.org/ndss2027/submissions/call-for-papers/). **Estimación:** NDSS 2028 tendría ciclos hacia abr y jul de 2027.
- IEEE S&P 2027: Montreal, 17–20 may 2027, último deadline 17-nov-2026 (pasó) (agregador) — [sec-deadlines](https://sec-deadlines.github.io/). **Estimación:** S&P 2028 abriría un primer ciclo hacia junio de 2027.

**ESORICS 2027 y su taller de engaño**
- **No hay CFP oficial 2027.** Un rastreador proyecta un ciclo 1 el ~9-ene-2027 y un ciclo 2 el ~21-abr-2027 como "expected", basados en ESORICS 2026, cuyos deadlines oficiales fueron el 9-ene-2026 y el 21-abr-2026 (estimación) — [ESORICS 2026 CFP (IEEE TC)](https://www.ieee-security.org/Calendar/cfps/cfp-ESORICS2026.html); [EasyChair ESORICS-2026](https://easychair.org/cfp/ESORICS-2026)
- **AD&D 2026 (5th Workshop on Active Defense and Deception)** se coubicó con ESORICS 2026 en Roma el 18-sep-2026. Deadline 10-jun, notificación 15-jul. Temas: canaries, honeypots, casos de uso de engaño, estrategias de respuesta engañosa y moving target defense. Artículos completos de 16 páginas; cortos, position y experience papers de 10 páginas (oficial vía anuncio) — [Anuncio AD&D 2026](https://groups.google.com/g/ias-opportunities/c/GFdgSZGQums); [adnd.work](https://adnd.work)

**DIMVA, IFIP SEC, CSF, SECRYPT y otros con deadlines entre dic-2026 y abr-2027** (fuente única: agregador salvo que se indique)
- DIMVA 2027: Enschede, 30-jun a 2-jul. **Deadline 10-dic-2026** — [sec-deadlines](https://sec-deadlines.github.io/)
- IFIP SEC 2027: Linköping, 14–16 jun. **Deadline 15-dic-2026** — [sec-deadlines](https://sec-deadlines.github.io/)
- **IEEE CSF 2027: Tokio, 13–17 sep. Deadline 28-ene-2027** — [sec-deadlines](https://sec-deadlines.github.io/); el CFP existe en [CSF 2027 CFP](https://www.ieee-security.org/TC/CSF2027/cfp.html), pero no se abrió en esta sesión.
- SecureComm 2027: Hefei, 15–18 oct. Deadline 1-feb-2027 — [sec-deadlines](https://sec-deadlines.github.io/)
- WiSec 2027: Singapur. Deadline 15-feb-2027 — [sec-deadlines](https://sec-deadlines.github.io/)
- **SECRYPT 2027: deadline de artículo regular 16-feb-2027 y de position/regular 25-mar-2027** (oficial) — [SECRYPT](https://secrypt.scitevents.org/). Roma, 20–22 jul 2027 (agregador) — [sec-deadlines](https://sec-deadlines.github.io/). Las actas se envían para evaluación de indexación a Scopus, DBLP, Google Scholar, Semantic Scholar, EI y WoS CPCI, sin garantía (oficial) — [SECRYPT](https://secrypt.scitevents.org/)
- ICICS 2027 (Chengdu, 27–30 oct): deadline 28-feb-2027. PETS 2027: 28-feb-2027. **ACISP 2027 (Melbourne, 7–10 jul): deadline 1-mar-2027.** PST 2027 (Sheffield): 10-abr-2027. SACMAT 2027: 12-feb-2027 — [sec-deadlines](https://sec-deadlines.github.io/)
- DSN 2027 (2-dic-2026) y CODASPY 2027 (23-nov-2026) ya cerraron — [sec-deadlines](https://sec-deadlines.github.io/)

**ACSAC, ARES y SecDev**
- ACSAC 2026 es del 7 al 11 de diciembre de 2026 en Los Ángeles y su último deadline fue el 26-may-2026. ARES 2026 cerró el 9-mar-2026 y SecDev 2026 el 5-feb-2026 (agregador) — [sec-deadlines](https://sec-deadlines.github.io/). **Estimación:** ACSAC 2027 cerraría hacia finales de mayo de 2027, ARES 2027 hacia comienzos de marzo de 2027 (con muchos talleres satélite) y SecDev 2027 hacia comienzos de febrero de 2027.

### Inferences
- **(a) → IEEE CSF 2027 (28-ene)** es la conferencia de seguridad con más afinidad para una mecanización en Lean de la solidez de Fiat–Shamir y FRI. Usa formato IEEE, así que se puede partir del borrador de 6 páginas, aunque habría que ampliarlo bastante. La aceptación es exigente; para un pregrado el realismo es medio-bajo, más alto si hay un coautor senior en métodos formales.
- **(b) → SECRYPT 2027** es la apuesta de mayor probabilidad: tiene dos ventanas (16-feb y 25-mar), una categoría de position paper que sirve para el diseño del Deception Engine e indexación Scopus/DBLP. **ACISP 2027** (1-mar) y **ESORICS 2027** (estimación 9-ene y 21-abr) son pasos intermedios. ESORICS es exigente; ACISP y SECRYPT son razonables.
- **Deception Engine (solo diseño) → AD&D 2027**, si sigue coubicado con ESORICS (estimación: ~jun-2027). Su formato de short o position paper de 10 páginas encaja con un diseño sin evaluación.
- **CCS y USENIX Security 2027:** están técnicamente abiertos (ene-2027), pero (b) compite con un draft IETF que ya describe seed-only con expansión bajo demanda (ver sección 3). Sin una evaluación de ataques (por ejemplo, extracción del sk de memoria en ambos esquemas) y un estudio comparativo amplio, el rechazo temprano es lo más probable. No se recomiendan en 2027.
- **AsiaCCS 2027 ciclo 2 (11-dic):** quedan 8 días, y exige ORCID y apéndices de Open Science y ética. Es inviable con calidad.
- **DIMVA (10-dic) e IFIP SEC (15-dic):** plazos demasiado cortos. Además, DIMVA se enfoca en detección de intrusiones y malware, así que el Deception Engine sin evaluación no encajaría.
- Para (c), la seguridad blockchain cabe en AsiaCCS, ESORICS (y sus talleres, por ejemplo CBT), ACNS y CCS. FC 2027 ya cerró (24-sep-2026) — [IACR Events](https://iacr.org/events/). **Estimación:** FC 2028 cerraría hacia septiembre de 2027.

### Gaps
- No se verificaron las tasas de aceptación ni los rankings CORE de estas conferencias en esta sesión. Por conocimiento general (CORE2023): CCS, USENIX Security, NDSS y S&P son A*; EuroS&P, AsiaCCS, ESORICS, ACSAC, CSF, RAID, PETS y FC son A; DIMVA, ACISP, ICICS, SecureComm, ARES y SECRYPT son B o C (inferido; **verificar** en portal.core.edu.au).
- No se verificaron las becas de viaje estudiantiles (USENIX, CCS y AsiaCCS suelen tenerlas, pero no aparece en las páginas consultadas).
- Faltan CFP oficiales de CCS 2027, ESORICS 2027, ACSAC 2027, ARES 2027, SecDev 2027, NDSS 2028 y S&P 2028.
- No se abrió el CFP de CSF 2027 (límite de páginas, si tiene track de artículos cortos, artefactos).
- No se obtuvieron el límite de páginas ni las tarifas de SECRYPT (las subpáginas no estaban en la portada). Por formato SCITEPRESS habitual: regular ~12 páginas, short ~8, position ~6 (inferido, **verificar**).

---

## 3. Venues específicos de migración PQC, gestión de llaves y engaño (NIST, ICMC, PKI Consortium, ETSI/IQC, IETF, MTD, GameSec)

### Takeaway
El hallazgo clave es que el **draft IETF draft-ietf-pquip-pqc-hsm-constrained (v12, 15-nov-2026, ya en la cola del RFC Editor) describe explícitamente el almacenamiento seed-only, la derivación bajo demanda y el borrado transitorio de la llave expandida**. Eso reduce la novedad de (b) a la métrica W, a la medición, a la combinación con SP 800-90B y rotación por épocas y al Deception Engine, y obliga a citarlo. Como outlets no académicos quedan la lista pqc@ietf.org y LAMPS para aportar datos de medición, la 7.ª conferencia NIST PQC (jun-2027, CFP pendiente) y, para la industria, ICMC 2027 y PKI Consortium. Las convocatorias de ICMC 2027 y de la edición 2026 de PKI Consortium ya cerraron. No se encontró una edición reciente del taller ACM MTD; AD&D es hoy el foro de engaño más activo.

### Cited Findings

**NIST**
- NIST planea la 7.ª PQC Standardization Conference para finales de la primavera o comienzos del verano de 2027, probablemente en Gaithersburg. Consultas en pqc-comments@nist.gov. **El CFP no se ha publicado** — [NIST](https://www.nist.gov/node/1912141); [6.ª conferencia (referencia)](https://csrc.nist.gov/Events/2025/sixth-pqc-standardization-conference). La lista IACR la fecha del 9 al 11 de junio de 2027 — [IACR Events](https://iacr.org/events/)
- Contexto: NIST avanzó 9 candidatos a la tercera ronda de firmas adicionales (mayo de 2026) y HAWK se retiró el 29-jul-2026 — [NIST news](https://www.nist.gov/news-events/news/2026/05/nine-candidates-advance-third-round-additional-digital-signatures-pqc)
- La 6.ª conferencia (24–26 sep 2025) publicó un CFP con artículos aceptados — [6.ª conferencia](https://csrc.nist.gov/Events/2025/sixth-pqc-standardization-conference). **Estimación:** el CFP de la 7.ª saldría con 3–4 meses de antelación (hacia feb–mar 2027).

**IETF (outlet no académico, pero de alto impacto práctico)**
- **draft-ietf-pquip-pqc-hsm-constrained-12** (revisión del 15-nov-2026): Informational del WG PQUIP, "Submitted to IESG for Publication", estado IESG "RFC Ed Queue". La sección 2.1.1 dice que un dispositivo puede guardar solo la semilla y derivar la llave expandida cuando la necesite, y que la semilla es un CSP que "must be safeguarded with the same level of protection as a private key". La sección 2.1.2 señala que re-derivar en cada operación cuesta CPU, latencia y energía, sugiere cachear, y pide que la llave derivada sea transitoria y se borre. La sección 3 da ejemplos de RAM: ML-DSA-87 necesita al menos 79 KB y ML-KEM-768 unos 9 KB, que bajan a ~2,5 KB con expansión perezosa. La sección 2.2 cubre llaves efímeras de KEM. Cita los RFC 9881 y 9935, que recomiendan retener y exportar la semilla. La lista de discusión es pqc@ietf.org (oficial) — [Datatracker](https://datatracker.ietf.org/doc/draft-ietf-pquip-pqc-hsm-constrained/)
- draft-rosomakho-lamps-mldsa-mlkem-seed-only-00 (oct-2026, individual, no aprobado): propone usar la representación seed al codificar llaves privadas para intercambio y retener la semilla — [IETF draft](https://www.ietf.org/archive/id/draft-rosomakho-lamps-mldsa-mlkem-seed-only-00.html)
- draft-connolly-cfrg-ml-dsa-security-considerations-02 (mar-2026): señala que usar la semilla como formato de llave de firma hace imposible crear una llave malformada — [IETF draft](https://www.ietf.org/archive/id/draft-connolly-cfrg-ml-dsa-security-considerations-02.html)

**ICMC 2027 (International Cryptographic Module Conference)**
- Toronto, 12–15 abr 2027. La convocatoria de ponentes cerró, con deadline extendido al 16-nov. Las propuestas tardías solo cuentan como "standby". Selección 23-nov-2026, aceptación 14-dic-2026, diapositivas 22-mar-2027. El tema es "Trust Across the Cryptographic Lifecycle". Busca charlas neutrales de practicantes con experiencia comercial en criptografía, y los ponentes aceptados tienen registro gratis (oficial) — [ICMC speaking](https://icmconference.org/speaking/)

**PKI Consortium PQC Conference**
- La edición actual es en Ámsterdam del 1 al 3 de diciembre de 2026 (en curso hoy). Su convocatoria se abrió el 12-may-2026 en pkic.org/call, con énfasis en experiencia de producción sobre teoría y sin promoción de productos (oficial) — [Anuncio CFP 2026](https://pkic.org/2026/05/12/call-for-proposals-post-quantum-cryptography-conference-in-amsterdam-december-1-3-2026/); [pkic.org/call](https://pkic.org/call). **No hay información de una edición 2027.** **Estimación:** CFP hacia mayo de 2027.

**Engaño y honeytokens**
- **AD&D** (Workshop on Active Defense and Deception), 5.ª edición en ESORICS 2026: canaries, honeypots, engaño y MTD, con short y position papers de 10 páginas (oficial vía anuncio) — [Anuncio AD&D 2026](https://groups.google.com/g/ias-opportunities/c/GFdgSZGQums); [adnd.work](https://adnd.work)
- **ACM MTD (Moving Target Defense):** la búsqueda solo encontró ediciones hasta la 10.ª (26-nov-2023, Copenhague, con CCS) — [MTD 2023](https://cybersecurity.seas.wustl.edu/mtd23). No hay evidencia de una edición en 2026.

**Escuelas y eventos PQC orientados a estudiantes**
- PQCSA Summer School (5–9 abr 2027, Eindhoven) — [pqcsa.eu](https://pqcsa.eu/events.html). La escuela de verano de Africacrypt (6–7 jul 2027, 60 cupos) — [Africacrypt 2027](https://africacrypt2027.ci/). El taller PQC4B '26 (13-dic-2026, Baltimore) ya cerró — [IACR Events](https://iacr.org/events/)

### Inferences
- **Impacto en la estrategia de (b):** el draft PQUIP ya convierte "seed-only + KeyGen bajo demanda + borrado transitorio" en práctica recomendada en vías de ser RFC. Un artículo de (b) debe presentarse como (i) la **primera cuantificación** de esa práctica con la métrica W (bytes × tiempo de residencia) y mediciones en ML-DSA-44/65/87, (ii) su integración con SP 800-90B (RCT/APT y min-entropía de la fuente de la semilla), rotación forward-secure y bloqueo de emergencia, y (iii) una evaluación de amenazas como volcados de memoria o cold boot. Sin (iii), el aporte es de taller o de conferencia B.
- **Contribución IETF realista:** enviar a pqc@ietf.org o a LAMPS los datos medidos (+0,75 ms por firma y huella 187× menor) como evidencia para el debate seed-only. No cuenta como publicación académica, pero da visibilidad y referencias, y no impide publicar después. hsm-constrained ya está en la cola del RFC Editor, así que no admitirá cambios sustantivos.
- **Charla NIST (jun-2027):** si el CFP sale hacia feb–mar 2027, un artículo corto sobre "gestión del ciclo de vida de llaves ML-DSA en la migración" puede encajar. Las conferencias NIST PQC aceptan artículos sobre implementación y despliegue (inferido de la 6.ª edición).
- **ICMC y PKI Consortium** son foros de industria: aceptan sobre todo practicantes y suelen exigir experiencia comercial. Para un estudiante de pregrado el realismo es bajo, salvo como asistente o con un coautor de industria.
- **Deception Engine:** AD&D 2027 (si sigue en ESORICS, ~jun-2027) es el foro más afín. Un honeytoken PQ, es decir llaves señuelo ML-DSA con detección de uso, encaja en "canaries/deception use cases".

### Gaps
- **ETSI/IQC Quantum-Safe Cryptography Conference 2027:** no se investigó en esta sesión (sin datos de fecha ni CFP).
- **NCCoE "Migration to PQC":** no se investigó si acepta contribuciones externas de estudiantes.
- **GameSec 2027:** no se investigó (suele tener deadline hacia mayo–junio; sin verificar).
- No se confirmó el CFP de AD&D 2027 ni su coubicación.
- La cola del RFC Editor puede cambiar de número de RFC o de contenido final; conviene revisar el estado antes de citarlo.

---

## 4. Revistas (Journal of Cryptology, IEEE TIFS/TDSC, ACM TOPS, Computers & Security, JISA, IET Information Security, Cryptography and Communications, DCC, JCEN, MDPI Cryptography)

### Takeaway
Verificado en esta sesión: **IACR CiC es acceso abierto diamante (sin APC)**. **IET Information Security es 100 % acceso abierto (CC BY) con APC de hasta USD 2.800**, aunque contempla exenciones. **MDPI Cryptography tiene IF 2025 de 2,4 (JCR Q2) y CiteScore 6,4, con un APC de unos CHF 1.600–1.800** (dato sin confirmar en MDPI). El resto de perfiles (cuartiles y tiempos) no se pudieron verificar porque los sitios de Springer y Elsevier exigen sesión. Para (b), la ruta de revista más realista es JISA o Computers & Security (Elsevier, híbridas, sin APC si no se elige acceso abierto) o CiC. Journal of Cryptology no es realista.

### Cited Findings
- **IACR Communications in Cryptology:** diamante, rondas trimestrales, 20 páginas para artículo regular y sin límite para el largo, anónima, unas 8 semanas a decisión con rebuttal (oficial) — [cic.iacr.org](https://cic.iacr.org/); [CiC CFP](https://cic.iacr.org/callforpapers)
- **IET Information Security (Wiley/IET):** acceso abierto desde 2021 con licencia CC BY. El APC es de hasta USD 2.800 / GBP 2.180 / EUR 2.550 y hay política de exención — [DOAJ](https://doaj.org/toc/1751-8717). Otros agregadores dan EUR 2.000 / USD 2.200 y CiteScore 3,3, en conflicto con LetPub, que da USD 2.375 y CiteScore 4,2 — [Editage](https://www.editage.com/journal/iet-information-security/); [LetPub](https://www.letpub.com/journal-selector/journal/3448). Hay descuentos por institución con cuenta Wiley OA — [IET FAQ](https://www.theiet.org/publishing/publishing-with-the-iet/publishing-with-iet-journals/faqs)
- **MDPI Cryptography (ISSN 2410-387X):** IF 2025 = 2,4 (JCR 2026), Q2 en Computer Science, Theory & Methods, según el folleto de MDPI — [MDPI flyer](https://mdpi-res.com/journals/213/flyer.pdf). CiteScore 6,4, anunciado en junio de 2026 — [Lista Cryptography (metzdowd)](https://www.metzdowd.com/pipermail/cryptography/2026-June/039586.html). Q1 en Applied Mathematics por CiteScore, según MDPI — [MDPI about](https://www.mdpi.com/journal/cryptography/about). **APC en conflicto:** CHF 1.600 (agregadores) frente a CHF 1.800 (página de número especial de MDPI) — [MDPI SI](https://www.mdpi.com/journal/cryptography/special_issues/Code_Based_Cryptography); [Researcher.Life](https://researcher.life/journal/cryptography/12674). La página oficial de APC devolvió 403.
- **Journal of Information Security and Applications (Elsevier):** IF 2025 = 6,070 según SciJournal, que lo atribuye a JCR — [SciJournal](https://www.scijournal.org/j-of-information-security-applications). Resurchify da un "impact score" de 5,17 (Scopus) — [Resurchify](https://www.resurchify.com/impact/details/21100332403). Hay cifras inconsistentes entre agregadores y ninguna verificada en JCR.
- Journal of Cryptographic Engineering (Springer, [página](https://link.springer.com/journal/13389)) y Designs, Codes and Cryptography ([página](https://link.springer.com/journal/10623)) redirigen a login de Springer, así que **no se pudieron verificar** IF, tiempos ni APC.

### Inferences
Perfiles por conocimiento general, **sin verificar en esta sesión** (todo marcado inferido; confirmar en Scimago/JCR antes de decidir):
- **Journal of Cryptology** (Springer, IACR): Q1. Solo publica resultados teóricos de primer nivel. **No es realista** para (a) ni para (b).
- **IEEE TIFS / IEEE TDSC:** Q1, IF alto. Revisión larga (de 6 a más de 12 meses). Formato IEEE de doble columna, que coincide con el borrador. Híbridas: publicar sin APC es posible y el acceso abierto es opcional. Realismo bajo para un pregrado sin una evaluación amplia. TDSC encaja mejor con (b) como sistema seguro.
- **ACM TOPS:** Q1, revisión lenta. ACM avanza a acceso abierto institucional. Realismo bajo-medio.
- **Computers & Security y JISA** (Elsevier): Q1/Q2, híbridas (sin APC por la vía de suscripción), revisión de 3 a 8 meses. Son las de **mayor realismo para (b)**, una gestión de llaves PQ con evaluación empírica.
- **IET Information Security:** Q2/Q3, acceso abierto obligatorio con APC alto. Solo conviene con exención o con financiación.
- **Cryptography and Communications y DCC** (Springer): orientación matemática (códigos, funciones booleanas, retículos teóricos). **Encajan poco** con (b); para (a) solo si se resalta el análisis de códigos Reed–Solomon y FRI, y aun así es marginal.
- **JCEN** (Springer): ingeniería criptográfica e implementaciones, recibe versiones extendidas de CHES. Es Q2-Q3 (inferido) y encaja bien con (b) si incluye mediciones de implementación. Híbrida (sin APC por la vía estándar).
- **MDPI Cryptography:** revisión rápida y aceptación alta, con IF 2,4 (Q2). Exige APC de unos CHF 1.600–1.800 si no hay exención. Algunos comités en Colombia ven a MDPI con reserva. Es un plan C si se necesita una publicación indexada rápida.
- **CiC** domina para (a) y es plan B para (b): sin costo, con rebuttal y con el sello IACR.

### Gaps
- Cuartiles SJR y JCR verificados de Journal of Cryptology, TIFS, TDSC, TOPS, Computers & Security, JISA, Cryptography and Communications, DCC y JCEN (los sitios de Springer y Elsevier exigen sesión y no se consultó Scimago).
- Tiempos de revisión oficiales (median time to first decision) de las revistas Elsevier, Springer e IEEE.
- APC oficial vigente de MDPI Cryptography (página 403) y de IET Information Security (cifras en conflicto).
- Si CiC está indexada en Scopus o DBLP (la portada no lo dice).

---

## 5. Juicio de encaje y realismo para un primer artículo de pregrado, y calendario priorizado (dic-2026 a dic-2027)

### Takeaway
Ruta recomendada:
- **(a)** ePrint inmediato, después **IEEE CSF 2027 (28-ene-2027)** si se puede ampliar a tiempo, o **CiC** (estimación: ronda de ~feb-2027 o la siguiente) como opción principal sin costo.
- **(b)** ePrint, después **ACNS 2027 ciclo 2 (21-ene-2027)** como meta ambiciosa con premio estudiantil, con plan B en **SECRYPT 2027 (16-feb o 25-mar)**, **ACISP (1-mar)** o **TCHES 2027/4 (15-abr)** si se añade evaluación de amenazas de memoria, y plan C en JISA o Computers & Security.
- **Deception Engine** → AD&D 2027 (estimación: ~jun-2027) o position paper en SECRYPT.

### Cited Findings
Calendario de deadlines desde hoy (2026-12-03), con estado de verificación:

| Fecha (AoE) | Venue | Estado | Fuente |
|---|---|---|---|
| 2026-12-10 | DIMVA 2027 | agregador | [sec-deadlines](https://sec-deadlines.github.io/) |
| 2026-12-11 | ACM AsiaCCS 2027, ciclo 2 | oficial | [AsiaCCS CFP](https://asiaccs2027.cityu.edu.mo/call-for-papers/) |
| 2026-12-15 | IFIP SEC 2027 | agregador | [sec-deadlines](https://sec-deadlines.github.io/) |
| 2027-01-02 | WISTP 2027 | oficial (lista IACR) | [IACR Events](https://iacr.org/events/) |
| 2027-01-08 | RWC 2027: estipendio estudiantil | oficial | [RWC 2027](https://rwc.iacr.org/2027/) |
| ~2027-01-09 | ESORICS 2027, ciclo 1 | estimación | [ESORICS 2026 CFP](https://www.ieee-security.org/Calendar/cfps/cfp-ESORICS2026.html) |
| 2027-01-15 | TCHES 2027/3 (CHES 2027) | oficial (tentativo) | [CHES 2027](https://ches.iacr.org/2027/) |
| 2027-01-15 | ACM CCS 2027, ciclo 1 | agregador (sin CFP oficial) | [sec-deadlines](https://sec-deadlines.github.io/) |
| 2027-01-15 o 02-19 | Africacrypt 2027 | oficial, en conflicto | [Africacrypt 2027](https://africacrypt2027.ci/) |
| 2027-01-19 / 01-26 | USENIX Security 2027, ciclo 2 (registro / envío) | oficial | [USENIX CFP](https://www.usenix.org/conference/usenixsecurity27/call-for-papers) |
| **2027-01-21** | **ACNS 2027, ciclo 2** | oficial | [ACNS 2027](https://acns2027.isg.rhul.ac.uk/) |
| **2027-01-28** | **IEEE CSF 2027** | agregador | [sec-deadlines](https://sec-deadlines.github.io/) |
| ~2027-02 (inicio) | CiC Vol. 4, número 1 | estimación | [cic.iacr.org](https://cic.iacr.org/) |
| 2027-02-01 | SecureComm 2027 | agregador | [sec-deadlines](https://sec-deadlines.github.io/) |
| 2027-02-08 | SAC 2027 | agregador | [sec-deadlines](https://sec-deadlines.github.io/) |
| ~2027-02 (mediados) | Crypto 2027 | estimación | [sec-deadlines](https://sec-deadlines.github.io/) |
| **2027-02-16** | **SECRYPT 2027 (regular)** | oficial | [SECRYPT](https://secrypt.scitevents.org/) |
| 2027-02-28 | ICICS 2027 / PETS 2027 | agregador | [sec-deadlines](https://sec-deadlines.github.io/) |
| **2027-03-01** | **ACISP 2027** | agregador | [sec-deadlines](https://sec-deadlines.github.io/) |
| ~2027-03 (inicio) | ARES 2027 | estimación | [sec-deadlines](https://sec-deadlines.github.io/) |
| ~2027-02/03 | CFP de la 7.ª NIST PQC Conference (evento 9–11 jun) | estimación | [NIST](https://www.nist.gov/node/1912141) |
| **2027-03-25** | **SECRYPT 2027 (position/regular)** | oficial | [SECRYPT](https://secrypt.scitevents.org/) |
| 2027-04-10 | PST 2027 | agregador | [sec-deadlines](https://sec-deadlines.github.io/) |
| **2027-04-15** | **TCHES 2027/4** | oficial (tentativo) | [CHES 2027](https://ches.iacr.org/2027/) |
| ~2027-04-21 / ~04-29 | ESORICS 2027 ciclo 2 / CCS 2027 ciclo 2 | estimación | [ESORICS 2026 CFP](https://www.ieee-security.org/Calendar/cfps/cfp-ESORICS2026.html) |
| ~2027-05 | ACSAC 2027, Asiacrypt 2027, SAC 2027 ciclo 2, LATINCRYPT 2027 (si existe), CFP PKI Consortium | estimación | [sec-deadlines](https://sec-deadlines.github.io/); [Latincrypt 2025](https://ciencias.medellin.unal.edu.co/eventos/latincrypt/call-for-papers.html); [PKIC](https://pkic.org/2026/05/12/call-for-proposals-post-quantum-cryptography-conference-in-amsterdam-december-1-3-2026/) |
| ~2027-06 | AD&D 2027 (con ESORICS) | estimación | [AD&D 2026](https://groups.google.com/g/ias-opportunities/c/GFdgSZGQums) |
| ~2027-07-15 | TCHES 2028/1 | estimación (patrón 2027/1 = 15-jul-2026) | [CHES 2027](https://ches.iacr.org/2027/) |
| ~2027-08 | PKC 2028; USENIX Security 2028, ciclo 1; INDOCRYPT 2027 | estimación | [IACR Events](https://iacr.org/events/) |
| ~2027-09 | ACNS 2028 ciclo 1, FC 2028, Eurocrypt 2028 | estimación | [IACR Events](https://iacr.org/events/) |
| ~2027-10-15 | RWC 2028 (charlas) | estimación (patrón 15-oct-2026) | [RWC 2027](https://rwc.iacr.org/2027/) |

### Inferences
Juicio de realismo por resultado (1 = muy improbable, 5 = muy probable), con un pregrado como primer autor y un director como coautor:
- **(a) Lean/STARK:**
  - CiC: 3/5. Requiere ampliar a ~15–20 páginas y explicitar la diferencia con trabajos previos de verificación formal de FRI.
  - CSF 2027: 2/5.
  - ePrint: 5/5. Recomendado de inmediato para fijar prioridad; no impide el doble ciego en CiC ni en CSF.
  - Eurocrypt/Crypto: 1/5.
  - Las conferencias de métodos formales (ITP, CPP) quedan fuera del alcance de esta nota, pero probablemente son el hogar más natural.
- **(b) gestión del ciclo de vida de ML-DSA:**
  - ACNS ciclo 2: 2,5/5.
  - SECRYPT: 3,5/5.
  - ACISP: 3/5.
  - ESORICS: 2/5.
  - TCHES: 1,5–2/5, y solo con un análisis de amenazas de memoria y canal lateral más artefacto.
  - JISA o Computers & Security: 3/5 (más lentas).
  - CCS o USENIX: 1/5.
  - El factor crítico de novedad es diferenciarse explícitamente de draft-ietf-pquip-pqc-hsm-constrained y de los RFC 9881 y 9935: hay que posicionar W como métrica y aportar mediciones y la integración SP 800-90B + rotación + bloqueo.
- **Deception Engine (solo diseño):** AD&D 2027, 2,5/5 como short o position paper. SECRYPT position paper, 3/5.
- **(c) blockchain:** fuera de foco aquí. Desde la óptica cripto/seguridad, AsiaCCS 2028 o ESORICS 2027 con sus talleres de blockchain, o ACNS 2028, y FC 2028 hacia sep-2027.
- **Formato:** el borrador IEEE de 6 páginas encaja directamente solo en venues IEEE (CSF, SecDev, TIFS, TDSC). ACNS, SAC, Africacrypt, ACISP y LATINCRYPT usan LNCS; CiC usa `iacrcc`; AsiaCCS y CCS usan ACM sigconf; SECRYPT usa SCITEPRESS. Casi todos exigen anonimato, y como el repo es público hay que anonimizar enlaces (anonymous.4open.science) y no citarse en primera persona.
- **Apoyos para estudiantes con evidencia:** premio de EUR 1.500 al mejor artículo estudiantil en ACNS, estipendios de RWC (solicitud hasta el 8-ene-2027), estipendios de PQCrypto (sección "Financial Support"), escuelas PQCSA y Africacrypt, y pósters en LATINCRYPT (patrón 2025).

### Gaps
- No se verificaron tasas de aceptación, rankings CORE ni cuartiles en fuentes primarias. Las notas numéricas de realismo son juicio propio, no datos.
- No se verificaron los venues de métodos formales (ITP 2027, CPP 2028, CAV 2027), que probablemente encajan mejor con (a) que los de cripto.
- No se investigaron ETSI/IQC 2027, NCCoE ni GameSec 2027.
- No se buscó sistemáticamente en ePrint 2025–2026 dónde se publicaron trabajos de gestión de llaves ML-DSA o seed-only. Solo apareció 2026/056 (canal lateral). Esa búsqueda ayudaría a calibrar el destino de (b).
