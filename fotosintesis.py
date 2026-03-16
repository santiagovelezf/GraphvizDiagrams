from graphviz import Digraph

dot = Digraph('Fotosíntesis', format='pdf')
dot.attr(rankdir='TB', bgcolor='#f0f8e8', label='Proceso de Fotosíntesis', fontsize='20', fontcolor='darkgreen')

# Estilos
dot.attr('node', style='filled', fontname='Helvetica', fontsize='12')

# Entradas
dot.node('luz',   '☀️ Luz Solar',         shape='ellipse',  fillcolor='#FFD700', fontcolor='black')
dot.node('agua',  '💧 Agua (H₂O)',         shape='ellipse',  fillcolor='#87CEEB', fontcolor='black')
dot.node('co2',   '🌬️ CO₂',              shape='ellipse',  fillcolor='#D3D3D3', fontcolor='black')

# Proceso
dot.node('clorofila', '🌿 Cloroplasto\n(Clorofila)',  shape='box',     fillcolor='#228B22', fontcolor='white')
dot.node('fase_luz',  'Fase Luminosa\n(Tilacoides)',  shape='diamond', fillcolor='#FFA500', fontcolor='black')
dot.node('fase_cal',  'Ciclo de Calvin\n(Estroma)',   shape='diamond', fillcolor='#32CD32', fontcolor='black')

# Salidas
dot.node('glucosa', '🍬 Glucosa (C₆H₁₂O₆)\n(Energía para la planta)', shape='ellipse', fillcolor='#FF8C00', fontcolor='white')
dot.node('oxigeno', '💨 Oxígeno (O₂)\n(Liberado a la atmósfera)',      shape='ellipse', fillcolor='#00BFFF', fontcolor='black')

# Conexiones
dot.edge('luz',      'fase_luz',  label=' energía lumínica')
dot.edge('agua',     'clorofila', label=' absorción')
dot.edge('co2',      'clorofila', label=' absorción')
dot.edge('clorofila','fase_luz')
dot.edge('fase_luz', 'oxigeno',   label=' se libera O₂')
dot.edge('fase_luz', 'fase_cal',  label=' ATP + NADPH')
dot.edge('clorofila','fase_cal')
dot.edge('fase_cal', 'glucosa',   label=' se produce glucosa')

# Ecuacion global al pie
dot.node('ecuacion', '6CO₂ + 6H₂O + Luz  →  C₆H₁₂O₆ + 6O₂',
         shape='note', fillcolor='#FFFACD', fontcolor='darkgreen', fontsize='13')
dot.edge('glucosa', 'ecuacion', style='invis')
dot.edge('oxigeno', 'ecuacion', style='invis')

output = dot.render('/home/user/GraphvizDiagrams/fotosintesis', cleanup=True)
print(f'Diagrama generado: {output}')
