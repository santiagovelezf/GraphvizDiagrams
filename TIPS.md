# 🎨 Guía Artística y de Renderizado — Graphviz Diagram Skill

> Tips profesionales para crear diagramas hermosos, claros y memorables.

---

## 1. Principios Fundamentales de Diseño

### ✦ Jerarquía Visual
El ojo humano necesita saber **qué mirar primero**. Usa tamaño, color y posición para guiarlo:
- **Nodo más importante** → más grande, más colorido, bordes más gruesos
- **Procesos secundarios** → tamaño medio, colores complementarios
- **Etiquetas y metadata** → pequeñas, tonos suaves

### ✦ Regla de los 3 Colores
Un diagrama hermoso raramente usa más de **3-4 colores base**:
- 1 color principal (el protagonista)
- 1 color de acento (llamadas a la acción / resultados)
- 1 color neutro (fondo / bordes)
- Opcional: 1 color de alerta (errores / decisiones críticas)

### ✦ Espacio en Blanco (Breathing Room)
Nunca apiñes nodos. Usa `nodesep` y `ranksep` generosamente:
```python
dot.attr(nodesep="0.8", ranksep="1.0", pad="0.6")
```

---

## 2. Tips de Color

### 🌈 Contraste de Texto
| Fondo oscuro (< #808080) | Fondo claro (> #808080) |
|--------------------------|-------------------------|
| Texto: `#FFFFFF` o `#E0E0FF` | Texto: `#1A1A1A` o color oscuro del tema |

### 🎨 Paletas Probadas
```python
# Naturaleza
primario  = "#1B4332"   # Verde bosque
acento    = "#52B788"   # Verde esmeralda
highlight = "#D8F3DC"   # Verde menta suave

# Tech / Oscura
bg        = "#0D0D1A"   # Negro azulado
neon_cyan = "#00F5FF"
neon_pink = "#FF2D78"
neon_lime = "#39FF14"

# Calidez corporativa
azul      = "#1E3A5F"
naranja   = "#F18F01"
gris_luz  = "#F8FAFC"
```

### 💡 Tip Avanzado: Gradiente Simulado
Graphviz no soporta gradientes nativos, pero puedes **simular profundidad**
usando clusters con `fillcolor` y nodos con `style="filled"`:
```python
with dot.subgraph(name="cluster_deep") as c:
    c.attr(fillcolor="#E8F5E9", color="#2E7D32", style="filled,rounded")
    # Los nodos dentro heredan el fondo
```

---

## 3. Tipografía

Graphviz permite estas fuentes en `FONT FACE` (HTML labels):

| Fuente | Uso recomendado |
|--------|-----------------|
| `Helvetica-Bold` | Títulos, nodos principales |
| `Helvetica` | Cuerpo, subtítulos, etiquetas |
| `Courier` | Código, fórmulas, comandos |
| `Times-Bold` | Documentos formales |

### Tamaños sugeridos
```
Título principal:   22-26pt
Nombre del nodo:    13-15pt
Subtítulo nodo:     10-11pt
Etiqueta de edge:   9-10pt
Nota al pie:        9pt
```

---

## 4. Formas y Cuando Usarlas

| Forma (`shape=`) | Significado semántico |
|------------------|-----------------------|
| `ellipse` | Inicio / Fin de proceso |
| `box` / `rectangle` | Proceso, acción |
| `diamond` | Decisión (sí/no) |
| `cylinder` | Base de datos |
| `parallelogram` | Entrada / Salida de datos |
| `hexagon` | Componente de sistema |
| `none` (HTML label) | ✅ **Máximo control visual** |

> **Pro tip**: Usa siempre `shape="none"` con HTML labels para el mayor
> control sobre el aspecto visual. Las formas nativas de Graphviz son básicas.

---

## 5. Tipos de Flechas (Edges)

```python
# Semántica de flechas — úsalas con significado
edge_style("flow")      # → flujo principal, proceso a proceso
edge_style("data")      # --> transferencia de datos
edge_style("energy")    # ⇒ conexión crítica / alta importancia
edge_style("weak")      # ···> relación débil / opcional
edge_style("bidirect")  # ↔ relación bidireccional
```

### Colores de edges con significado
```python
color="#E65100"   # Rojo/naranja → alerta, crítico
color="#1565C0"   # Azul → datos, información
color="#2E7D32"   # Verde → éxito, flujo positivo
color="#7B1FA2"   # Morado → proceso especial / AI
color="#F57F17"   # Ámbar → advertencia / pendiente
```

---

## 6. Layout y Dirección

```python
# Cuándo usar cada dirección
rankdir="TB"  # Top-Bottom: flowcharts, procesos lineales
rankdir="LR"  # Left-Right: pipelines, arquitecturas, timelines
rankdir="BT"  # Bottom-Top: organigramas invertidos
rankdir="RL"  # Right-Left: flujos de derecha a izquierda
```

### Motores de renderizado
```python
Digraph(engine="dot")     # Default — mejor para jerarquías
Digraph(engine="neato")   # Mejor para redes / grafos sin jerarquía
Digraph(engine="circo")   # Layouts circulares
Digraph(engine="twopi")   # Radial desde un centro
Digraph(engine="fdp")     # Force-directed — redes complejas
Digraph(engine="sfdp")    # Como fdp pero más rápido para grafos grandes
```

---

## 7. Resolución y Calidad de Exportación

```python
# Alta resolución para presentaciones / impresión
dot.attr(dpi="300")

# Formatos recomendados
format="pdf"   # Vectorial ✅ — para compartir e imprimir
format="svg"   # Vectorial ✅ — para web / edición posterior
format="png"   # Raster — para previews rápidos (usar dpi=200+)

# Exportar en múltiples formatos a la vez
for fmt in ["pdf", "svg", "png"]:
    d = Digraph(format=fmt)
    # ... construir diagrama ...
    d.render(f"output_{fmt}", cleanup=True)
```

---

## 8. Clusters y Agrupación

Los clusters dan **contexto y estructura** al diagrama:

```python
with dot.subgraph(name="cluster_grupo") as c:
    c.attr(
        label="📦 Nombre del Grupo",
        style="filled,rounded",      # rounded = esquinas redondeadas
        fillcolor="#E8F5E9",          # fondo del cluster
        color="#2E7D32",              # color del borde
        penwidth="2",                 # grosor del borde
        fontname="Helvetica-Bold",
        fontsize="12",
        fontcolor="#1B5E20"           # color del label
    )
    c.node("nodo_dentro", ...)
```

> ⚠️ El nombre del subgraph **debe** empezar con `cluster_` para que
> Graphviz lo renderice como un recuadro agrupador.

---

## 9. HTML Labels — El Superpoder de Graphviz

Con `shape="none"` y etiquetas HTML puedes crear nodos ricos:

```python
dot.node("mi_nodo", shape="none", margin="0", label='''<
<TABLE BORDER="2" CELLBORDER="0" CELLSPACING="4"
       BGCOLOR="#1B4332" STYLE="ROUNDED" COLOR="#52B788">
  <TR><TD><FONT POINT-SIZE="24">🌿</FONT></TD></TR>
  <TR><TD><FONT FACE="Helvetica-Bold" POINT-SIZE="14" COLOR="#D8F3DC">
    Título del Nodo
  </FONT></TD></TR>
  <TR><TD><FONT FACE="Helvetica" POINT-SIZE="10" COLOR="#95D5B2">
    Subtítulo descriptivo
  </FONT></TD></TR>
</TABLE>>''')
```

### Elementos HTML soportados
| Tag | Uso |
|-----|-----|
| `<TABLE>` | Contenedor principal con `BGCOLOR`, `BORDER`, `STYLE="ROUNDED"` |
| `<TR><TD>` | Filas y celdas |
| `<FONT>` | Tipografía con `FACE`, `POINT-SIZE`, `COLOR` |
| `<B>`, `<I>` | Negrita e itálica |
| `<BR/>` | Salto de línea dentro de texto |

---

## 10. Checklist de Diagrama Profesional

Antes de exportar, verifica:

- [ ] ¿Hay un **título claro** que explique qué muestra el diagrama?
- [ ] ¿Los colores tienen **significado consistente** (mismo color = mismo tipo)?
- [ ] ¿El **contraste** texto/fondo supera ratio 4.5:1 (accesibilidad)?
- [ ] ¿Hay suficiente **espacio entre nodos** (`nodesep` ≥ 0.5)?
- [ ] ¿Las **flechas tienen etiquetas** donde el flujo no es obvio?
- [ ] ¿Los **clusters agrupan** conceptualmente lo que debe estar junto?
- [ ] ¿Se exporta en **formato vectorial** (PDF o SVG) para máxima calidad?
- [ ] ¿El diagrama se **lee en la dirección correcta** (TB o LR según el flujo)?

---

## 11. Anti-patrones a Evitar

| ❌ Anti-patrón | ✅ Solución |
|----------------|-------------|
| Más de 5 colores distintos | Paleta de 3-4 colores + variaciones |
| Nodos sin etiquetas descriptivas | Siempre título + subtítulo en nodos clave |
| Flechas cruzándose innecesariamente | Reordenar clusters y jerarquías con `rank` |
| Texto muy pequeño (<9pt) | Mínimo 10pt para subtítulos, 12pt para títulos |
| Exportar solo en PNG para presentaciones | Siempre PDF o SVG como master |
| Diagrama sin título ni leyenda | Añadir nodo de título y/o ecuación resumen |

---

*Made with 🌿 Graphviz Diagram Skill — github.com/santiagovelezf/GraphvizDiagrams*
