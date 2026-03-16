"""
╔══════════════════════════════════════════════════════════════╗
║         GRAPHVIZ DIAGRAM SKILL — Design System               ║
║  Paletas, estilos y helpers para diagramas profesionales     ║
╚══════════════════════════════════════════════════════════════╝

Uso rápido:
    from skill.design_system import palette, node_style, edge_style, apply_theme
"""

# ─────────────────────────────────────────────────────────────
#  PALETAS DE COLOR
# ─────────────────────────────────────────────────────────────

PALETTES = {

    # 🌿 Naturaleza — verdes, tierra, agua
    "nature": {
        "bg":           "#F0FBF0",
        "primary":      "#1B4332",
        "secondary":    "#52B788",
        "accent":       "#E65100",
        "accent2":      "#0277BD",
        "light":        "#D8F3DC",
        "mid":          "#95D5B2",
        "dark":         "#081C15",
        "text_light":   "#FFFFFF",
        "text_dark":    "#1B4332",
        "cluster_fill": "#E8F5E9",
        "cluster_border":"#2E7D32",
        "node_a":       "#FFD700",   # sol / destacado
        "node_b":       "#87CEEB",   # agua
        "node_c":       "#66BB6A",   # proceso
        "node_d":       "#FF8C00",   # resultado
    },

    # 🌑 Tech / Oscura — neons sobre fondo oscuro
    "tech": {
        "bg":           "#0D0D1A",
        "primary":      "#00F5FF",   # cyan neon
        "secondary":    "#7B2FFF",   # purple neon
        "accent":       "#FF2D78",   # pink neon
        "accent2":      "#39FF14",   # green neon
        "light":        "#1A1A2E",
        "mid":          "#16213E",
        "dark":         "#0F3460",
        "text_light":   "#E0E0FF",
        "text_dark":    "#0D0D1A",
        "cluster_fill": "#0D1B2A",
        "cluster_border":"#00F5FF",
        "node_a":       "#00F5FF",   # cyan
        "node_b":       "#7B2FFF",   # purple
        "node_c":       "#FF2D78",   # pink
        "node_d":       "#39FF14",   # green
    },

    # 🌸 Pastel suave — presentaciones amigables
    "pastel": {
        "bg":           "#FEFEFE",
        "primary":      "#B5838D",
        "secondary":    "#6D6875",
        "accent":       "#FFCB77",
        "accent2":      "#A8DADC",
        "light":        "#FFF1E6",
        "mid":          "#FFE8D6",
        "dark":         "#6D6875",
        "text_light":   "#FFFFFF",
        "text_dark":    "#4A4E69",
        "cluster_fill": "#F8F9FA",
        "cluster_border":"#B5838D",
        "node_a":       "#FFCB77",
        "node_b":       "#A8DADC",
        "node_c":       "#E8C1C8",
        "node_d":       "#C9B1D0",
    },

    # 💼 Corporativa — profesional y limpia
    "corporate": {
        "bg":           "#F8FAFC",
        "primary":      "#1E3A5F",
        "secondary":    "#2E86AB",
        "accent":       "#F18F01",
        "accent2":      "#C73E1D",
        "light":        "#EBF4FA",
        "mid":          "#BEE3F8",
        "dark":         "#0A1628",
        "text_light":   "#FFFFFF",
        "text_dark":    "#1E3A5F",
        "cluster_fill": "#EBF4FA",
        "cluster_border":"#2E86AB",
        "node_a":       "#F18F01",
        "node_b":       "#2E86AB",
        "node_c":       "#1E3A5F",
        "node_d":       "#C73E1D",
    },
}


def palette(name: str) -> dict:
    """Retorna la paleta de color por nombre.
    Opciones: 'nature', 'tech', 'pastel', 'corporate'
    """
    if name not in PALETTES:
        raise ValueError(f"Paleta '{name}' no existe. Opciones: {list(PALETTES.keys())}")
    return PALETTES[name]


# ─────────────────────────────────────────────────────────────
#  ESTILOS DE NODOS (HTML-like labels)
# ─────────────────────────────────────────────────────────────

def node_card(emoji: str, title: str, subtitle: str = "",
              bg: str = "#FFFFFF", border: str = "#CCCCCC",
              text_color: str = "#333333", sub_color: str = "#666666",
              border_width: int = 2) -> str:
    """Genera una etiqueta HTML tipo 'card' para un nodo.

    Args:
        emoji:       Emoji o icono visual (ej: '🌿')
        title:       Texto principal del nodo
        subtitle:    Texto secundario (opcional)
        bg:          Color de fondo
        border:      Color del borde (pasado al atributo color del nodo)
        text_color:  Color del título
        sub_color:   Color del subtítulo
        border_width: Grosor del borde de la tabla

    Returns:
        String con etiqueta HTML compatible con Graphviz
    """
    subtitle_row = f'''
  <TR><TD><FONT FACE="Helvetica" POINT-SIZE="10" COLOR="{sub_color}">{subtitle}</FONT></TD></TR>''' if subtitle else ""

    return f'''<
<TABLE BORDER="{border_width}" CELLBORDER="0" CELLSPACING="4"
       BGCOLOR="{bg}" STYLE="ROUNDED" COLOR="{border}">
  <TR><TD><FONT POINT-SIZE="26">{emoji}</FONT></TD></TR>
  <TR><TD><FONT FACE="Helvetica-Bold" POINT-SIZE="13" COLOR="{text_color}">{title}</FONT></TD></TR>{subtitle_row}
</TABLE>>'''


