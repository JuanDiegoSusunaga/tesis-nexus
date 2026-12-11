"""Convierte mecánicamente los capítulos Markdown de la tesis NEXUS a LaTeX limpio.

Este script realiza únicamente transformación mecánica de formato:
- Migra estructura, ecuaciones, 34 tablas, 3 figuras vectoriales, glosario y bibliografía.
- Elimina negrillas en prosa, bloques de cita/recuadros, líneas horizontales y adornos
  editoriales propios de Markdown (por ejemplo, recuadros de «Rol en el arco de la tesis»).
- No reescribe ni parafrasea el contenido del manuscrito.
- No modifica ningún archivo de TG1 ni sobrescribe las fuentes Markdown originales.
"""

from pathlib import Path
import re
import subprocess
import sys

RAIZ = Path(__file__).resolve().parents[1]
DIR_MANUSCRITO = RAIZ / "Documentos" / "01-Manuscrito"
DIR_CAPITULOS = DIR_MANUSCRITO / "Capitulos"
DIR_LATEX = DIR_MANUSCRITO / "LaTeX"
DIR_LATEX_CAPS = DIR_LATEX / "capitulos"

# Patrones de párrafos puramente meta-editoriales que se suprimen en la conversión mecánica.
PATRONES_BLOQUE_OMITIR = [
    re.compile(r"^\*\*Rol en el arco de la tesis\.\*\*", re.I),
    re.compile(r"^\*\*Alcance del capítulo\.\*\*", re.I),
    re.compile(r"^\*Índice local del capítulo;", re.I),
    re.compile(r"^\*Bibliografía consolidada del trabajo\.", re.I),
]

# Prefijos de bloque editorial dentro de citas que se quitan dejando el contenido como prosa normal.
PREFIJOS_CITA_SUAVIZAR = [
    re.compile(r"^\*\*(Validación externa(?: \([^)]+\))?|Validación externa y diseño a contrastar|Conclusión de diseño|Referencia de diseño|Supuestos y límite de composición|Estado funcional|Conexión con el Cap\. \d+|Control de copias del material secreto|Nota|Validación funcional|Procedencia de las cifras)\.\*\*\s*"),
    re.compile(r"^\*Nota de comparación:\*\s*"),
]


