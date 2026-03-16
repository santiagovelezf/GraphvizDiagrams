"""
╔══════════════════════════════════════════════════════════════╗
║  UML de la Graphviz Diagram Skill                            ║
║  La skill documentándose a sí misma 🪞                       ║
║  Tema: Corporate — diagrama de clases y dependencias         ║
╚══════════════════════════════════════════════════════════════╝
"""

import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from graphviz import Digraph
from skill.design_system import apply_theme, palette, edge_style

dot = Digraph("UML_Skill", format="pdf")
p = apply_theme(dot, palette_name="corporate",
                title="📐  UML — Graphviz Diagram Skill",
                subtitle="Arquitectura de módulos, clases y dependencias",
                direction="TB")
dot.attr(nodesep="0.7", ranksep="1.0", splines="ortho")

# ── helper: bloque tipo clase UML ───────────────────────────
def uml_class(name, stereotype, methods, bg, border, text_color="#FFFFFF",
              header_color=None):
    hc = header_color or border
    rows = "".join(
        f'<TR><TD ALIGN="LEFT"><FONT FACE="Courier" POINT-SIZE="9.5"'
        f' COLOR="{p["text_dark"]}">  {m}</FONT></TD></TR>'
        for m in methods
    )
    return f'''<
<TABLE BORDER="2" CELLBORDER="0" CELLSPACING="0"
       BGCOLOR="{bg}" STYLE="ROUNDED" COLOR="{border}">
  <TR><TD BGCOLOR="{hc}" ALIGN="CENTER">
    <FONT FACE="Helvetica" POINT-SIZE="9" COLOR="#CCCCCC">«{stereotype}»</FONT>
  </TD></TR>
  <TR><TD BGCOLOR="{border}" ALIGN="CENTER">
    <FONT FACE="Helvetica-Bold" POINT-SIZE="13" COLOR="{text_color}"> {name} </FONT>
  </TD></TR>
  <TR><TD BGCOLOR="{p["cluster_fill"]}"><FONT POINT-SIZE="3"> </FONT></TD></TR>
  {rows}
  <TR><TD BGCOLOR="{p["cluster_fill"]}"><FONT POINT-SIZE="3"> </FONT></TD></TR>
</TABLE>>'''


# ══════════════════════════════════════════════════════════════
#  PAQUETE EXTERNO: graphviz
# ══════════════════════════════════════════════════════════════
with dot.subgraph(name="cluster_ext") as c:
    c.attr(label="📦  graphviz (librería externa)", style="filled,rounded",
           fillcolor="#F0F4F8", color="#94A3B8", penwidth="1.5",
           fontname="Helvetica-Bold", fontsize="11", fontcolor="#64748B")

    c.node("Digraph", shape="none", margin="0", label=f'''<
<TABLE BORDER="1" CELLBORDER="0" CELLSPACING="0"
       BGCOLOR="#F8FAFC" STYLE="ROUNDED" COLOR="#94A3B8">
  <TR><TD BGCOLOR="#94A3B8" ALIGN="CENTER">
    <FONT FACE="Helvetica" POINT-SIZE="9" COLOR="white">«class»</FONT></TD></TR>
  <TR><TD BGCOLOR="#64748B" ALIGN="CENTER">
    <FONT FACE="Helvetica-Bold" POINT-SIZE="12" COLOR="white"> Digraph </FONT></TD></TR>
  <TR><TD ALIGN="LEFT"><FONT FACE="Courier" POINT-SIZE="9" COLOR="#334155">  node(name, **attrs)</FONT></TD></TR>
  <TR><TD ALIGN="LEFT"><FONT FACE="Courier" POINT-SIZE="9" COLOR="#334155">  edge(src, dst, **attrs)</FONT></TD></TR>
  <TR><TD ALIGN="LEFT"><FONT FACE="Courier" POINT-SIZE="9" COLOR="#334155">  subgraph(name)</FONT></TD></TR>
  <TR><TD ALIGN="LEFT"><FONT FACE="Courier" POINT-SIZE="9" COLOR="#334155">  render(path, cleanup)</FONT></TD></TR>
  <TR><TD ALIGN="LEFT"><FONT FACE="Courier" POINT-SIZE="9" COLOR="#334155">  attr(rankdir, bgcolor…)</FONT></TD></TR>
</TABLE>>''')

    c.node("Graph", shape="none", margin="0", label=f'''<
<TABLE BORDER="1" CELLBORDER="0" CELLSPACING="0"
       BGCOLOR="#F8FAFC" STYLE="ROUNDED" COLOR="#94A3B8">
  <TR><TD BGCOLOR="#94A3B8" ALIGN="CENTER">
    <FONT FACE="Helvetica" POINT-SIZE="9" COLOR="white">«class»</FONT></TD></TR>
  <TR><TD BGCOLOR="#64748B" ALIGN="CENTER">
    <FONT FACE="Helvetica-Bold" POINT-SIZE="12" COLOR="white"> Graph </FONT></TD></TR>
  <TR><TD ALIGN="LEFT"><FONT FACE="Courier" POINT-SIZE="9" COLOR="#334155">  (grafo no dirigido)</FONT></TD></TR>
  <TR><TD ALIGN="LEFT"><FONT FACE="Courier" POINT-SIZE="9" COLOR="#334155">  engine="neato|fdp…"</FONT></TD></TR>
</TABLE>>''')

