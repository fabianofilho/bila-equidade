"""
Script para gerar o fluxograma melhorado do BILA/BIANO.
"""

import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch

fig, ax = plt.subplots(figsize=(14, 22))
ax.set_xlim(0, 14)
ax.set_ylim(0, 22)
ax.axis('off')

# ── Palette ──────────────────────────────────────────────────────────────────
C_INPUT   = "#D6EAF8"   # azul claro  – inputs
C_PROCESS = "#D5F5E3"   # verde claro – processamento
C_CALC    = "#FEF9E7"   # amarelo     – cálculo
C_FORMULA = "#FDEBD0"   # laranja     – fórmula
C_DECIDE  = "#F9EBEA"   # rosa        – decisão
C_OUTPUT  = "#EBF5FB"   # azul suave  – saída
C_TIER    = "#F4ECF7"   # lilás       – tiers de interpretação
EDGE      = "#555555"
TEXT      = "#222222"


def box(ax, x, y, w, h, label, sublabel=None, color=C_PROCESS,
        fontsize=10, subfontsize=8.2, radius=0.25):
    patch = FancyBboxPatch(
        (x - w / 2, y - h / 2), w, h,
        boxstyle=f"round,pad=0.05,rounding_size={radius}",
        linewidth=1.4, edgecolor=EDGE, facecolor=color, zorder=3
    )
    ax.add_patch(patch)
    if sublabel:
        ax.text(x, y + 0.12, label, ha='center', va='center',
                fontsize=fontsize, fontweight='bold', color=TEXT, zorder=4)
        ax.text(x, y - 0.28, sublabel, ha='center', va='center',
                fontsize=subfontsize, color="#444444", style='italic', zorder=4)
    else:
        ax.text(x, y, label, ha='center', va='center',
                fontsize=fontsize, fontweight='bold', color=TEXT, zorder=4)


def diamond(ax, x, y, w, h, label, color=C_DECIDE, fontsize=9):
    pts = [(x, y + h / 2), (x + w / 2, y), (x, y - h / 2), (x - w / 2, y)]
    patch = plt.Polygon(pts, closed=True, linewidth=1.4,
                        edgecolor=EDGE, facecolor=color, zorder=3)
    ax.add_patch(patch)
    ax.text(x, y, label, ha='center', va='center',
            fontsize=fontsize, fontweight='bold', color=TEXT, zorder=4)


def arrow(ax, x1, y1, x2, y2, label=None, color=EDGE):
    ax.annotate("", xy=(x2, y2), xytext=(x1, y1),
                arrowprops=dict(arrowstyle="-|>", color=color,
                                lw=1.4, mutation_scale=14), zorder=2)
    if label:
        mx, my = (x1 + x2) / 2, (y1 + y2) / 2
        ax.text(mx + 0.1, my, label, fontsize=8, color=color,
                ha='left', va='center', style='italic')


def curved_arrow(ax, x1, y1, x2, y2, color=EDGE):
    ax.annotate("", xy=(x2, y2), xytext=(x1, y1),
                arrowprops=dict(
                    arrowstyle="-|>", color=color, lw=1.4,
                    mutation_scale=14,
                    connectionstyle="arc3,rad=0.3"
                ), zorder=2)


# ── Title ─────────────────────────────────────────────────────────────────────
ax.text(7, 21.5, "BILA / BIANO — Fluxo de Cálculo", ha='center', va='center',
        fontsize=14, fontweight='bold', color="#1A5276")
ax.text(7, 21.1, "Benefit Intersectional Adjusted Net Optimization", ha='center',
        va='center', fontsize=10, color="#555555", style='italic')

# ── Section: INPUTS ───────────────────────────────────────────────────────────
ax.text(7, 20.65, "ENTRADAS", ha='center', va='center',
        fontsize=8.5, color="#888888", fontweight='bold')

# Input boxes  (y=20.2)
box(ax, 2.8, 20.1, 3.2, 0.65, "y_true  /  y_pred_proba",
    "Rótulos reais + probabilidades preditas", C_INPUT, fontsize=9)
box(ax, 7.0, 20.1, 2.4, 0.65, "threshold",
    "Padrão: 0.5", C_INPUT, fontsize=9)
box(ax, 10.8, 20.1, 2.8, 0.65, "sensitive_features_df",
    "Atributos demográficos", C_INPUT, fontsize=9)
box(ax, 7.0, 19.15, 2.4, 0.65, "cost_benefit_ratio",
    "Custo(FP) / Benefício(TP)", C_INPUT, fontsize=9)

# Arrows from inputs down to Stratification
arrow(ax, 2.8, 19.77, 2.8, 18.92)
arrow(ax, 7.0, 19.77, 7.0, 19.48)   # threshold → CBR region
arrow(ax, 7.0, 18.82, 7.0, 18.92)   # CBR → stratification
arrow(ax, 10.8, 19.77, 10.8, 18.92)