def limpiar_markdown_a_pandoc(texto: str, es_capitulo: bool = True) -> str:
    """Aplica limpieza estrictamente mecánica de formato sobre Markdown antes de pasar a Pandoc."""
    # Normalizar saltos de línea
    texto = texto.replace("\r\n", "\n")

    # Quitar encabezado YAML si existe (lo maneja main.tex)
    texto = re.sub(r"^---\n.*?\n---\n+", "", texto, count=1, flags=re.S)

    lineas = texto.splitlines()
    salida = []
    i = 0
    primer_h1_visto = False

    while i < len(lineas):
        linea = lineas[i]
        strip = linea.strip()

        # Suprimir sección redundante "## Referencias del capítulo" al cierre del capítulo
        # (todas las claves ya figuran en la Bibliografía consolidada al final).
        if es_capitulo and re.match(r"^##\s+Referencias del cap[íi]tulo\b", strip, re.I):
            break

        # Quitar líneas horizontales decorativas ---
        if re.match(r"^-{3,}$", strip):
            i += 1
            continue

        # Detectar título de capítulo (# Capítulo X — Título)
        if es_capitulo and re.match(r"^# Capítulo \d+\s*[—-]\s*", strip):
            titulo = re.sub(r"^# Capítulo \d+\s*[—-]\s*", "", strip)
            salida.append(f"# {titulo}")
            primer_h1_visto = True
            i += 1
            # Omitir subtítulo en cursiva inmediato debajo del título del capítulo
            while i < len(lineas) and not lineas[i].strip():
                i += 1
            if i < len(lineas) and re.match(r"^\*[^*]+\*$", lineas[i].strip()):
                i += 1
            salida.append("")
            continue

        # Quitar números manuales redundantes en encabezados ## 1.1 y ### 6.2.1
        # porque LaTeX numera automáticamente secciones y subsecciones.
        m_sec = re.match(r"^(#{2,4})\s+\d+(?:\.\d+)*\.?\s+(.+)$", strip)
        if m_sec and es_capitulo:
            salida.append(f"{m_sec.group(1)} {m_sec.group(2)}")
            i += 1
            continue

        # Omitir etiquetas puramente editoriales de una sola línea en Cap 1
        if strip in ("**Tesis (en una frase).**",):
            i += 1
            continue

        # Quitar prefijo "**Arco narrativo.** " dejando la frase limpia
        if strip.startswith("**Arco narrativo.** "):
            linea = linea.replace("**Arco narrativo.** ", "", 1)
            strip = linea.strip()

        # Bloques de cita (> ...)
        if strip.startswith(">"):
            bloque = []
            while i < len(lineas) and lineas[i].strip().startswith(">"):
                contenido_q = re.sub(r"^>\s?", "", lineas[i].strip())
                bloque.append(contenido_q)
                i += 1
            texto_bloque = " ".join(x for x in bloque if x).strip()
            if any(p.match(texto_bloque) for p in PATRONES_BLOQUE_OMITIR):
                continue
            # Si el bloque entero estaba envuelto en cursivas *...* o negrillas **...**, quitar envoltorio
            if re.match(r"^\*\*[^*].*[^*]\*\*$", texto_bloque) and texto_bloque.count("**") == 2:
                texto_bloque = texto_bloque[2:-2].strip()
            elif re.match(r"^\*[^*].*[^*]\*$", texto_bloque) and texto_bloque.count("*") == 2:
                texto_bloque = texto_bloque[1:-1].strip()
            # Quitar prefijos tipo "**Validación externa.** " para que quede prosa corrida
            for pref in PREFIJOS_CITA_SUAVIZAR:
                texto_bloque = pref.sub("", texto_bloque)
            if texto_bloque:
                salida.append(texto_bloque)
                salida.append("")
            continue

        # Títulos de figuras en formato "**Figura X.Y — Título.**" seguidos de imagen ![...](...)
        m_fig = re.match(r"^\*\*Figura \d+\.\d+\s*[—-]\s*(.+?)\.\*\*$", strip)
        if m_fig:
            titulo_fig = m_fig.group(1).strip()
            # Buscar imagen y fuente en las líneas siguientes
            j = i + 1
            while j < len(lineas) and not lineas[j].strip():
                j += 1
            if j < len(lineas) and lineas[j].strip().startswith("!["):
                m_img = re.search(r"\(([^)]+)\)", lineas[j].strip())
                ruta_img = m_img.group(1) if m_img else ""
                # Cambiar extensión .png por .pdf vectorial y ajustar ruta relativa desde LaTeX/
                ruta_pdf = ruta_img.replace("../Figuras/", "../Figuras/").replace(".png", ".pdf")
                j += 1
                while j < len(lineas) and not lineas[j].strip():
                    j += 1
                nota_fuente = ""
                if j < len(lineas) and lineas[j].strip().startswith("*Fuente:"):
                    nota_fuente = lineas[j].strip().strip("*").strip()
                    j += 1
                caption_completo = f"{titulo_fig}. {nota_fuente}" if nota_fuente else f"{titulo_fig}."
                # Insertar bloque raw LaTeX para la figura
                salida.append("```{=latex}")
                salida.append("\\begin{figure}[htbp]")
                salida.append("\\centering")
                salida.append(f"\\includegraphics[width=\\textwidth]{{{ruta_pdf}}}")
                salida.append(f"\\caption{{{escapar_latex_simple(caption_completo)}}}")
                salida.append("\\end{figure}")
                salida.append("```")
                salida.append("")
                i = j
                continue

        # Títulos de tablas "**Tabla X.Y — Título.**" (con nota opcional posterior) seguidos de tabla Markdown
        m_tab = re.match(r"^\*\*Tabla (\d+\.\d+)\s*[—-]\s*(.+?)\*\*(.*)$", strip)
        if m_tab:
            titulo_tab = m_tab.group(2).strip().rstrip(".")
            nota_extra = m_tab.group(3).strip()
            if nota_extra:
                titulo_tab = f"{titulo_tab}. {quitar_negrillas_linea(nota_extra)}"
            else:
                titulo_tab = f"{titulo_tab}."
            # Verificar que viene una tabla Markdown
            j = i + 1
            while j < len(lineas) and not lineas[j].strip():
                j += 1
            if j < len(lineas) and lineas[j].strip().startswith("|"):
                filas_md = []
                while j < len(lineas) and lineas[j].strip().startswith("|"):
                    filas_md.append(lineas[j].strip())
                    j += 1
                # Insertar tabla Markdown con sintaxis de caption de Pandoc (: Título)
                for f in filas_md:
                    # Eliminar negrillas dentro de las celdas de tabla
                    salida.append(quitar_negrillas_linea(f))
                salida.append("")
                salida.append(f": {titulo_tab}")
                salida.append("")
                i = j
                continue

        # Quitar negrillas en prosa, listas y encabezados de texto
        linea_limpia = quitar_negrillas_linea(linea)
        salida.append(linea_limpia)
        i += 1

    resultado = "\n".join(salida)
    # Normalizar separación antes de $$...$$ para Pandoc
    resultado = re.sub(r"(?<!\$)\$\$(.+?)\$\$(?!\$)", lambda m: "\n\n$$\n" + m.group(1).strip() + "\n$$\n\n", resultado, flags=re.S)
    return re.sub(r"\n{3,}", "\n\n", resultado).strip() + "\n"


