# Versión en LaTeX de la tesis NEXUS

Esta carpeta contiene la edición en formato académico LaTeX del manuscrito (papel carta, márgenes de 2,54 cm, Times New Roman de 12 pt, interlineado 1,5, sin negrillas en prosa ni bloques de cita).

## Estructura

- `main.tex`: documento maestro, portada institucional, índices y orden de capítulos.
- `main.pdf`: PDF compilado desde `main.tex`.
- `referencias.bib`: base de datos BibTeX con las 57 referencias citadas (estilo `IEEEtran`).
- `capitulos/frontmatter.tex`: Resumen, Abstract y Alcance.
- `capitulos/cap1.tex` a `capitulos/cap7.tex`: los siete capítulos principales.
- `capitulos/anexo_glosario.tex`: Anexo A (glosario de términos y guía de notación).
- `capitulos/anexo_auditoria_stark.tex`: Anexo B (auditoría formal extendida del verificador AIR/FRI y demostraciones en Lean).
- `capitulos/declaracion_ia.tex`: declaración de uso de herramientas de inteligencia artificial conforme a las orientaciones de la Universidad del Rosario.

## Compilación

Compilar desde esta carpeta con `XeLaTeX` y `BibTeX`:

```powershell
xelatex main.tex
bibtex main
xelatex main.tex
xelatex main.tex
```

Las figuras vectoriales se cargan desde `../Figuras/`.

## Fuente vigente

Los archivos `.tex` de esta carpeta son la fuente de esta edición y se corrigen directamente. `scripts/exportar_manuscrito_latex.py` solo sirvió para la conversión inicial desde Markdown: volver a ejecutarlo sobrescribiría la redacción simplificada, la bibliografía BibTeX y las referencias a los anexos.