# Merge at stratification (y=18.6)
box(ax, 7.0, 18.6, 7.6, 0.62,
    "Estratificação Interseccional",
    "Combinação de todos os atributos sensíveis → subgrupos únicos",
    C_PROCESS, fontsize=10)

arrow(ax, 2.8, 18.92, 3.2, 18.92)
arrow(ax, 10.8, 18.92, 10.8, 18.6)

# ── Section: SUBGROUPS ────────────────────────────────────────────────────────
arrow(ax, 7.0, 18.29, 7.0, 17.72)

box(ax, 7.0, 17.42, 8.4, 0.6,
    "Subgrupos Interseccionais  (g₁, g₂, …, gₙ)",
    "Ex: Jovem×Normal, Jovem×Alto, Sênior×Normal, Sênior×Alto",
    C_PROCESS, fontsize=9.5)

# ── Section: NET BENEFIT per subgroup ────────────────────────────────────────
arrow(ax, 7.0, 17.12, 7.0, 16.52)

box(ax, 7.0, 16.22, 9.0, 0.6,
    "Para cada subgrupo gᵢ  →  calcular Net Benefit (NBᵢ)",
    "Aplicar threshold → obter TP, FP, TN, FN do subgrupo",
    C_CALC, fontsize=9.5)

arrow(ax, 7.0, 15.92, 7.0, 15.4)

# Formula box
box(ax, 7.0, 15.1, 8.6, 0.6,
    "NB(gᵢ) = (TP / N)  −  (FP / N) × cost_benefit_ratio",
    "N = tamanho do subgrupo  |  CBR = custo do FP relativo ao TP",
    C_FORMULA, fontsize=9.5)

arrow(ax, 7.0, 14.8, 7.0, 14.25)

box(ax, 7.0, 13.95, 6.0, 0.6,
    "Coletar todos os NBᵢ  →  vetor de net benefits",
    "Remover NaN  |  calcular min, max, média, range",
    C_CALC, fontsize=9)

# ── DECISION: single subgroup or all equal ────────────────────────────────────
arrow(ax, 7.0, 13.65, 7.0, 13.1)

diamond(ax, 7.0, 12.75, 5.2, 0.7,
        "Subgrupo único ou\ntodos NBᵢ iguais?")

# Branch YES (left side – goes to a small equidade box)
ax.annotate("", xy=(3.5, 12.75), xytext=(4.4, 12.75),
            arrowprops=dict(arrowstyle="-|>", color=EDGE, lw=1.4,
                            mutation_scale=14), zorder=2)
ax.text(3.9, 12.87, "Sim", fontsize=8, color=EDGE, ha='center', style='italic')

box(ax, 2.5, 12.75, 2.0, 0.62,
    "NBₘᵢₙ ≥ 0 ?", color=C_DECIDE, fontsize=9)

# Yes → 1.0  (goes down and right)
ax.annotate("", xy=(2.5, 11.72), xytext=(2.5, 12.44),
            arrowprops=dict(arrowstyle="-|>", color="#1E8449", lw=1.4,
                            mutation_scale=14), zorder=2)
ax.text(2.62, 12.1, "Sim → 1.0", fontsize=8, color="#1E8449", style='italic')

# No → 0.0  (goes further left then down)
ax.annotate("", xy=(1.1, 12.75), xytext=(1.5, 12.75),
            arrowprops=dict(arrowstyle="-|>", color="#C0392B", lw=1.4,
                            mutation_scale=14), zorder=2)
ax.text(1.3, 12.87, "Não → 0.0", fontsize=8, color="#C0392B", ha='center', style='italic')
ax.annotate("", xy=(1.1, 11.72), xytext=(1.1, 12.75),
            arrowprops=dict(arrowstyle="-|>", color="#C0392B", lw=1.4,
                            mutation_scale=14), zorder=2)

# Score 1.0 and 0.0 boxes merge downward
box(ax, 1.85, 11.42, 1.8, 0.55,
    "Score = 1.0\nou 0.0",
    color=C_OUTPUT, fontsize=8.5)

arrow(ax, 1.85, 11.14, 1.85, 10.04)

# Branch NO continues down through formula
arrow(ax, 7.0, 12.4, 7.0, 11.82, label="Não")

# ── BIANO Formula ─────────────────────────────────────────────────────────────
box(ax, 7.0, 11.52, 9.0, 0.62,
    "Normalizar média e range para [0, 1]  (escala: 1 + CBR)",
    "norm_mean = (mean_NB + CBR) / (1+CBR)   |   norm_range = range_NB / (1+CBR)",
    C_FORMULA, fontsize=9)

arrow(ax, 7.0, 11.21, 7.0, 10.65)