def quitar_negrillas_linea(linea: str) -> str:
    """Elimina marcas **...** incluso si contienen expresiones matemáticas $...$ en su interior."""
    # Proteger únicamente bloques display $$...$$ antes de quitar **...**
    partes = re.split(r"(\$\$[\s\S]+?\$\$)", linea)
    for idx in range(0, len(partes), 2):
        # Repetir por si hay varios pares **...** en la misma línea
        seg = partes[idx]
        while "**" in seg:
            nuevo = re.sub(r"\*\*([^\n]+?)\*\*", r"\1", seg)
            if nuevo == seg:
                break
            seg = nuevo
        partes[idx] = seg
    return "".join(partes)


def escapar_latex_simple(texto: str) -> str:
    """Escapa caracteres especiales básicos para captions LaTeX simples."""
    texto = quitar_negrillas_linea(texto)
    reemplazos = [
        ("\\", "\\textbackslash{}"),
        ("&", "\\&"),
        ("%", "\\%"),
        ("#", "\\#"),
        ("_", "\\_"),
    ]
    for a, b in reemplazos:
        texto = texto.replace(a, b)
    return texto


def normalizar_unicode_latex(tex: str) -> str:
    """Reemplaza caracteres matemáticos Unicode residuales por comandos LaTeX seguros."""
    # Agrupar superíndices consecutivos (ej. 2⁻¹⁰ -> 2\ensuremath{^{-10}})
    tex = re.sub(
        r"([⁰⁴⁵⁶⁷⁸⁹⁻]+)",
        lambda m: "\\ensuremath{^{" + m.group(1).translate(str.maketrans("⁰⁴⁵⁶⁷⁸⁹⁻", "0456789-")) + "}}",
        tex,
    )
    mapa = {
        "→": "\\ensuremath{\\rightarrow}",
        "↔": "\\ensuremath{\\leftrightarrow}",
        "≈": "\\ensuremath{\\approx}",
        "≤": "\\ensuremath{\\leq}",
        "≥": "\\ensuremath{\\geq}",
        "Θ": "\\ensuremath{\\Theta}",
        "ξ": "\\ensuremath{\\xi}",
    }
    for ch, repl in mapa.items():
        tex = tex.replace(ch, repl)
    return tex


