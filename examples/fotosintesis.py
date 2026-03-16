from graphviz import Digraph

dot = Digraph('Fotosíntesis', format='pdf')
dot.attr(
    rankdir='TB',
    bgcolor='#F0FBF0',
    label='',
    fontname='Helvetica',
    splines='curved',
    nodesep='0.7',
    ranksep='0.9',
    pad='0.6'
)

# ─── Título decorativo ───────────────────────────────────────────────────────
dot.node('titulo', shape='none', margin='0', label='''<
<TABLE BORDER="0" CELLBORDER="0" CELLSPACING="0">
  <TR><TD><FONT FACE="Helvetica-Bold" POINT-SIZE="26" COLOR="#1B4332">
    🌿 Proceso de Fotosíntesis 🌿
  </FONT></TD></TR>
  <TR><TD><FONT FACE="Helvetica" POINT-SIZE="12" COLOR="#52796F">
    La magia verde que sostiene la vida en la Tierra
  </FONT></TD></TR>
</TABLE>>''')

# ─── ENTRADAS ────────────────────────────────────────────────────────────────
dot.node('sol', label='''<
<TABLE BORDER="2" CELLBORDER="0" CELLSPACING="4" BGCOLOR="#FFF9C4" STYLE="ROUNDED">
  <TR><TD><FONT POINT-SIZE="28">☀️</FONT></TD></TR>
  <TR><TD><FONT FACE="Helvetica-Bold" POINT-SIZE="13" COLOR="#E65100">Luz Solar</FONT></TD></TR>
  <TR><TD><FONT FACE="Helvetica" POINT-SIZE="10" COLOR="#BF360C">Energía radiante</FONT></TD></TR>
</TABLE>>''',
shape='none', margin='0')

dot.node('agua', label='''<
<TABLE BORDER="2" CELLBORDER="0" CELLSPACING="4" BGCOLOR="#BBDEFB" STYLE="ROUNDED">
  <TR><TD><FONT POINT-SIZE="28">💧</FONT></TD></TR>
  <TR><TD><FONT FACE="Helvetica-Bold" POINT-SIZE="13" COLOR="#0D47A1">Agua H₂O</FONT></TD></TR>
  <TR><TD><FONT FACE="Helvetica" POINT-SIZE="10" COLOR="#1565C0">Absorbida por las raíces</FONT></TD></TR>
</TABLE>>''',
shape='none', margin='0')

dot.node('co2', label='''<
<TABLE BORDER="2" CELLBORDER="0" CELLSPACING="4" BGCOLOR="#ECEFF1" STYLE="ROUNDED">
  <TR><TD><FONT POINT-SIZE="28">🌬️</FONT></TD></TR>
  <TR><TD><FONT FACE="Helvetica-Bold" POINT-SIZE="13" COLOR="#37474F">CO₂</FONT></TD></TR>
  <TR><TD><FONT FACE="Helvetica" POINT-SIZE="10" COLOR="#546E7A">Tomado del aire</FONT></TD></TR>
</TABLE>>''',
shape='none', margin='0')

# ─── CLOROPLASTO (nodo central) ──────────────────────────────────────────────
dot.node('cloroplasto', label='''<
<TABLE BORDER="3" CELLBORDER="0" CELLSPACING="6" BGCOLOR="#1B4332" STYLE="ROUNDED" COLOR="#52B788">
  <TR><TD><FONT POINT-SIZE="32">🍃</FONT></TD></TR>
  <TR><TD><FONT FACE="Helvetica-Bold" POINT-SIZE="15" COLOR="#D8F3DC">Cloroplasto</FONT></TD></TR>
  <TR><TD><FONT FACE="Helvetica" POINT-SIZE="11" COLOR="#B7E4C7">Contiene Clorofila</FONT></TD></TR>
  <TR><TD><FONT FACE="Helvetica" POINT-SIZE="10" COLOR="#95D5B2">El motor verde de la planta</FONT></TD></TR>
</TABLE>>''',
shape='none', margin='0')

