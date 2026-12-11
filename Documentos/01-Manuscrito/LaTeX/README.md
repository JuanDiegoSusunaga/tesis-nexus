# Versión en LaTeX de la tesis NEXUS

Esta carpeta contiene la edición en formato académico LaTeX del manuscrito (papel carta, márgenes de 2,54 cm, Times New Roman de 12 pt, interlineado 1,5, sin negrillas en prosa ni bloques de cita).

## Estructura

- `main.tex`: documento maestro, portada institucional, índices y orden de capítulos.
- `main.pdf`: PDF compilado desde `main.tex`.
- `capitulos/frontmatter.tex`: Resumen, Abstract y Alcance.
- `capitulos/cap1.tex` a `capitulos/cap7.tex`: los siete capítulos principales.
- `capitulos/bibliografia.tex`: bibliografía consolidada.
- `capitulos/anexo_glosario.tex`: Anexo A (glosario de términos y guía de notación).
- `capitulos/anexo_auditoria_stark.tex`: Anexo B (auditoría formal extendida del verificador AIR/FRI y demostraciones en Lean).

## Compilación

Compilar desde esta carpeta con `XeLaTeX` (dos pasadas para actualizar índices y referencias):

```powershell
xelatex main.tex
xelatex main.tex
```

Las figuras vectoriales se cargan desde `../Figuras/`.