def pandoc_md_a_tex(markdown_texto: str, top_level: str = "chapter", id_prefix: str = "") -> str:
    """Invoca Pandoc para transformar Markdown limpio en fragmento LaTeX."""
    cmd = [
        "pandoc",
        "-f", "markdown+tex_math_dollars+tex_math_single_backslash+pipe_tables+table_captions+raw_attribute-smart",
        "-t", "latex",
        f"--top-level-division={top_level}",
        "--wrap=none",
    ]
    if id_prefix:
        cmd.append(f"--id-prefix={id_prefix}")
    proc = subprocess.run(
        cmd,
        input=markdown_texto.encode("utf-8"),
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        check=True,
    )
    tex = proc.stdout.decode("utf-8")
    return postprocesar_tex(tex)


def desarmar_textbf(tex: str) -> str:
    """Elimina cualquier \\textbf{...} residual respetando llaves anidadas."""
    marca = "\\textbf{"
    salida = []
    i = 0
    n = len(tex)
    while i < n:
        pos = tex.find(marca, i)
        if pos == -1:
            salida.append(tex[i:])
            break
        salida.append(tex[i:pos])
        j = pos + len(marca)
        profundidad = 1
        while j < n and profundidad > 0:
            if tex[j] == "\\" and j + 1 < n:
                j += 2
                continue
            if tex[j] == "{":
                profundidad += 1
            elif tex[j] == "}":
                profundidad -= 1
            j += 1
        contenido = tex[pos + len(marca) : j - 1]
        salida.append(contenido)
        i = j
    return "".join(salida)


def postprocesar_tex(tex: str) -> str:
    """Ajusta el fragmento LaTeX generado por Pandoc para una maquetación académica limpia."""
    tex = tex.replace("\r\n", "\n")
    # Asegurar que las tablas longtable usen letra pequeña y respeten márgenes sin salirse
    tex = re.sub(
        r"\\begin\{longtable\}",
        r"{\\small\n\\begin{longtable}",
        tex,
    )
    tex = re.sub(
        r"\\end\{longtable\}",
        r"\\end{longtable}\n}",
        tex,
    )
    # Eliminar cualquier \textbf{...} residual incluso con llaves anidadas
    tex = desarmar_textbf(tex)
    tex = normalizar_unicode_latex(tex)
    return tex


def construir_anexo_glosario() -> str:
    """Convierte el glosario y guía de notación en el Anexo A."""
    texto = (DIR_CAPITULOS / "_tesis-glosario.md").read_text(encoding="utf-8")
    texto = limpiar_markdown_a_pandoc(texto, es_capitulo=False)
    # Promover h1 (# Glosario..., # Guía de notación) a secciones dentro del Anexo A
    # y degradar h2 (## ...) a subsecciones.
    lineas_adj = []
    for ln in texto.splitlines():
        if ln.startswith("## "):
            lineas_adj.append("### " + ln[3:])
        elif ln.startswith("# "):
            titulo = re.sub(r"\s*\{\.unnumbered\}\s*$", "", ln[2:]).strip()
            lineas_adj.append("## " + titulo)
        else:
            lineas_adj.append(ln)
    cuerpo = pandoc_md_a_tex("\n".join(lineas_adj), top_level="chapter", id_prefix="anexo-a-")
    return "\\chapter{Glosario de términos y guía de notación}\n\\label{anexo:glosario}\n\n" + cuerpo


def dividir_cap6_y_anexo_b(md_cap6: str) -> tuple[str, str]:
    """Separa las subsecciones extensas 6.7.1–6.7.10 del Capítulo 6 hacia el Anexo B."""
    inicio_m = re.search(r"^### 6\.7\.1\b", md_cap6, flags=re.M)
    fin_m = re.search(r"^## 6\.8\b", md_cap6, flags=re.M)
    if not inicio_m or not fin_m or inicio_m.start() >= fin_m.start():
        return md_cap6, ""

    antes = md_cap6[: inicio_m.start()].rstrip()
    detalle = md_cap6[inicio_m.start() : fin_m.start()].strip()
    despues = md_cap6[fin_m.start() :].lstrip()

    nota_puente = (
        "\n\nEl desarrollo técnico extendido de esta auditoría —incluidos los parámetros "
        "efectivos del verificador STARK, el contraejemplo a la premisa de proximidad, "
        "el verificador vinculado con raíz compartida, el análisis de Merkle y Fiat–Shamir "
        "y la cota conservadora formalizada en Lean 4— se presenta de forma íntegra en el "
        "Anexo B para facilitar la lectura del capítulo.\n\n"
    )
    cap6_aligerado = antes + nota_puente + despues

    # En el Anexo B, promover ### 6.7.X -> ## Título y #### -> ###
    lineas_b = []
    for ln in detalle.splitlines():
        if re.match(r"^####\s+", ln):
            lineas_b.append("### " + re.sub(r"^####\s+", "", ln))
        elif re.match(r"^###\s+6\.7\.\d+\s+", ln):
            lineas_b.append("## " + re.sub(r"^###\s+6\.7\.\d+\s+", "", ln))
        elif re.match(r"^###\s+", ln):
            lineas_b.append("## " + re.sub(r"^###\s+", "", ln))
        else:
            lineas_b.append(ln)
    return cap6_aligerado, "\n".join(lineas_b)


