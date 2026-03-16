"""
╔══════════════════════════════════════════════════════════════╗
║         GRAPHVIZ DIAGRAM SKILL — Templates                   ║
║  Funciones listas para crear diagramas comunes               ║
╚══════════════════════════════════════════════════════════════╝

Uso rápido:
    from skill.templates import new_diagram, add_cluster, quick_flowchart
"""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from graphviz import Digraph, Graph
from skill.design_system import apply_theme, node_card, node_pill, edge_style, palette


# ─────────────────────────────────────────────────────────────
#  CONSTRUCTOR BASE
# ─────────────────────────────────────────────────────────────

def new_diagram(name: str, palette_name: str = "nature",
                title: str = "", subtitle: str = "",
                direction: str = "TB",
                output_format: str = "pdf") -> tuple:
    """Crea un nuevo diagrama con tema aplicado.

    Returns:
        (dot, p) — el objeto Digraph y la paleta de colores
    """
    dot = Digraph(name, format=output_format)
    p = apply_theme(dot, palette_name, title, subtitle, direction)
    return dot, p


def add_cluster(dot, name: str, label: str, palette_name: str = "nature",
                style: str = "filled,rounded") -> object:
    """Crea y retorna un subgrafo cluster estilizado."""
    p = palette(palette_name)
    with dot.subgraph(name=f"cluster_{name}") as c:
        c.attr(
            label=label,
            style=style,
            fillcolor=p["cluster_fill"],
            color=p["cluster_border"],
            penwidth="2",
            fontname="Helvetica-Bold",
            fontsize="12",
            fontcolor=p["cluster_border"],
        )
        return c


# ─────────────────────────────────────────────────────────────
#  CONSTRUCTOR DE NODO RÁPIDO
# ─────────────────────────────────────────────────────────────

def quick_node(dot, node_id: str, emoji: str, title: str,
               subtitle: str = "", color_key: str = "node_a",
               palette_name: str = "nature"):
    """Añade un nodo card al diagrama con colores de la paleta.

    Args:
        dot:         Objeto Digraph
        node_id:     ID único del nodo
        emoji:       Emoji o símbolo visual
        title:       Texto principal
        subtitle:    Texto secundario
        color_key:   Clave de color en la paleta: 'node_a', 'node_b', 'node_c', 'node_d', 'primary', 'secondary'
        palette_name: Nombre de la paleta a usar
    """
    p = palette(palette_name)
    bg = p.get(color_key, p["node_a"])

    # Determinar si el fondo es oscuro para elegir texto claro u oscuro
    is_dark_bg = _is_dark(bg)
    text_color = p["text_light"] if is_dark_bg else p["text_dark"]
    sub_color = _adjust_opacity(text_color)
    border = _darken(bg)

    label = node_card(
        emoji=emoji, title=title, subtitle=subtitle,
        bg=bg, border=border,
        text_color=text_color, sub_color=sub_color
    )
    dot.node(node_id, label=label, shape="none", margin="0")


def quick_edge(dot, src: str, dst: str, label: str = "",
               kind: str = "flow", color: str = "#888888"):
    """Añade una flecha estilizada entre dos nodos."""
    attrs = edge_style(kind=kind, color=color, label=label)
    dot.edge(src, dst, **attrs)


# ─────────────────────────────────────────────────────────────
#  PLANTILLA: FLOWCHART
# ─────────────────────────────────────────────────────────────

def quick_flowchart(name: str, steps: list, palette_name: str = "nature",
                    title: str = "", subtitle: str = "",
                    output_path: str = None) -> str:
    """Genera un flowchart lineal a partir de una lista de pasos.

    Args:
        name:         Nombre del diagrama
        steps:        Lista de dicts: [{"id": "s1", "emoji": "🚀", "title": "Inicio",
                                        "subtitle": "Descripción", "color": "node_a"}, ...]
        palette_name: Paleta de colores
        title:        Título del diagrama
        subtitle:     Subtítulo
        output_path:  Ruta de salida (sin extensión)

    Returns:
        Ruta del archivo generado

    Ejemplo:
        steps = [
            {"id": "inicio",  "emoji": "🟢", "title": "Inicio",   "color": "node_a"},
            {"id": "proceso", "emoji": "⚙️",  "title": "Proceso",  "color": "node_c"},
            {"id": "fin",     "emoji": "🏁",  "title": "Fin",      "color": "node_d"},
        ]
        quick_flowchart("mi_flujo", steps, palette_name="corporate", title="Mi Proceso")
    """
    dot, p = new_diagram(name, palette_name, title, subtitle)

    for i, step in enumerate(steps):
        quick_node(dot, step["id"], step.get("emoji", "●"),
                   step["title"], step.get("subtitle", ""),
                   step.get("color", "node_a"), palette_name)
        if i > 0:
            prev = steps[i - 1]["id"]
            edge_color = step.get("edge_color", p["secondary"])
            quick_edge(dot, prev, step["id"],
                       label=step.get("edge_label", ""),
                       kind=step.get("edge_kind", "flow"),
                       color=edge_color)

    if title:
        dot.edge("__title__", steps[0]["id"], **edge_style("invisible"))

    path = output_path or name
    result = dot.render(path, cleanup=True)
    print(f"✅ Flowchart generado: {result}")
    return result


