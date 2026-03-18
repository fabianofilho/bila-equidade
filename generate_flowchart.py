"""
Fluxograma BILA/BIANO — versão 2 (layout limpo)
"""

import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.patches import FancyBboxPatch
import matplotlib.patheffects as pe

# ── Paleta ────────────────────────────────────────────────────────────────────
C_INPUT   = "#D6EAF8"
C_PROC    = "#D5F5E3"
C_CALC    = "#FEF9E7"
C_FORM    = "#FDEBD0"
C_DEC     = "#F9EBEA"
C_OUT     = "#EBF5FB"
C_TIER    = "#F4ECF7"
C_FINAL   = "#E8DAEF"
EDGE      = "#555555"
TEXT      = "#1A1A1A"

W, H = 16, 26
fig, ax = plt.subplots(figsize=(W * 0.72, H * 0.72))
ax.set_xlim(0, W)
ax.set_ylim(0, H)
ax.axis('off')
fig.patch.set_facecolor('white')


# ── Helpers ───────────────────────────────────────────────────────────────────
def rbox(ax, cx, cy, w, h, title, sub=None, fc=C_PROC,
         fs=9.5, sfs=8, ec=EDGE, lw=1.5, r=0.22):
    patch = FancyBboxPatch(
        (cx - w/2, cy - h/2), w, h,
        boxstyle=f"round,pad=0.05,rounding_size={r}",
        linewidth=lw, edgecolor=ec, facecolor=fc, zorder=3
    )
    ax.add_patch(patch)
    ty = cy + (0.13 if sub else 0)
    ax.text(cx, ty, title, ha='center', va='center',
            fontsize=fs, fontweight='bold', color=TEXT, zorder=4,
            wrap=False)
    if sub:
        ax.text(cx, cy - 0.25, sub, ha='center', va='center',
                fontsize=sfs, color="#555555", style='italic', zorder=4)


def diam(ax, cx, cy, w, h, label, fc=C_DEC, fs=9):
    pts = [(cx, cy+h/2), (cx+w/2, cy), (cx, cy-h/2), (cx-w/2, cy)]
    ax.add_patch(plt.Polygon(pts, closed=True, lw=1.5,
                             edgecolor=EDGE, facecolor=fc, zorder=3))
    ax.text(cx, cy, label, ha='center', va='center',
            fontsize=fs, fontweight='bold', color=TEXT, zorder=4)


def arr(ax, x1, y1, x2, y2, color=EDGE, lbl=None, lbl_dx=0.12, lbl_dy=0,
        rad=None):
    cs = f"arc3,rad={rad}" if rad else "arc3,rad=0"
    ax.annotate("", xy=(x2, y2), xytext=(x1, y1),
                arrowprops=dict(arrowstyle="-|>", color=color, lw=1.5,
                                mutation_scale=14,
                                connectionstyle=cs), zorder=2)
    if lbl:
        mx = (x1+x2)/2 + lbl_dx
        my = (y1+y2)/2 + lbl_dy
        ax.text(mx, my, lbl, fontsize=8.5, color=color,
                ha='left', va='center', style='italic', zorder=5)


def hline(ax, y, x1, x2, color=EDGE, lw=1.5):
    ax.plot([x1, x2], [y, y], color=color, lw=lw, zorder=2)


def vline(ax, x, y1, y2, color=EDGE, lw=1.5):
    ax.plot([x, x], [y1, y2], color=color, lw=lw, zorder=2)


# ─────────────────────────────────────────────────────────────────────────────
# TÍTULO
# ─────────────────────────────────────────────────────────────────────────────
ax.text(8, 25.5, "BILA / BIANO — Fluxo de Cálculo", ha='center', va='center',
        fontsize=15, fontweight='bold', color="#1A5276")
ax.text(8, 25.0, "Benefit Intersectional Adjusted Net Optimization",
        ha='center', va='center', fontsize=10, color="#666666", style='italic')