# ══════════════════════════════════════════════════════════════
#  PAQUETE: skill/
# ══════════════════════════════════════════════════════════════
with dot.subgraph(name="cluster_skill") as c:
    c.attr(label="📁  skill/", style="filled,rounded",
           fillcolor="#EBF4FA", color=p["secondary"],
           penwidth="2.5", fontname="Helvetica-Bold",
           fontsize="13", fontcolor=p["primary"])

    # ── design_system ───────────────────────────────────────
    with c.subgraph(name="cluster_ds") as ds:
        ds.attr(label="🎨  design_system.py", style="filled,rounded",
                fillcolor="#DBEAFE", color=p["primary"],
                penwidth="2", fontname="Helvetica-Bold",
                fontsize="11", fontcolor=p["primary"])

        ds.node("PALETTES", shape="none", margin="0", label=f'''<
<TABLE BORDER="1" CELLBORDER="0" CELLSPACING="0"
       BGCOLOR="#EFF6FF" STYLE="ROUNDED" COLOR="{p["primary"]}">
  <TR><TD BGCOLOR="{p["primary"]}" ALIGN="CENTER">
    <FONT FACE="Helvetica" POINT-SIZE="9" COLOR="white">«dict»</FONT></TD></TR>
  <TR><TD BGCOLOR="#1E3A5F" ALIGN="CENTER">
    <FONT FACE="Helvetica-Bold" POINT-SIZE="12" COLOR="white"> PALETTES </FONT></TD></TR>
  <TR><TD ALIGN="LEFT"><FONT FACE="Courier" POINT-SIZE="9" COLOR="#1E3A5F">  "nature"  → 17 tokens</FONT></TD></TR>
  <TR><TD ALIGN="LEFT"><FONT FACE="Courier" POINT-SIZE="9" COLOR="#1E3A5F">  "tech"    → 17 tokens</FONT></TD></TR>
  <TR><TD ALIGN="LEFT"><FONT FACE="Courier" POINT-SIZE="9" COLOR="#1E3A5F">  "pastel"  → 17 tokens</FONT></TD></TR>
  <TR><TD ALIGN="LEFT"><FONT FACE="Courier" POINT-SIZE="9" COLOR="#1E3A5F">  "corporate"→ 17 tokens</FONT></TD></TR>
</TABLE>>''')

        ds.node("DesignSystem", shape="none", margin="0", label=uml_class(
            "design_system", "module",
            [
                "+ palette(name) → dict",
                "+ node_card(emoji, title, subtitle,",
                "    bg, border, text_color, …) → str",
                "+ node_pill(text, bg, text_color, …) → str",
                "+ node_title(main, sub, color, …) → str",
                "+ node_equation(label, formula, …) → str",
                "+ edge_style(kind, color, label) → dict",
                "+ apply_theme(dot, palette_name,",
                "    title, subtitle, direction) → dict",
                "─────────────────────────────────────",
                "  EDGE_STYLES: dict  (6 presets)",
                "  PALETTES: dict     (4 paletas)",
            ],
            bg="#EFF6FF", border=p["primary"],
            text_color="white", header_color="#1E3A5F"
        ))

    # ── templates ───────────────────────────────────────────
    with c.subgraph(name="cluster_tpl") as tpl:
        tpl.attr(label="🧩  templates.py", style="filled,rounded",
                 fillcolor="#DCFCE7", color=p["accent2"] or "#C73E1D",
                 penwidth="2", fontname="Helvetica-Bold",
                 fontsize="11", fontcolor="#1B5E20")

        tpl.node("Templates", shape="none", margin="0", label=uml_class(
            "templates", "module",
            [
                "+ new_diagram(name, palette_name,",
                "    title, subtitle, direction,",
                "    output_format) → (Digraph, dict)",
                "+ add_cluster(dot, name, label,",
                "    palette_name, style) → subgraph",
                "+ quick_node(dot, node_id, emoji,",
                "    title, subtitle, color_key, …)",
                "+ quick_edge(dot, src, dst, label,",
                "    kind, color)",
                "+ quick_flowchart(name, steps,",
                "    palette_name, title, …) → str",
                "+ quick_mindmap(name, center,",
                "    branches, palette_name, …) → str",
                "─────────────────────────────────────",
                "- _is_dark(hex_color) → bool",
                "- _darken(hex_color, factor) → str",
                "- _adjust_opacity(hex_color) → str",
            ],
            bg="#F0FDF4", border="#2E7D32",
            text_color="white", header_color="#2E7D32"
        ))

