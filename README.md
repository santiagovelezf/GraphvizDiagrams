# 🌿 Graphviz Diagram Skill

> **Crea diagramas hermosos, profesionales y expresivos con Python + Graphviz.**
> Una skill completa con design system, paletas de color, templates reutilizables
> y guía artística para que cualquiera pueda hacer gráficos de nivel pro.

---

## ✨ Resultados que puedes lograr

| Tema Naturaleza 🌿 | Tema Tech Oscuro 🌑 |
|:------------------:|:-------------------:|
| Fotosíntesis con clusters y nodos enriquecidos | Arquitectura de microservicios con neons |
| Paleta: verdes, café tierra, azul agua | Paleta: cyan, purple, pink neon sobre negro |

---

## 📦 Estructura del Repositorio

```
GraphvizDiagrams/
│
├── 📁 skill/                      ← El corazón de la skill
│   ├── design_system.py           ← Paletas, estilos, helpers visuales
│   └── templates.py               ← Funciones para crear diagramas rápido
│
├── 📁 examples/                   ← Diagramas de referencia listos para usar
│   ├── fotosintesis.py            ← Mapa de proceso — tema Naturaleza 🌿
│   └── network.py                 ← Arquitectura de red — tema Tech 🌑
│
├── TIPS.md                        ← Guía artística completa (léela!)
├── BasicTemplate.py               ← Plantilla original de referencia
└── BasicTemplate.ipynb            ← Notebook con documentación interactiva
```

---

## 🚀 Inicio Rápido

### 1. Instalar dependencias

```bash
pip install graphviz
apt-get install graphviz        # Linux
# brew install graphviz         # macOS
```

### 2. Tu primer diagrama en 5 líneas

```python
from graphviz import Digraph
from skill.design_system import apply_theme, node_card, edge_style

dot = Digraph("mi_diagrama", format="pdf")
p = apply_theme(dot, palette_name="nature", title="🌿 Mi Primer Diagrama")

dot.node("inicio", label=node_card("🚀", "Inicio", "Aquí empieza todo",
         bg=p["node_a"], border=p["primary"], text_color=p["text_dark"]))

dot.node("proceso", label=node_card("⚙️", "Proceso", "Transformación",
         bg=p["node_c"], border=p["primary"], text_color=p["text_light"]))

dot.node("fin", label=node_card("🏁", "Resultado", "Objetivo logrado",
         bg=p["node_d"], border=p["primary"], text_color=p["text_light"]))

dot.edge("inicio",   "proceso", **edge_style("flow",   p["secondary"], "ejecutar"))
dot.edge("proceso",  "fin",     **edge_style("energy", p["accent"],    "listo!"))

dot.render("mi_diagrama", cleanup=True)
```

### 3. Usar Quick Templates (aún más rápido)

```python
from skill.templates import quick_flowchart

steps = [
    {"id": "s1", "emoji": "📥", "title": "Recibir datos",     "color": "node_a"},
    {"id": "s2", "emoji": "🔄", "title": "Procesar",          "color": "node_c"},
    {"id": "s3", "emoji": "✅", "title": "Validar",           "color": "secondary"},
    {"id": "s4", "emoji": "📤", "title": "Entregar resultado", "color": "node_d"},
]

quick_flowchart("pipeline", steps,
                palette_name="corporate",
                title="💼 Pipeline de Datos",
                subtitle="Flujo de procesamiento end-to-end")
```

---

## 🎨 Paletas de Color Disponibles

| Nombre | Descripción | Ideal para |
|--------|-------------|------------|
| `"nature"` | Verdes, café tierra, azul agua | Ciencia, biología, sostenibilidad |
| `"tech"` | Neons cyan/pink/lime sobre negro | Arquitecturas, sistemas, AI |
| `"pastel"` | Tonos suaves y amigables | Presentaciones, educación |
| `"corporate"` | Azul marino, naranja, blanco | Negocios, procesos, reportes |

```python
from skill.design_system import palette

p = palette("tech")     # Retorna dict con todos los colores del tema
print(p["primary"])     # "#00F5FF"
print(p["bg"])          # "#0D0D1A"
```

---

## 🧩 API del Design System

### `apply_theme(dot, palette_name, title, subtitle, direction)`
Configura fondo, fuentes, espaciado y crea el nodo de título automáticamente.

### `node_card(emoji, title, subtitle, bg, border, text_color, sub_color)`
Genera una etiqueta HTML tipo tarjeta. El bloque visual más usado.

### `node_pill(text, bg, text_color, border)`
Nodo minimalista tipo etiqueta, ideal para metadatos o leyendas.

### `node_equation(label, formula, detail, bg, border, text_color)`
Bloque especial para ecuaciones o resúmenes al pie del diagrama.

### `edge_style(kind, color, label, fontcolor)`
Retorna atributos de flecha. Tipos disponibles:
`"flow"` · `"data"` · `"energy"` · `"weak"` · `"bidirect"` · `"invisible"`

---

## 📚 Ejemplos Incluidos

### 🌿 Fotosíntesis (`examples/fotosintesis.py`)
Diagrama de proceso biológico con:
- Clusters para Fase Luminosa y Ciclo de Calvin
- Nodos enriquecidos con emoji + subtítulos científicos
- Flechas de colores semánticos
- Ecuación química al pie

```bash
python examples/fotosintesis.py
```

### 🌑 Arquitectura de Microservicios (`examples/network.py`)
Diagrama de red con tema tech oscuro:
- 4 clusters: Clientes, Gateway, Microservicios, Infraestructura
- Nodos con detalles de tecnología (JWT, Redis, Kafka, etc.)
- Flechas de diferentes tipos (HTTPS, datos, eventos, métricas)
- Panel de observabilidad integrado

```bash
python examples/network.py
```

---

## 🎓 Guía Artística

Lee **[TIPS.md](./TIPS.md)** para aprender sobre:
- Principios de jerarquía visual
- Regla de los 3 colores
- Cuándo usar cada forma de nodo
- Motores de renderizado (`dot`, `neato`, `fdp`, `circo`...)
- Exportación en alta resolución (PDF, SVG, PNG)
- Anti-patrones comunes a evitar
- Checklist del diagrama profesional

---

## 🛠️ Requisitos

```txt
Python >= 3.8
graphviz >= 0.20          # pip install graphviz
Graphviz binarios         # apt-get install graphviz / brew install graphviz

# Para conversión a PNG:
pdf2image >= 1.16         # pip install pdf2image
Pillow >= 9.0             # pip install pillow
poppler-utils             # apt-get install poppler-utils
```

---

## 💡 Ideas para Extender la Skill

- [ ] Añadir paleta `"warm"` (rojos, naranjas, terracotas)
- [ ] Template `quick_mindmap()` para mapas mentales
- [ ] Template `quick_timeline()` para líneas de tiempo
- [ ] Template `quick_orgchart()` para organigramas
- [ ] Exportador batch: genera PNG + SVG + PDF en un comando
- [ ] Integración con Claude API para generar diagramas desde texto

---

*Hecho con 🌿 y mucho ☀️ — De primeros pinos a diagramas profesionales.*