# ─── FASE LUMINOSA ───────────────────────────────────────────────────────────
with dot.subgraph(name='cluster_luz') as c:
    c.attr(
        label='⚡ Fase Luminosa',
        style='filled,rounded',
        fillcolor='#FFF3E0',
        color='#E65100',
        penwidth='2',
        fontname='Helvetica-Bold',
        fontsize='13',
        fontcolor='#BF360C'
    )
    c.node('tilacoides', label='''<
<TABLE BORDER="2" CELLBORDER="0" CELLSPACING="4" BGCOLOR="#FFB74D" STYLE="ROUNDED" COLOR="#E65100">
  <TR><TD><FONT POINT-SIZE="22">🔆</FONT></TD></TR>
  <TR><TD><FONT FACE="Helvetica-Bold" POINT-SIZE="13" COLOR="#4E342E">Tilacoides</FONT></TD></TR>
  <TR><TD><FONT FACE="Helvetica" POINT-SIZE="10" COLOR="#5D4037">Fotosistemas I y II</FONT></TD></TR>
</TABLE>>''', shape='none', margin='0')

    c.node('fotolisis', label='''<
<TABLE BORDER="1" CELLBORDER="0" CELLSPACING="3" BGCOLOR="#FFCC80" STYLE="ROUNDED" COLOR="#FB8C00">
  <TR><TD><FONT POINT-SIZE="18">⚗️</FONT></TD></TR>
  <TR><TD><FONT FACE="Helvetica-Bold" POINT-SIZE="11" COLOR="#4E342E">Fotólisis del Agua</FONT></TD></TR>
  <TR><TD><FONT FACE="Helvetica" POINT-SIZE="9" COLOR="#5D4037">2H₂O → 4H⁺ + 4e⁻ + O₂</FONT></TD></TR>
</TABLE>>''', shape='none', margin='0')

# ─── CICLO DE CALVIN ─────────────────────────────────────────────────────────
with dot.subgraph(name='cluster_calvin') as c:
    c.attr(
        label='🔄 Ciclo de Calvin',
        style='filled,rounded',
        fillcolor='#E8F5E9',
        color='#2E7D32',
        penwidth='2',
        fontname='Helvetica-Bold',
        fontsize='13',
        fontcolor='#1B5E20'
    )
    c.node('estroma', label='''<
<TABLE BORDER="2" CELLBORDER="0" CELLSPACING="4" BGCOLOR="#66BB6A" STYLE="ROUNDED" COLOR="#2E7D32">
  <TR><TD><FONT POINT-SIZE="22">🌱</FONT></TD></TR>
  <TR><TD><FONT FACE="Helvetica-Bold" POINT-SIZE="13" COLOR="#FFFFFF">Estroma</FONT></TD></TR>
  <TR><TD><FONT FACE="Helvetica" POINT-SIZE="10" COLOR="#F1F8E9">Fijación del carbono</FONT></TD></TR>
</TABLE>>''', shape='none', margin='0')

    c.node('g3p', label='''<
<TABLE BORDER="1" CELLBORDER="0" CELLSPACING="3" BGCOLOR="#A5D6A7" STYLE="ROUNDED" COLOR="#388E3C">
  <TR><TD><FONT POINT-SIZE="18">🧪</FONT></TD></TR>
  <TR><TD><FONT FACE="Helvetica-Bold" POINT-SIZE="11" COLOR="#1B5E20">G3P</FONT></TD></TR>
  <TR><TD><FONT FACE="Helvetica" POINT-SIZE="9" COLOR="#2E7D32">Gliceraldehído-3-fosfato</FONT></TD></TR>
</TABLE>>''', shape='none', margin='0')

# ─── PRODUCTOS ───────────────────────────────────────────────────────────────
dot.node('oxigeno', label='''<
<TABLE BORDER="2" CELLBORDER="0" CELLSPACING="4" BGCOLOR="#E3F2FD" STYLE="ROUNDED">
  <TR><TD><FONT POINT-SIZE="28">💨</FONT></TD></TR>
  <TR><TD><FONT FACE="Helvetica-Bold" POINT-SIZE="13" COLOR="#0277BD">Oxígeno O₂</FONT></TD></TR>
  <TR><TD><FONT FACE="Helvetica" POINT-SIZE="10" COLOR="#01579B">Liberado a la atmósfera</FONT></TD></TR>
  <TR><TD><FONT FACE="Helvetica" POINT-SIZE="9" COLOR="#0288D1">¡El aire que respiramos!</FONT></TD></TR>
</TABLE>>''', shape='none', margin='0')