# ─────────────────────────────────────────────────────────────
#  PLANTILLA: MAPA MENTAL (MIND MAP)
# ─────────────────────────────────────────────────────────────

def quick_mindmap(name: str, center: dict, branches: list,
                  palette_name: str = "nature",
                  title: str = "", output_path: str = None) -> str:
    """Genera un mapa mental con nodo central y ramas.

    Args:
        name:      Nombre del diagrama
        center:    Dict del nodo central: {"emoji": "💡", "title": "Idea Central"}
        branches:  Lista de ramas: [{"id": "r1", "emoji": "🔑", "title": "Rama",
                                     "leaves": [{"id": "l1", "title": "Hoja"}]}]
        palette_name: Paleta de colores
        title:     Título del diagrama
        output_path: Ruta de salida

    Returns:
        Ruta del archivo generado
    """
    dot = Graph(name, format="pdf", engine="neato")
    p = apply_theme(dot, palette_name, title=title, direction="LR")

    color_keys = ["node_a", "node_b", "node_c", "node_d", "primary", "secondary"]

    # Nodo central
    dot.node("center",
             label=node_card(
                 center.get("emoji", "💡"),
                 center["title"],
                 center.get("subtitle", ""),
                 bg=p["primary"],
                 border=p["secondary"],
                 text_color=p["text_light"],
                 sub_color=p["mid"],
                 border_width=3
             ),
             shape="none", margin="0", pin="true", pos="0,0!")

    # Ramas y hojas
    import math
    for i, branch in enumerate(branches):
        ck = color_keys[i % len(color_keys)]
        bg = p[ck]
        is_dark = _is_dark(bg)
        text_c = p["text_light"] if is_dark else p["text_dark"]

        angle = (2 * math.pi / len(branches)) * i
        bx = round(3.5 * math.cos(angle), 2)
        by = round(3.5 * math.sin(angle), 2)
        pos_str = f"{bx},{by}!"

        dot.node(branch["id"],
                 label=node_card(
                     branch.get("emoji", "●"),
                     branch["title"],
                     branch.get("subtitle", ""),
                     bg=bg, border=_darken(bg),
                     text_color=text_c, sub_color=text_c
                 ),
                 shape="none", margin="0", pin="true", pos=pos_str)

        dot.edge("center", branch["id"],
                 color=bg, penwidth="2.5", style="solid")

        # Hojas de la rama
        leaves = branch.get("leaves", [])
        for j, leaf in enumerate(leaves):
            lx = round(bx + 2.8 * math.cos(angle + 0.4 * (j - len(leaves)/2)), 2)
            ly = round(by + 2.8 * math.sin(angle + 0.4 * (j - len(leaves)/2)), 2)
            dot.node(leaf["id"],
                     label=node_pill(leaf["title"], bg=p["cluster_fill"],
                                     text_color=p["text_dark"], border=bg),
                     shape="none", margin="0", pin="true",
                     pos=f"{lx},{ly}!")
            dot.edge(branch["id"], leaf["id"],
                     color=bg, penwidth="1.5", style="dashed")

    path = output_path or name
    result = dot.render(path, cleanup=True)
    print(f"✅ Mapa mental generado: {result}")
    return result


# ─────────────────────────────────────────────────────────────
#  UTILIDADES INTERNAS
# ─────────────────────────────────────────────────────────────

def _is_dark(hex_color: str) -> bool:
    """Determina si un color hex es oscuro (luminancia < 0.4)."""
    try:
        h = hex_color.lstrip("#")
        r, g, b = int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16)
        luminance = (0.299 * r + 0.587 * g + 0.114 * b) / 255
        return luminance < 0.45
    except Exception:
        return False


def _darken(hex_color: str, factor: float = 0.7) -> str:
    """Oscurece un color hex."""
    try:
        h = hex_color.lstrip("#")
        r = max(0, int(int(h[0:2], 16) * factor))
        g = max(0, int(int(h[2:4], 16) * factor))
        b = max(0, int(int(h[4:6], 16) * factor))
        return f"#{r:02X}{g:02X}{b:02X}"
    except Exception:
        return hex_color


def _adjust_opacity(hex_color: str) -> str:
    """Versión más tenue del color para subtítulos."""
    return _darken(hex_color, 0.75) if not _is_dark(hex_color) else "#AAAACC"
