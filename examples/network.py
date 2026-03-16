"""
╔══════════════════════════════════════════════════════════════╗
║  Ejemplo: Arquitectura de Microservicios                     ║
║  Tema: Tech / Oscura  🌑                                     ║
║  Técnica: Diagrama de Red con clusters por dominio           ║
╚══════════════════════════════════════════════════════════════╝

Cómo usar el design system:
    - apply_theme() configura fondo, fuentes y dirección del grafo
    - node_card() genera nodos HTML enriquecidos con emoji + texto
    - edge_style() devuelve atributos de flechas con estilo semántico
    - palette() da acceso a todos los colores del tema elegido
"""

import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from graphviz import Digraph
from skill.design_system import apply_theme, node_card, node_pill, node_equation, edge_style, palette

# ── Inicializar diagrama con tema tech ───────────────────────
dot = Digraph("Microservicios", format="pdf")
p = apply_theme(dot, palette_name="tech",
                title="⬡  Arquitectura de Microservicios  ⬡",
                subtitle="Sistema distribuido — Tech Stack moderno",
                direction="LR")

dot.attr(nodesep="0.8", ranksep="1.1")

# ── Nodo título ──────────────────────────────────────────────
# (ya creado por apply_theme como __title__)

# ══════════════════════════════════════════════════════════════
#  CLUSTER: CLIENTES
# ══════════════════════════════════════════════════════════════
with dot.subgraph(name="cluster_clients") as c:
    c.attr(label="👥  Clientes", style="filled,rounded",
           fillcolor=p["light"], color=p["node_a"],
           penwidth="2", fontname="Helvetica-Bold",
           fontsize="12", fontcolor=p["node_a"])

    c.node("web", label=node_card(
        "🌐", "Web App", "React / Next.js",
        bg="#0D1B2A", border=p["node_a"],
        text_color=p["node_a"], sub_color=p["text_light"]), shape="none", margin="0")

    c.node("mobile", label=node_card(
        "📱", "Mobile App", "React Native / Flutter",
        bg="#0D1B2A", border=p["node_a"],
        text_color=p["node_a"], sub_color=p["text_light"]), shape="none", margin="0")

    c.node("iot", label=node_card(
        "🤖", "Dispositivos IoT", "Sensores / Edge devices",
        bg="#0D1B2A", border=p["node_a"],
        text_color=p["node_a"], sub_color=p["text_light"]), shape="none", margin="0")

# ══════════════════════════════════════════════════════════════
#  CLUSTER: API GATEWAY
# ══════════════════════════════════════════════════════════════
with dot.subgraph(name="cluster_gateway") as c:
    c.attr(label="🔀  Gateway Layer", style="filled,rounded",
           fillcolor=p["light"], color=p["secondary"],
           penwidth="2", fontname="Helvetica-Bold",
           fontsize="12", fontcolor=p["secondary"])

    c.node("gateway", label=node_card(
        "⚡", "API Gateway", "Rate limit · Auth · Routing",
        bg=p["mid"], border=p["secondary"],
        text_color=p["secondary"], sub_color=p["text_light"],
        border_width=3), shape="none", margin="0")

    c.node("lb", label=node_card(
        "⚖️", "Load Balancer", "NGINX / Traefik",
        bg=p["mid"], border=p["secondary"],
        text_color=p["secondary"], sub_color=p["text_light"]), shape="none", margin="0")

# ══════════════════════════════════════════════════════════════
#  CLUSTER: MICROSERVICIOS CORE
# ══════════════════════════════════════════════════════════════
with dot.subgraph(name="cluster_services") as c:
    c.attr(label="⚙️  Microservicios Core", style="filled,rounded",
           fillcolor=p["light"], color=p["node_c"],
           penwidth="2", fontname="Helvetica-Bold",
           fontsize="12", fontcolor=p["node_c"])

    c.node("auth", label=node_card(
        "🔐", "Auth Service", "JWT · OAuth2 · SSO",
        bg=p["mid"], border=p["node_c"],
        text_color=p["node_c"], sub_color=p["text_light"]), shape="none", margin="0")

    c.node("users", label=node_card(
        "👤", "User Service", "CRUD · Perfiles · Roles",
        bg=p["mid"], border=p["node_c"],
        text_color=p["node_c"], sub_color=p["text_light"]), shape="none", margin="0")

    c.node("orders", label=node_card(
        "🛒", "Order Service", "Pedidos · Inventario",
        bg=p["mid"], border=p["node_c"],
        text_color=p["node_c"], sub_color=p["text_light"]), shape="none", margin="0")

    c.node("notify", label=node_card(
        "🔔", "Notification Service", "Email · Push · SMS",
        bg=p["mid"], border=p["node_c"],
        text_color=p["node_c"], sub_color=p["text_light"]), shape="none", margin="0")

    c.node("ai", label=node_card(
        "🧠", "AI Service", "ML Models · Claude API",
        bg=p["mid"], border=p["node_d"],
        text_color=p["node_d"], sub_color=p["text_light"],
        border_width=3), shape="none", margin="0")