def construir_anexo_auditoria(md_anexo_b: str) -> str:
    """Genera el Anexo B a partir de las secciones 6.7.1–6.7.10."""
    md_limpio = limpiar_markdown_a_pandoc(md_anexo_b, es_capitulo=False)
    cuerpo = pandoc_md_a_tex(md_limpio, top_level="chapter", id_prefix="anexo-b-")
    return (
        "\\chapter{Auditoría formal extendida del verificador AIR/FRI y demostraciones en Lean}\n"
        "\\label{anexo:auditoria-stark}\n\n"
        + cuerpo
    )


def construir_bibliografia() -> str:
    """Convierte la bibliografía consolidada a LaTeX limpio con sangría francesa."""
    texto = (DIR_CAPITULOS / "_tesis-bibliografia.md").read_text(encoding="utf-8")
    texto = limpiar_markdown_a_pandoc(texto, es_capitulo=False)
    # Eliminar título # Bibliografía para insertarlo como \chapter*{Bibliografía}
    texto = re.sub(r"^# Bibliografía\s*\n+", "", texto, count=1)
    # Convertir listas de referencias "- [CLAVE] ..." en párrafos con sangría francesa (sin viñetas)
    lineas_out = []
    for linea in texto.splitlines():
        if linea.startswith("- "):
            lineas_out.append(linea[2:].strip())
            lineas_out.append("")
        else:
            lineas_out.append(linea)
    tex_cuerpo = pandoc_md_a_tex("\n".join(lineas_out), top_level="section", id_prefix="bib-")
    # Envolver en grupo con sangría francesa limpia
    encabezado = (
        "\\chapter*{Bibliografía}\n"
        "\\addcontentsline{toc}{chapter}{Bibliografía}\n"
        "\\markboth{Bibliografía}{Bibliografía}\n"
        "\\begin{groupbib}\n"
    )
    return encabezado + tex_cuerpo + "\n\\end{groupbib}\n"


def construir_frontmatter() -> str:
    """Extrae Resumen, Abstract y Alcance de la tesis en un archivo LaTeX limpio."""
    texto = (DIR_CAPITULOS / "_tesis-frontmatter.md").read_text(encoding="utf-8")
    texto = limpiar_markdown_a_pandoc(texto, es_capitulo=False)
    # Convertir ## Resumen, ## Abstract, ## Alcance de la tesis en capítulos sin numerar
    # (Pandoc emite automáticamente \addcontentsline para {.unnumbered})
    texto = re.sub(r"^## (Resumen|Abstract|Alcance de la tesis)\s*$", r"# \1 {.unnumbered}", texto, flags=re.M)
    return pandoc_md_a_tex(texto, top_level="chapter", id_prefix="front-")