# ─────────────────────────────────────────────────────────────────────────────
# ENTRADAS  (y=24.0)
# ─────────────────────────────────────────────────────────────────────────────
ax.text(8, 24.5, "ENTRADAS", ha='center', va='center',
        fontsize=8.5, color="#999999", fontweight='bold')

# 4 inputs na mesma linha
rbox(ax,  2.4, 23.9, 3.8, 0.72,
     "y_true  /  y_pred_proba", "Rótulos reais + probabilidades preditas",
     C_INPUT, fs=9)
rbox(ax,  6.6, 23.9, 2.4, 0.72,
     "threshold", "Padrão: 0.5",
     C_INPUT, fs=9)
rbox(ax, 10.0, 23.9, 2.8, 0.72,
     "cost_benefit_ratio", "Custo(FP) / Benefício(TP)",
     C_INPUT, fs=9)
rbox(ax, 13.6, 23.9, 2.8, 0.72,
     "sensitive_features_df", "Atributos demográficos",
     C_INPUT, fs=9)

# Setas dos inputs → Estratificação (y=22.8)
arr(ax,  2.4, 23.54,  2.4, 23.2)
arr(ax,  6.6, 23.54,  6.6, 23.2)
arr(ax, 10.0, 23.54, 10.0, 23.2)
arr(ax, 13.6, 23.54, 13.6, 23.2)

# Linhas horizontais convergindo para o centro
hline(ax, 23.2, 2.4, 13.6)
arr(ax, 8.0, 23.2, 8.0, 22.92)

# ─────────────────────────────────────────────────────────────────────────────
# ESTRATIFICAÇÃO
# ─────────────────────────────────────────────────────────────────────────────
rbox(ax, 8.0, 22.6, 10.0, 0.62,
     "Estratificação Interseccional",
     "Combinação de todos os atributos sensíveis  →  subgrupos únicos",
     C_PROC, fs=10.5)

arr(ax, 8.0, 22.29, 8.0, 21.82)

# ─────────────────────────────────────────────────────────────────────────────
# SUBGRUPOS
# ─────────────────────────────────────────────────────────────────────────────
rbox(ax, 8.0, 21.5, 10.0, 0.62,
     "Subgrupos Interseccionais  (g₁, g₂, …, gₙ)",
     "Ex: Jovem×Normal, Jovem×Alto, Sênior×Normal, Sênior×Alto",
     C_PROC, fs=10)

arr(ax, 8.0, 21.19, 8.0, 20.72)

# ─────────────────────────────────────────────────────────────────────────────
# POR SUBGRUPO → NB
# ─────────────────────────────────────────────────────────────────────────────
rbox(ax, 8.0, 20.4, 10.0, 0.62,
     "Para cada subgrupo gᵢ  →  calcular Net Benefit (NBᵢ)",
     "Aplicar threshold  →  obter TP, FP, TN, FN do subgrupo",
     C_CALC, fs=10)

arr(ax, 8.0, 20.09, 8.0, 19.62)

# ─────────────────────────────────────────────────────────────────────────────
# FÓRMULA NB
# ─────────────────────────────────────────────────────────────────────────────
rbox(ax, 8.0, 19.3, 10.4, 0.62,
     "NB(gᵢ) = (TP / N)  −  (FP / N) × cost_benefit_ratio",
     "N = tamanho do subgrupo   |   CBR = custo do FP relativo ao TP",
     C_FORM, fs=10.5)

arr(ax, 8.0, 18.99, 8.0, 18.52)

# ─────────────────────────────────────────────────────────────────────────────
# COLETAR TODOS OS NBi
# ─────────────────────────────────────────────────────────────────────────────
rbox(ax, 8.0, 18.2, 10.0, 0.62,
     "Coletar todos os NBᵢ  →  vetor de net benefits",
     "Remover NaN   |   calcular min, max, média, range",
     C_CALC, fs=10)