dot.node('glucosa', label='''<
<TABLE BORDER="3" CELLBORDER="0" CELLSPACING="5" BGCOLOR="#E65100" STYLE="ROUNDED" COLOR="#BF360C">
  <TR><TD><FONT POINT-SIZE="30">🍬</FONT></TD></TR>
  <TR><TD><FONT FACE="Helvetica-Bold" POINT-SIZE="14" COLOR="#FFFFFF">Glucosa</FONT></TD></TR>
  <TR><TD><FONT FACE="Helvetica" POINT-SIZE="11" COLOR="#FFCCBC">C₆H₁₂O₆</FONT></TD></TR>
  <TR><TD><FONT FACE="Helvetica" POINT-SIZE="9" COLOR="#FFAB91">Energía para crecer y vivir</FONT></TD></TR>
</TABLE>>''', shape='none', margin='0')

# ─── ECUACIÓN GLOBAL ─────────────────────────────────────────────────────────
dot.node('ecuacion', label='''<
<TABLE BORDER="2" CELLBORDER="0" CELLSPACING="5" BGCOLOR="#F9FBE7" STYLE="ROUNDED" COLOR="#827717">
  <TR><TD><FONT FACE="Helvetica-Bold" POINT-SIZE="11" COLOR="#33691E">
    🌿  Ecuación Global de la Fotosíntesis  🌿
  </FONT></TD></TR>
  <TR><TD><FONT FACE="Helvetica-Bold" POINT-SIZE="13" COLOR="#1B5E20">
    6CO₂  +  6H₂O  +  Luz  ──▶  C₆H₁₂O₆  +  6O₂
  </FONT></TD></TR>
  <TR><TD><FONT FACE="Helvetica" POINT-SIZE="9" COLOR="#558B2F">
    Materia inorgánica + Energía lumínica → Materia orgánica + Oxígeno
  </FONT></TD></TR>
</TABLE>>''', shape='none', margin='0')

# ─── FLUJO DE CONEXIONES ─────────────────────────────────────────────────────
# Entradas → Cloroplasto
dot.edge('titulo',      'sol',         style='invis')
dot.edge('titulo',      'agua',        style='invis')
dot.edge('titulo',      'co2',         style='invis')
dot.edge('sol',         'tilacoides',  label=' energía\n lumínica',  color='#E65100', fontcolor='#E65100', fontsize='10', penwidth='2', fontname='Helvetica')
dot.edge('agua',        'cloroplasto', label=' absorción\n raíces',  color='#1565C0', fontcolor='#1565C0', fontsize='10', penwidth='2', fontname='Helvetica')
dot.edge('co2',         'cloroplasto', label=' estomas\n hoja',      color='#546E7A', fontcolor='#546E7A', fontsize='10', penwidth='2', fontname='Helvetica')

# Cloroplasto → Fases
dot.edge('cloroplasto', 'tilacoides',  label=' capta\n luz',         color='#52B788', fontcolor='#52B788', fontsize='10', penwidth='2', fontname='Helvetica')
dot.edge('cloroplasto', 'estroma',     label=' CO₂\n entra',         color='#52B788', fontcolor='#52B788', fontsize='10', penwidth='2', fontname='Helvetica')

# Fase Luminosa interna
dot.edge('tilacoides',  'fotolisis',   label=' rompe\n H₂O',         color='#FB8C00', fontcolor='#FB8C00', fontsize='10', penwidth='1.5', fontname='Helvetica')
dot.edge('fotolisis',   'oxigeno',     label=' libera\n O₂',         color='#0288D1', fontcolor='#0288D1', fontsize='10', penwidth='2',   fontname='Helvetica', style='bold')
dot.edge('tilacoides',  'estroma',     label=' ATP +\n NADPH',        color='#FF8F00', fontcolor='#FF8F00', fontsize='10', penwidth='2.5', fontname='Helvetica-Bold', style='bold')

# Ciclo Calvin interno
dot.edge('estroma',     'g3p',         label=' fija\n carbono',       color='#388E3C', fontcolor='#388E3C', fontsize='10', penwidth='1.5', fontname='Helvetica')
dot.edge('g3p',         'glucosa',     label=' sintetiza\n glucosa',  color='#E65100', fontcolor='#E65100', fontsize='10', penwidth='2',   fontname='Helvetica', style='bold')

# Productos → Ecuación
dot.edge('glucosa',     'ecuacion',    style='invis')
dot.edge('oxigeno',     'ecuacion',    style='invis')

output = dot.render('/home/user/GraphvizDiagrams/fotosintesis', cleanup=True)
print(f'✅ Diagrama generado: {output}')