# ══════════════════════════════════════════════════════════════
#  PAQUETE: examples/
# ══════════════════════════════════════════════════════════════
with dot.subgraph(name="cluster_examples") as c:
    c.attr(label="📁  examples/", style="filled,rounded",
           fillcolor="#FEF9EE", color=p["accent"],
           penwidth="2", fontname="Helvetica-Bold",
           fontsize="13", fontcolor="#92400E")

    c.node("ExFoto", shape="none", margin="0", label=uml_class(
        "fotosintesis.py", "script",
        [
            "Tema: nature 🌿",
            "Clusters: Fase Luminosa,",
            "  Ciclo de Calvin",
            "Nodos: 9  |  Edges: 9",
            "Output: fotosintesis.pdf",
        ],
        bg="#FFFBEB", border=p["accent"],
        text_color="white", header_color="#D97706"
    ))

    c.node("ExNet", shape="none", margin="0", label=uml_class(
        "network.py", "script",
        [
            "Tema: tech 🌑",
            "Clusters: Clientes, Gateway,",
            "  Microservicios, Infra",
            "Nodos: 16  |  Edges: 17",
            "Output: network.pdf",
        ],
        bg="#FFFBEB", border=p["accent"],
        text_color="white", header_color="#D97706"
    ))

    c.node("ExUML", shape="none", margin="0", label=uml_class(
        "uml_skill.py", "script",
        [
            "Tema: corporate 💼",
            "Tipo: Diagrama UML",
            "Documenta la propia skill",
            "Output: uml_skill.pdf",
        ],
        bg="#FFFBEB", border=p["accent"],
        text_color="white", header_color="#D97706"
    ))

# ══════════════════════════════════════════════════════════════
#  RELACIONES
# ══════════════════════════════════════════════════════════════

# design_system usa PALETTES
dot.edge("DesignSystem", "PALETTES",
         **edge_style("data", p["primary"], "lee"))

# templates importa design_system
dot.edge("Templates", "DesignSystem",
         **edge_style("flow", p["secondary"], "import"))

# examples importan design_system
dot.edge("ExFoto", "DesignSystem",
         **edge_style("data", p["accent"], "import"))
dot.edge("ExNet",  "DesignSystem",
         **edge_style("data", p["accent"], "import"))
dot.edge("ExUML",  "DesignSystem",
         **edge_style("data", p["accent"], "import"))

# design_system usa Digraph (externa)
dot.edge("DesignSystem", "Digraph",
         **edge_style("weak", "#94A3B8", "usa"))
# templates usa Digraph y Graph
dot.edge("Templates", "Digraph",
         **edge_style("weak", "#94A3B8", "crea"))
dot.edge("Templates", "Graph",
         **edge_style("weak", "#94A3B8", "crea"))

# titulo → PALETTES (invisible para layout)
dot.edge("__title__", "PALETTES", **edge_style("invisible"))

# ══════════════════════════════════════════════════════════════
out = os.path.join(os.path.dirname(__file__), "uml_skill")
output = dot.render(out, cleanup=True)
print(f"✅ UML generado: {output}")