def generar_main_tex() -> str:
    """Genera el archivo maestro main.tex con formato universitario sobrio."""
    return r"""\documentclass[12pt,letterpaper,oneside]{report}

% Compilar con XeLaTeX:
%   xelatex -interaction=nonstopmode main.tex
%   xelatex -interaction=nonstopmode main.tex

\usepackage{fontspec}
\setmainfont{Times New Roman}
\setsansfont{Arial}
\setmonofont[Scale=0.88]{Consolas}

\usepackage[spanish,es-tabla,es-nodecimaldot,es-nolists]{babel}
\usepackage[letterpaper,margin=2.54cm]{geometry}
\usepackage{setspace}
\onehalfspacing

\usepackage{amsmath,amssymb,amsfonts,amsthm}
\usepackage{mathtools}
\usepackage{graphicx}
\usepackage{booktabs}
\usepackage{longtable}
\usepackage{array}
\usepackage{calc}
\usepackage{float}
\usepackage{caption}
\usepackage{fancyhdr}
\usepackage{titlesec}
\usepackage{xurl}
\usepackage[hidelinks,breaklinks=true]{hyperref}

% Compatibilidad con comandos emitidos por Pandoc (calc ya provee \real)
\newcounter{none}
\providecommand{\tightlist}{%
  \setlength{\itemsep}{2pt}\setlength{\parskip}{0pt}}
\providecommand{\passthrough}[1]{#1}

% Configuración de anexos en español
\addto\captionsspanish{\renewcommand{\appendixname}{Anexo}}

% Configuración de tablas y figuras sobrias (sin negrillas en el cuerpo)
\setlength{\LTcapwidth}{\textwidth}
\captionsetup{font=small,labelfont=up,textfont=up,justification=justified,singlelinecheck=false}
\renewcommand{\arraystretch}{1.15}

% Encabezados y pies de página sobrios
\pagestyle{fancy}
\fancyhf{}
\fancyfoot[C]{\thepage}
\renewcommand{\headrulewidth}{0pt}
\fancypagestyle{plain}{%
  \fancyhf{}
  \fancyfoot[C]{\thepage}
  \renewcommand{\headrulewidth}{0pt}
}

% Formato clásico de títulos de capítulo y sección (sin adornos)
\titleformat{\chapter}[display]
  {\normalfont\Large\bfseries}{\chaptertitlename\ \thechapter}{10pt}{\Large}
\titlespacing*{\chapter}{0pt}{-15pt}{20pt}
\titleformat{\section}{\normalfont\large\bfseries}{\thesection}{1em}{}
\titleformat{\subsection}{\normalfont\normalsize\bfseries}{\thesubsection}{1em}{}
\titleformat{\subsubsection}{\normalfont\normalsize\itshape}{\thesubsubsection}{1em}{}

% Párrafos académicos estándar
\setlength{\parindent}{1.25cm}
\setlength{\parskip}{4pt}
\sloppy
\emergencystretch=3em

% Entorno con sangría francesa para la bibliografía
\newenvironment{groupbib}{%
  \begingroup
  \setlength{\parindent}{0pt}
  \setlength{\parskip}{6pt}
  \everypar{\hangindent=1.0cm\hangafter=1}
}{%
  \endgroup
}

\begin{document}

% ============================================================================
% PORTADA INSTITUCIONAL
% ============================================================================
\begin{titlepage}
\centering
\vspace*{1cm}
{\large UNIVERSIDAD DEL ROSARIO\par}
\vspace{0.3cm}
{\normalsize ESCUELA DE CIENCIAS E INGENIERÍA\par}
{\normalsize PROGRAMA DE MATEMÁTICAS APLICADAS Y CIENCIAS DE LA COMPUTACIÓN (MACC)\par}

\vfill

{\Large\bfseries Arquitectura Blockchain Dual NEXUS: Un Modelo Matemático-Computacional para Sistemas Seguros y Resilientes Post-Cuánticos\par}

\vfill

{\normalsize Trabajo de grado presentado como requisito parcial para optar al título de\par}
{\normalsize Matemático Aplicado y Científico de la Computación\par}

\vspace{1.5cm}

{\normalsize Autor:\par}
{\large Juan Diego Susunaga Velasquez\par}

\vspace{1cm}

{\normalsize Director:\par}
{\large Pedro Mario Wightman Rojas\par}

\vfill

{\normalsize Bogotá D. C., Colombia\par}
{\normalsize Diciembre de 2026\par}
\end{titlepage}

% ============================================================================
% PÁGINAS PRELIMINARES
% ============================================================================
\pagenumbering{roman}

\input{capitulos/frontmatter.tex}

\clearpage
\tableofcontents
\clearpage
\listoftables
\clearpage
\listoffigures

% ============================================================================
% CUERPO DE LA TESIS
% ============================================================================
\clearpage
\pagenumbering{arabic}

\input{capitulos/cap1.tex}
\input{capitulos/cap2.tex}
\input{capitulos/cap3.tex}
\input{capitulos/cap4.tex}
\input{capitulos/cap5.tex}
\input{capitulos/cap6.tex}
\input{capitulos/cap7.tex}

% ============================================================================
% BIBLIOGRAFÍA
% ============================================================================
\clearpage
\input{capitulos/bibliografia.tex}

% ============================================================================
% ANEXOS
% ============================================================================
\clearpage
\appendix
\input{capitulos/anexo_glosario.tex}
\input{capitulos/anexo_auditoria_stark.tex}

% ============================================================================
% DECLARACIÓN DE USO DE HERRAMIENTAS DE IA (OPCIONAL - REDACCIÓN DEL AUTOR)
% Descomente e incluya su propia declaración si decide incorporarla.
% ============================================================================
% \clearpage
% \chapter*{Declaración sobre el uso de herramientas de inteligencia artificial}
% \addcontentsline{toc}{chapter}{Declaración sobre el uso de herramientas de inteligencia artificial}
% % Redactar aquí con palabras propias el alcance del apoyo de herramientas
% % (código, experimentos, verificación de pruebas) y las contribuciones originales.

\end{document}
"""


