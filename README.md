# NEXUS: tesis, matemáticas y prototipo Rust

Juan Diego Susunaga Velasquez · Universidad del Rosario

Director: Pedro Mario Wightman Rojas

Edición en LaTeX en revisión (18 de diciembre de 2026): el PDF vigente sin negrillas en prosa ni recuadros está en `Documentos/01-Manuscrito/Tesis-NEXUS.pdf` (compilado desde `Documentos/01-Manuscrito/LaTeX/main.tex`, 58 páginas de cuerpo principal más bibliografía BibTeX en estilo IEEE, anexos A y B y declaración de uso de IA siguiendo las orientaciones de la Universidad del Rosario). La edición anterior del 3 de diciembre de 2026 (Word/PDF desde Markdown) se movió a `Documentos/01-Manuscrito/Respaldo-Markdown-2026-12-03/` para evitar confusiones. El estado del arte se actualizó el 1 de diciembre de 2026; el prototipo Rust y el artículo, el 10 de noviembre; las comprobaciones de referencia del manuscrito corresponden al 20 de octubre.

NEXUS estudia firmas digitales poscuánticas, gestión de claves y registros verificables para sistemas en general. La arquitectura blockchain de dos capas sirve como modelo de referencia. Este repositorio reúne el manuscrito, las demostraciones Lean, el prototipo Rust y su evidencia.

## Cómo leer la entrega

