import sys; sys.path.insert(0, "tools")
from cizim import *

# AgNO3(suda) + NaCl(suda) -> AgCl(k) + NaNO3(suda), iyon düzeyinde
fig, ax = sekil(6.4, 3.9)
ax.set_aspect("equal"); ax.axis("off"); ax.set_xlim(0, 16.4); ax.set_ylim(-2.0, 6.1)

def beher(x0, w=4.2, h=4.8, su=3.9):
    ax.add_patch(patches.Rectangle((x0, 0), w, su, facecolor=MAVI_ACIK, edgecolor="none", zorder=1))
    ax.plot([x0, x0, x0 + w, x0 + w], [h, 0, 0, h], color=SOLUK, lw=2, zorder=3)

def iyon(x, y, ad, renk, acik):
    ax.add_patch(patches.Circle((x, y), 0.62, facecolor=acik, edgecolor=renk, lw=1.4, zorder=4))
    ax.text(x, y, ad, ha="center", va="center", fontsize=8, fontweight="bold", color=renk, zorder=5)

AG = (KIRMIZI, KIRMIZI_ACIK); NO3 = (SOLUK, "white"); NA = (SARI, SARI_ACIK); CL = (YESIL, YESIL_ACIK)
# Beher 1: AgNO3
beher(0.2)
for (x, y) in [(1.1, 3.0), (3.2, 1.1)]: iyon(x, y, "Ag⁺", *AG)
for (x, y) in [(2.9, 2.9), (1.2, 0.9)]: iyon(x, y, "NO₃⁻", *NO3)
ax.text(2.3, 5.4, "AgNO₃(suda)", ha="center", fontsize=11.5, fontweight="bold")
ax.text(5.05, 2.0, "+", ha="center", va="center", fontsize=18)
# Beher 2: NaCl
beher(5.9)
for (x, y) in [(6.8, 2.9), (8.9, 1.0)]: iyon(x, y, "Na⁺", *NA)
for (x, y) in [(8.7, 3.0), (6.9, 1.0)]: iyon(x, y, "Cl⁻", *CL)
ax.text(8.0, 5.4, "NaCl(suda)", ha="center", fontsize=11.5, fontweight="bold")
ax.annotate("", xy=(11.6, 2.0), xytext=(10.4, 2.0), arrowprops=dict(arrowstyle="-|>", color=YAZI, lw=1.8, mutation_scale=15))
# Beher 3: karışım
beher(11.9)
for (x, y) in [(12.7, 3.1), (15.3, 2.1)]: iyon(x, y, "Na⁺", *NA)
for (x, y) in [(14.6, 3.2), (13.6, 1.75)]: iyon(x, y, "NO₃⁻", *NO3)
# Çökelek: dibe AgCl katısı
for i, x in enumerate([12.9, 13.75, 14.6, 15.45]):
    ax.add_patch(patches.Rectangle((x - 0.42, 0.08), 0.84, 0.62, facecolor="#e9e7e1", edgecolor=YAZI, lw=1.2, zorder=4))
ax.text(14.0, 5.4, "Karışım", ha="center", fontsize=11.5, fontweight="bold")
ax.text(14.0, -0.65, "AgCl(k) çöker", ha="center", fontsize=11.5, color=YAZI, fontweight="bold")
ax.text(14.0, -1.45, "Na⁺ ve NO₃⁻ seyirci", ha="center", fontsize=11, color=SARI)
kaydet(fig, __file__)