def main():
    DIR_LATEX.mkdir(parents=True, exist_ok=True)
    DIR_LATEX_CAPS.mkdir(parents=True, exist_ok=True)

    print("Generando páginas preliminares...")
    (DIR_LATEX_CAPS / "frontmatter.tex").write_text(construir_frontmatter(), encoding="utf-8", newline="\n")

    md_anexo_b = ""
    for num in range(1, 8):
        coincidencias = sorted(DIR_CAPITULOS.glob(f"Cap{num}-*.md"))
        if not coincidencias:
            raise FileNotFoundError(f"No se encontró el capítulo {num} en {DIR_CAPITULOS}")
        ruta_cap = coincidencias[0]
        print(f"Convirtiendo {ruta_cap.name} -> cap{num}.tex ...")
        contenido_md = ruta_cap.read_text(encoding="utf-8")
        if num == 6:
            contenido_md, md_anexo_b = dividir_cap6_y_anexo_b(contenido_md)
        md_limpio = limpiar_markdown_a_pandoc(contenido_md, es_capitulo=True)
        tex_cap = pandoc_md_a_tex(md_limpio, top_level="chapter", id_prefix=f"cap{num}-")
        (DIR_LATEX_CAPS / f"cap{num}.tex").write_text(tex_cap, encoding="utf-8", newline="\n")

    print("Generando bibliografía...")
    (DIR_LATEX_CAPS / "bibliografia.tex").write_text(construir_bibliografia(), encoding="utf-8", newline="\n")

    print("Generando anexos (A: glosario y notación; B: auditoría extendida AIR/FRI y Lean)...")
    (DIR_LATEX_CAPS / "anexo_glosario.tex").write_text(construir_anexo_glosario(), encoding="utf-8", newline="\n")
    (DIR_LATEX_CAPS / "anexo_auditoria_stark.tex").write_text(
        construir_anexo_auditoria(md_anexo_b), encoding="utf-8", newline="\n"
    )
    # Limpiar archivo antiguo glosario.tex si existía antes de moverlo a Anexo A
    viejo_glosario = DIR_LATEX_CAPS / "glosario.tex"
    if viejo_glosario.exists():
        viejo_glosario.unlink()

    print("Generando main.tex ...")
    (DIR_LATEX / "main.tex").write_text(generar_main_tex(), encoding="utf-8", newline="\n")
    print(f"Listo. Proyecto LaTeX generado en: {DIR_LATEX}")


if __name__ == "__main__":
    main()