arr(ax, 8.0, 17.89, 8.0, 17.3)

# ─────────────────────────────────────────────────────────────────────────────
# DECISÃO
# ─────────────────────────────────────────────────────────────────────────────
diam(ax, 8.0, 16.9, 5.8, 0.82,
     "Subgrupo único ou\ntodos NBᵢ iguais?")

# ── Branch SIM (direita) ─────────────────────────────────────────────────────
arr(ax, 10.9, 16.9, 11.9, 16.9, lbl="Sim", lbl_dx=0.08)

rbox(ax, 12.9, 16.9, 2.0, 0.68,
     "NBₘᵢₙ ≥ 0 ?",
     fc=C_DEC, fs=9)

# Sim → Score 1.0  (desce direto)
arr(ax, 12.9, 16.56, 12.9, 15.95, color="#1A7A4A")
ax.text(13.06, 16.28, "Sim → 1.0", fontsize=8, color="#1A7A4A",
        style='italic', va='center')

# Não → Score 0.0  (vai para a direita e desce)
arr(ax, 13.9, 16.9, 14.5, 16.9, color="#C0392B")
arr(ax, 14.5, 16.9, 14.5, 15.95, color="#C0392B")
ax.text(14.65, 16.5, "Não → 0.0", fontsize=8, color="#C0392B",
        style='italic', va='center')

rbox(ax, 13.7, 15.65, 2.2, 0.56,
     "Score direto\n(1.0  ou  0.0)", fc=C_OUT, fs=8.8)

# Score direto desce verticalmente até a linha de merge (y=13.72)
# depois vai horizontalmente até o lado direito do BIANO Score box (x=11.1)
vline(ax, 13.7, 15.37, 13.72)
hline(ax, 13.72, 11.1, 13.7)
arr(ax, 11.1, 13.72, 11.1, 13.4)   # aponta para o lado direito do box

# ── Branch NÃO (centro, desce) ───────────────────────────────────────────────
arr(ax, 8.0, 16.49, 8.0, 16.02, lbl="Não", lbl_dx=0.12)

# ─────────────────────────────────────────────────────────────────────────────
# NORMALIZAÇÃO
# ─────────────────────────────────────────────────────────────────────────────
rbox(ax, 8.0, 15.7, 10.4, 0.62,
     "Normalizar média e range para [0, 1]   (escala: 1 + CBR)",
     "norm_mean = (mean_NB + CBR) / (1+CBR)   |   norm_range = range_NB / (1+CBR)",
     C_FORM, fs=9.8)

arr(ax, 8.0, 15.39, 8.0, 14.92)

# ─────────────────────────────────────────────────────────────────────────────
# FÓRMULA BIANO
# ─────────────────────────────────────────────────────────────────────────────
rbox(ax, 8.0, 14.6, 10.0, 0.62,
     "BIANO = norm_mean  ×  (1 − norm_range)",
     "Alta média + baixa dispersão  →  score próximo de 1",
     C_FORM, fs=10.5)

arr(ax, 8.0, 14.29, 8.0, 13.72)

# ─────────────────────────────────────────────────────────────────────────────
# BIANO SCORE (merge aqui)
# ─────────────────────────────────────────────────────────────────────────────
rbox(ax, 8.0, 13.4, 6.2, 0.62,
     "BIANO Score ∈ [0, 1]   (clipped)",
     "Score final representando equidade interseccional do modelo",
     C_OUT, fs=10, lw=2.0)

# ─────────────────────────────────────────────────────────────────────────────
# SPLIT: Interpretação  +  Visualização
# ─────────────────────────────────────────────────────────────────────────────
arr(ax, 8.0, 13.09, 8.0, 12.62)
arr(ax, 8.0, 12.62, 4.2, 12.22)
arr(ax, 8.0, 12.62, 11.8, 12.22)