# ══════════════════════════════════════════════════════════════
#  CLUSTER: INFRAESTRUCTURA / DATOS
# ══════════════════════════════════════════════════════════════
with dot.subgraph(name="cluster_infra") as c:
    c.attr(label="🗄️  Datos e Infraestructura", style="filled,rounded",
           fillcolor=p["light"], color=p["node_b"],
           penwidth="2", fontname="Helvetica-Bold",
           fontsize="12", fontcolor=p["node_b"])

    c.node("db_pg", label=node_card(
        "🐘", "PostgreSQL", "Users · Orders DB",
        bg=p["mid"], border=p["node_b"],
        text_color=p["node_b"], sub_color=p["text_light"]), shape="none", margin="0")

    c.node("db_redis", label=node_card(
        "⚡", "Redis Cache", "Sessions · Rate limit",
        bg=p["mid"], border=p["node_b"],
        text_color=p["node_b"], sub_color=p["text_light"]), shape="none", margin="0")

    c.node("queue", label=node_card(
        "📨", "Message Queue", "RabbitMQ / Kafka",
        bg=p["mid"], border=p["node_b"],
        text_color=p["node_b"], sub_color=p["text_light"]), shape="none", margin="0")

    c.node("storage", label=node_card(
        "☁️", "Object Storage", "S3 / MinIO",
        bg=p["mid"], border=p["node_b"],
        text_color=p["node_b"], sub_color=p["text_light"]), shape="none", margin="0")

# ══════════════════════════════════════════════════════════════
#  CONEXIONES
# ══════════════════════════════════════════════════════════════
# Clientes → Gateway
for client in ["web", "mobile", "iot"]:
    dot.edge(client, "lb", **edge_style("flow", p["node_a"], "HTTPS"))

dot.edge("lb", "gateway", **edge_style("energy", p["secondary"]))

# Gateway → Servicios
dot.edge("gateway", "auth",   **edge_style("flow", p["node_c"], "verifica token"))
dot.edge("gateway", "users",  **edge_style("flow", p["node_c"]))
dot.edge("gateway", "orders", **edge_style("flow", p["node_c"]))
dot.edge("gateway", "ai",     **edge_style("flow", p["node_d"], "inferencia"))

# Servicios → Datos
dot.edge("auth",   "db_redis", **edge_style("data", p["node_b"], "session"))
dot.edge("users",  "db_pg",    **edge_style("data", p["node_b"]))
dot.edge("orders", "db_pg",    **edge_style("data", p["node_b"]))
dot.edge("orders", "queue",    **edge_style("data", p["node_b"], "evento"))
dot.edge("ai",     "storage",  **edge_style("data", p["node_b"], "modelos"))

# Queue → Notificaciones
dot.edge("queue",  "notify",   **edge_style("energy", p["node_d"], "trigger"))

# Monitoreo
dot.node("monitor", label=node_pill(
    "📊  Observability  |  Prometheus · Grafana · Jaeger",
    bg=p["mid"], text_color=p["primary"], border=p["primary"]),
    shape="none", margin="0")

for svc in ["gateway", "auth", "users", "orders", "ai", "notify"]:
    dot.edge(svc, "monitor", **edge_style("weak", p["primary"], "métricas"))

# ══════════════════════════════════════════════════════════════
#  PIE: STACK TECNOLÓGICO
# ══════════════════════════════════════════════════════════════
dot.node("stack", label=node_equation(
    "🛠️  Tech Stack",
    "Docker · Kubernetes · CI/CD · GitOps",
    "Desplegado en cloud con auto-scaling y zero-downtime deploys",
    bg=p["mid"], border=p["primary"], text_color=p["primary"]),
    shape="none", margin="0")

# Render
out_path = os.path.join(os.path.dirname(__file__), "network")
output = dot.render(out_path, cleanup=True)
print(f"✅ Diagrama de red generado: {output}")