def node_pill(text: str, bg: str = "#EEEEEE", text_color: str = "#333333",
              border: str = "#AAAAAA") -> str:
    """Nodo estilo 'pill' minimalista, ideal para etiquetas simples."""
    return f'''<
<TABLE BORDER="1" CELLBORDER="0" CELLSPACING="6"
       BGCOLOR="{bg}" STYLE="ROUNDED" COLOR="{border}">
  <TR><TD><FONT FACE="Helvetica-Bold" POINT-SIZE="12" COLOR="{text_color}"> {text} </FONT></TD></TR>
</TABLE>>'''


def node_title(main: str, sub: str = "", color: str = "#1B4332",
               sub_color: str = "#52796F") -> str:
    """Bloque de título decorativo para encabezado del diagrama."""
    sub_row = f'''
  <TR><TD><FONT FACE="Helvetica" POINT-SIZE="11" COLOR="{sub_color}">{sub}</FONT></TD></TR>''' if sub else ""
    return f'''<
<TABLE BORDER="0" CELLBORDER="0" CELLSPACING="2">
  <TR><TD><FONT FACE="Helvetica-Bold" POINT-SIZE="22" COLOR="{color}">{main}</FONT></TD></TR>{sub_row}
</TABLE>>'''


def node_equation(label: str, formula: str, detail: str = "",
                  bg: str = "#FFFDE7", border: str = "#F9A825",
                  text_color: str = "#1B5E20") -> str:
    """Bloque especial para ecuaciones o resúmenes al pie."""
    detail_row = f'''
  <TR><TD><FONT FACE="Helvetica" POINT-SIZE="9" COLOR="#777777">{detail}</FONT></TD></TR>''' if detail else ""
    return f'''<
<TABLE BORDER="2" CELLBORDER="0" CELLSPACING="5"
       BGCOLOR="{bg}" STYLE="ROUNDED" COLOR="{border}">
  <TR><TD><FONT FACE="Helvetica-Bold" POINT-SIZE="11" COLOR="{text_color}">{label}</FONT></TD></TR>
  <TR><TD><FONT FACE="Helvetica-Bold" POINT-SIZE="13" COLOR="{text_color}">{formula}</FONT></TD></TR>{detail_row}
</TABLE>>'''


# ─────────────────────────────────────────────────────────────
#  ESTILOS DE EDGES (flechas y conexiones)
# ─────────────────────────────────────────────────────────────

EDGE_STYLES = {
    "flow":      {"style": "solid",  "arrowhead": "vee",     "penwidth": "2"},
    "data":      {"style": "dashed", "arrowhead": "open",    "penwidth": "1.5"},
    "energy":    {"style": "bold",   "arrowhead": "normal",  "penwidth": "3"},
    "weak":      {"style": "dotted", "arrowhead": "dot",     "penwidth": "1"},
    "bidirect":  {"style": "solid",  "arrowhead": "vee",     "dir": "both", "penwidth": "2"},
    "invisible": {"style": "invis",  "arrowhead": "none"},
}

def edge_style(kind: str = "flow", color: str = "#555555",
               label: str = "", fontcolor: str = "") -> dict:
    """Retorna atributos de edge para usar con dot.edge(..., **attrs).

    Args:
        kind:      Tipo de edge: 'flow', 'data', 'energy', 'weak', 'bidirect', 'invisible'
        color:     Color de la flecha
        label:     Etiqueta sobre la flecha (opcional)
        fontcolor: Color del texto de la etiqueta (usa color si no se especifica)

    Returns:
        Dict de atributos para pasar a dot.edge()
    """
    attrs = dict(EDGE_STYLES.get(kind, EDGE_STYLES["flow"]))
    attrs["color"] = color
    if label:
        attrs["label"] = f" {label} "
        attrs["fontcolor"] = fontcolor or color
        attrs["fontsize"] = "10"
        attrs["fontname"] = "Helvetica"
    return attrs


# ─────────────────────────────────────────────────────────────
#  APLICAR TEMA AL GRAFO
# ─────────────────────────────────────────────────────────────

def apply_theme(dot, palette_name: str = "nature",
                title: str = "", subtitle: str = "",
                direction: str = "TB") -> dict:
    """Aplica un tema completo a un objeto Digraph.

    Args:
        dot:          Objeto graphviz.Digraph
        palette_name: Nombre de la paleta ('nature', 'tech', 'pastel', 'corporate')
        title:        Título del diagrama (se añade como nodo si se especifica)
        subtitle:     Subtítulo descriptivo
        direction:    Dirección: 'TB' (top-bottom), 'LR' (left-right)

    Returns:
        La paleta de colores para uso posterior
    """
    p = palette(palette_name)

    dot.attr(
        rankdir=direction,
        bgcolor=p["bg"],
        fontname="Helvetica",
        nodesep="0.6",
        ranksep="0.8",
        pad="0.5",
        splines="ortho",
    )
    dot.attr("node", fontname="Helvetica", margin="0", shape="none")
    dot.attr("edge", fontname="Helvetica", fontsize="10")

    if title:
        dot.node("__title__",
                 shape="none", margin="0",
                 label=node_title(title, subtitle,
                                  color=p["primary"],
                                  sub_color=p["secondary"]))
    return p