# ── Interpretação (esquerda) ──────────────────────────────────────────────────
rbox(ax, 4.2, 11.92, 5.8, 0.58,
     "Interpretação do Score",
     "Classificação em tiers de equidade",
     C_TIER, fs=10)

arr(ax, 4.2, 11.63, 4.2, 11.18)

tiers = [
    (4.2, 10.88, "≥ 0.90  —  EXCELENTE", "#1A7A4A", "#D5F5E3"),
    (4.2, 10.28, "≥ 0.80  —  BOM",        "#1A5276", "#D6EAF8"),
    (4.2,  9.68, "≥ 0.70  —  MODERADO",   "#7D6608", "#FEF9E7"),
    (4.2,  9.08, "< 0.70  —  CRÍTICO",    "#922B21", "#FADBD8"),
]
for i, (tx, ty, lbl, tc, tfc) in enumerate(tiers):
    patch = FancyBboxPatch((tx-2.6, ty-0.23), 5.2, 0.46,
                           boxstyle="round,pad=0.04,rounding_size=0.14",
                           lw=1.4, edgecolor=tc, facecolor=tfc, zorder=3)
    ax.add_patch(patch)
    ax.text(tx, ty, lbl, ha='center', va='center',
            fontsize=9.5, color=tc, fontweight='bold', zorder=4)
    if i < 3:
        arr(ax, tx, ty-0.23, tx, ty-0.38)

# ── Visualização (direita) ────────────────────────────────────────────────────
rbox(ax, 11.8, 11.92, 5.8, 0.58,
     "Visualização por Subgrupo",
     "Gráfico de barras: NBᵢ por grupo interseccional",
     C_OUT, fs=10)

arr(ax, 11.8, 11.63, 11.8, 11.12)

rbox(ax, 11.8, 10.8, 5.6, 0.62,
     "plot_biano_subgroups()",
     "Identifica subgrupos com menor benefício líquido",
     C_PROC, fs=10)

# ─────────────────────────────────────────────────────────────────────────────
# DECISÃO CLÍNICA
# ─────────────────────────────────────────────────────────────────────────────
arr(ax,  4.2,  8.85,  4.2,  8.35)
arr(ax, 11.8, 10.49, 11.8,  8.35)
hline(ax, 8.35, 4.2, 11.8)
arr(ax, 8.0, 8.35, 8.0, 8.05)

rbox(ax, 8.0, 7.72, 11.2, 0.62,
     "Decisão Clínica  /  Ajuste do Modelo",
     "Rebalancear subgrupos subatendidos   |   Recalibrar threshold   |   Coletar mais dados",
     C_FINAL, fs=10.5, lw=2.0)

# ─────────────────────────────────────────────────────────────────────────────
# LEGENDA
# ─────────────────────────────────────────────────────────────────────────────
ax.axhline(6.8, color="#CCCCCC", lw=0.8, xmin=0.02, xmax=0.98)

legend_items = [
    (C_INPUT, "Entradas"),
    (C_PROC,  "Processamento"),
    (C_CALC,  "Cálculo"),
    (C_FORM,  "Fórmula"),
    (C_DEC,   "Decisão"),
    (C_OUT,   "Saída"),
    (C_TIER,  "Interpretação"),
    (C_FINAL, "Ação"),
]
total = len(legend_items)
spacing = (W - 1.0) / total
for i, (fc, lbl) in enumerate(legend_items):
    px = 0.5 + i * spacing
    rect = FancyBboxPatch((px, 6.35), 0.42, 0.3,
                          boxstyle="round,pad=0.03",
                          lw=1, edgecolor=EDGE, facecolor=fc, zorder=3)
    ax.add_patch(rect)
    ax.text(px + 0.52, 6.5, lbl, fontsize=8, va='center', color=TEXT)

plt.tight_layout(pad=0.3)
plt.savefig("bila_flowchart.png", dpi=180, bbox_inches='tight',
            facecolor='white', edgecolor='none')
print("Fluxograma salvo em bila_flowchart.png")