| Lectura | Acceso directo | Propósito |
|---|---|---|
| 1. Tesis (LaTeX, vigente) | [PDF de la tesis](Documentos/01-Manuscrito/Tesis-NEXUS.pdf) · [Descargar PDF](https://github.com/JuanDiegoSusunaga/tesis-nexus/raw/refs/heads/main/Documentos/01-Manuscrito/Tesis-NEXUS.pdf) · [Fuentes LaTeX](Documentos/01-Manuscrito/LaTeX/README.md) | Edición vigente en LaTeX (Times New Roman 12, interlineado 1,5, BibTeX estilo IEEE, sin negrillas en prosa ni bloques de cita; cuerpo principal de 58 páginas + anexos A y B + declaración de uso de IA) |
| 1b. Respaldo anterior (3 dic.) | [Carpeta de respaldo](Documentos/01-Manuscrito/Respaldo-Markdown-2026-12-03/) | Edición previa en Word/PDF/Markdown (archivada para no mezclarla con la versión LaTeX) |
| 2. Resultados y objetivos | [Balance de objetivos](Documentos/04-Administrativo-TG2/Entrega-Final/Balance-Objetivos-TG2.md) · [Pendientes](PENDIENTES.md) | Lo alcanzado frente a cada objetivo, con sus límites y el trabajo futuro |
| 3. Matemáticas | [Guía de la formalización Lean](formalizacion/README.md) · [Derivaciones en Word](Documentos/04-Administrativo-TG2/Avances/Derivaciones-Matematicas-TG2-2026-10-12.docx) | Hipótesis, demostraciones y correspondencia con el manuscrito |
| 4. Programa | [Guía del prototipo Rust](nexus/README.md) · [Código y reproducción](nexus/REPRODUCIBILIDAD_TG2.md) | Implementación y casos ensayados |
| 5. Artículo | [PDF en español](Documentos/07-Paper-Lean-Rust/main-es.pdf) · [PDF en inglés](Documentos/07-Paper-Lean-Rust/main.pdf) · [Fuentes](Documentos/07-Paper-Lean-Rust/README.md) | Borrador de seis páginas sobre la formalización Lean y el verificador AIR/FRI en Rust; sin envío ni revisión externa |
| 6. Presentación | [Presentación PDF](Documentos/08-Presentacion-y-Publicacion/Presentacion-Tesis-NEXUS.pdf) | Diapositivas de presentación de la tesis |

Ninguna de estas lecturas requiere instalar herramientas. En la edición LaTeX, el glosario, la guía de notación y la auditoría técnica extendida se ubican al final como Anexos A y B para facilitar la lectura.

## Resultados conservados

| Parte | Evidencia disponible | Alcance |
|---|---|---|
| Manuscrito | [Fuentes, formatos y revisión](Documentos/01-Manuscrito/README.md) | Una tesis con siete capítulos, bibliografía, glosario y notación |
| Matemáticas | [Auditoría Lean del 20 de octubre](Documentos/06-Evidencia-TG2/2026-10-20/Lean-Global/verificacion.json): 2709 declaraciones, 347 submódulos y un módulo raíz | Cotas para el verificador matemático de bytes en un modelo de oráculo aleatorio clásico finito, bajo sus hipótesis |
| Rust | [Registro del ciclo local durable](Documentos/06-Evidencia-TG2/2026-10-20/Ciclo-Local-Durable/verificacion.json): 360 pruebas del workspace y 13 pruebas dirigidas en release | Prototipo local con transferencias, envíos L1, recuperación y persistencia; los conteos corresponden a ejecuciones previas, no se suman |
| Rust, 10 de noviembre | [Contrato vigente](nexus/REPRODUCIBILIDAD_TG2.md#alcance-de-la-rama-principal--10-de-noviembre-de-2026) · [Verificación](nexus/Documentos/06-Evidencia-TG2/2026-11-10/Separacion-Alcance/verification.json): check, build y 415 pruebas tras las [correcciones posteriores](nexus/Documentos/06-Evidencia-TG2/2026-11-10/Correcciones-Verificador-Diario/verification.json) | Posición Merkle, contabilidad de validadores, rechazo de las APIs Groth16 incompletas, durabilidad del diario, autorización de claves L2, bloqueo de emergencia y banco de pruebas BFT local. Es posterior al manuscrito, que no describe estos cambios |
| Integridad | [Manifiesto de archivos](Documentos/04-Administrativo-TG2/Entrega-Final/version-tg2.json) · [Catálogo de afirmaciones](Documentos/04-Administrativo-TG2/Avances/Catalogo-Validacion-2026-10-12/README.md) | Identificación mediante hashes de los documentos, fuentes y registros conservados |

La formalización respalda los teoremas de su modelo. Siguen pendientes la correspondencia universal con el ejecutable Rust, las reducciones concretas indicadas en el balance y el dictamen independiente. La extensión QROM completa de AIR/FRI permanece como trabajo futuro. El AIR escalar del prototipo no acredita la validez general de transacciones L2, finalidad BFT ni seguridad de una blockchain de producción.

## Todo en un repositorio

| Carpeta | Contenido |
|---|---|
| [Documentos/01-Manuscrito](Documentos/01-Manuscrito/) | PDF vigente (`Tesis-NEXUS.pdf`), fuentes `LaTeX/`, `Figuras/` y `Respaldo-Markdown-2026-12-03/` |
| [formalizacion](formalizacion/) | Pruebas Lean 4 y configuración de mathlib |
| [nexus](nexus/) | Workspace Rust completo, pruebas y ejemplo del ciclo local |
| [laboratorio-cuantico](laboratorio-cuantico/README.md) | Laboratorio Qiskit en simulador local: Shor con N = 15 y 21, Grover frente a la cota QROM y efecto del ruido. Trabajo complementario, fuera del cierre activo de TG2 |
| [Documentos/07-Paper-Lean-Rust](Documentos/07-Paper-Lean-Rust/) | Borrador de artículo en español e inglés, con fuentes LaTeX |
| [Documentos/08-Presentacion-y-Publicacion](Documentos/08-Presentacion-y-Publicacion/) | Presentación de sustentación (`Presentacion-Tesis-NEXUS.pdf`) |
| [Documentos/04-Administrativo-TG2/Entrega-Final](Documentos/04-Administrativo-TG2/Entrega-Final/) | Balance, manifiesto e índice de entrega |
| [Documentos/06-Evidencia-TG2](Documentos/06-Evidencia-TG2/) | Informes, fuentes, logs y respaldos por fecha |
| [scripts](scripts/README.md) | Verificadores y herramientas documentales |

El código Rust está incluido como archivos normales en `nexus/`; no hace falta clonar otro repositorio ni inicializar submódulos. Su procedencia se conserva en el manifiesto y en el [repositorio Rust original](https://github.com/JuanDiegoSusunaga/nexus). El ensayo de testnet con unidad de prueba NXS del 30 de octubre queda fuera de esta edición, en la rama [`testnet-experimental`](https://github.com/JuanDiegoSusunaga/nexus/tree/testnet-experimental) de ese repositorio; no forma parte de las afirmaciones de la tesis.

## Comprobar la edición

Solo se requieren Git y Python para estas comprobaciones de integridad; no compilan Lean ni Rust ni regeneran documentos.

```powershell
git clone -c core.longpaths=true https://github.com/JuanDiegoSusunaga/tesis-nexus.git
Set-Location tesis-nexus
python scripts/verificar_version_tg2.py
python scripts/verificar_catalogo_validacion.py
```

Para compilar o repetir experimentos, consultar las [instrucciones de reproducción](scripts/README.md), la [guía Lean](formalizacion/README.md) y la [guía Rust](nexus/REPRODUCIBILIDAD_TG2.md). Las dependencias y cachés de compilación se descargan por separado.

## Seguimiento y antecedentes

[Índice de entrega](Documentos/04-Administrativo-TG2/Entrega-Final/README.md) · [Revisión matemática y obligaciones](formalizacion/REVISION-MANUSCRITO.md) · [Índice de evidencia](Documentos/06-Evidencia-TG2/README.md) · [Bitácora](BITACORA_TG2.md).

Los informes fechados conservan el estado de cada etapa. Las expresiones «sin commit», «sin push» o «local» describen aquellas ejecuciones. La entrega de esta edición, en revisión, no implica dictamen ni aprobación académica.