box(ax, 7.0, 10.35, 8.0, 0.62,
    "BIANO = norm_mean  ×  (1 − norm_range)",
    "Alta média + baixa dispersão  →  score próximo de 1",
    C_FORMULA, fontsize=9.5)

arrow(ax, 7.0, 10.04, 7.0, 9.82)

# Merge branch from left (Score 1.0/0.0) with main path at BIANO Score
ax.annotate("", xy=(4.4, 9.82), xytext=(1.85, 10.04),
            arrowprops=dict(arrowstyle="-|>", color=EDGE, lw=1.4,
                            mutation_scale=12,
                            connectionstyle="arc3,rad=-0.25"), zorder=2)

box(ax, 7.0, 9.55, 5.2, 0.55,
    "BIANO Score ∈ [0, 1]  (clipped)",
    "Score final único representando equidade do modelo",
    C_OUTPUT, fontsize=9.5)

# ── OUTPUTS: Score interpretation + Visualization ────────────────────────────
arrow(ax, 7.0, 9.27, 4.4, 8.72)
arrow(ax, 7.0, 9.27, 9.6, 8.72)

# Left branch: interpretation
box(ax, 3.8, 8.42, 4.6, 0.62,
    "Interpretação do Score",
    "Classificação em tiers de equidade",
    C_TIER, fontsize=9.5)

arrow(ax, 3.8, 8.11, 3.8, 7.52)

# Tier boxes
tier_data = [
    (3.8, 7.22, "≥ 0.90  —  EXCELENTE",  "#1E8449", "#D5F5E3"),
    (3.8, 6.62, "≥ 0.80  —  BOM",         "#2471A3", "#D6EAF8"),
    (3.8, 6.02, "≥ 0.70  —  MODERADO",    "#B7950B", "#FEF9E7"),
    (3.8, 5.42, "< 0.70  —  CRÍTICO",     "#C0392B", "#FADBD8"),
]
for tx, ty, tlabel, tc, tfc in tier_data:
    patch = FancyBboxPatch((tx - 2.1, ty - 0.22), 4.2, 0.44,
                           boxstyle="round,pad=0.04,rounding_size=0.12",
                           linewidth=1.2, edgecolor=tc, facecolor=tfc, zorder=3)
    ax.add_patch(patch)
    ax.text(tx, ty, tlabel, ha='center', va='center',
            fontsize=9, color=tc, fontweight='bold', zorder=4)
    if ty > 5.42:
        arrow(ax, tx, ty - 0.22, tx, ty - 0.38)

# Right branch: visualization
box(ax, 9.6, 8.42, 4.4, 0.62,
    "Visualização por Subgrupo",
    "Gráfico de barras: NBᵢ por grupo interseccional",
    C_OUTPUT, fontsize=9.5)

arrow(ax, 9.6, 8.11, 9.6, 7.52)

box(ax, 9.6, 7.22, 4.4, 0.62,
    "plot_biano_subgroups()",
    "Identifica grupos com menor benefício líquido",
    C_PROCESS, fontsize=9)

# ── FINAL DECISION ────────────────────────────────────────────────────────────
arrow(ax, 3.8, 5.2, 3.8, 4.72)
arrow(ax, 9.6, 6.91, 9.6, 4.72)

box(ax, 6.7, 4.45, 9.0, 0.55,
    "Decisão Clínica  /  Ajuste do Modelo",
    "Rebalancear subgrupos subatendidos  |  Recalibrar threshold  |  Coletar mais dados",
    "#E8DAEF", fontsize=9.5)

# ── Legend ────────────────────────────────────────────────────────────────────
legend_items = [
    (C_INPUT,   "Entradas"),
    (C_PROCESS, "Processamento"),
    (C_CALC,    "Cálculo / Agrupamento"),
    (C_FORMULA, "Fórmula matemática"),
    (C_DECIDE,  "Decisão"),
    (C_OUTPUT,  "Saída"),
    (C_TIER,    "Interpretação"),
]
for i, (color, label) in enumerate(legend_items):
    px = 0.55 + i * 2.0
    rect = FancyBboxPatch((px, 3.85), 0.38, 0.28,
                          boxstyle="round,pad=0.03",
                          linewidth=1, edgecolor=EDGE, facecolor=color, zorder=3)
    ax.add_patch(rect)
    ax.text(px + 0.46, 3.99, label, fontsize=7.5, va='center', color=TEXT)

ax.axhline(3.75, color="#CCCCCC", lw=0.8, xmin=0.02, xmax=0.98)

plt.tight_layout(pad=0.4)
plt.savefig("bila_flowchart.png", dpi=180, bbox_inches='tight',
            facecolor='white', edgecolor='none')
print("Fluxograma salvo em bila_flowchart.png")
