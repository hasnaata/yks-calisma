import sys; sys.path.insert(0, "tools")
from cizim import *

fig, ax = sekil(6, 2.6)
ax.set_xlim(0, 10); ax.set_ylim(0, 4); ax.axis("off")

# üç bölge
ax.add_patch(patches.FancyBboxPatch((0.2, 1.6), 3.0, 0.8, boxstyle="round,pad=0.02", facecolor=KIRMIZI_ACIK, edgecolor=KIRMIZI, lw=1.6))
ax.add_patch(patches.FancyBboxPatch((3.5, 1.6), 3.0, 0.8, boxstyle="round,pad=0.02", facecolor=YESIL_ACIK, edgecolor=YESIL, lw=1.6))
ax.add_patch(patches.FancyBboxPatch((6.8, 1.6), 3.0, 0.8, boxstyle="round,pad=0.02", facecolor=KIRMIZI_ACIK, edgecolor=KIRMIZI, lw=1.6))

ax.text(1.7, 2.0, "Azını almak", ha="center", va="center", fontsize=10.5, color=KIRMIZI, fontweight="bold")
ax.text(5.0, 2.0, "Hakkını almak", ha="center", va="center", fontsize=10.5, color=YESIL, fontweight="bold")
ax.text(8.3, 2.0, "Fazlasını almak", ha="center", va="center", fontsize=10.5, color=KIRMIZI, fontweight="bold")

ax.text(1.7, 1.15, "haksızlığa uğramak", ha="center", va="center", fontsize=11, color=YAZI)
ax.text(5.0, 1.15, "hak = orta", ha="center", va="center", fontsize=11, color=YAZI)
ax.text(8.3, 1.15, "hak yemek", ha="center", va="center", fontsize=11, color=YAZI)

ax.annotate("", xy=(4.95, 2.45), xytext=(4.95, 3.35), arrowprops=dict(arrowstyle="-|>", color=YESIL, lw=2, mutation_scale=16))
ax.text(5.0, 3.6, "Adalet: hakkı gözetme erdemi", ha="center", va="center", fontsize=10.5, color=YESIL, fontweight="bold")

ax.annotate("", xy=(0.2, 0.45), xytext=(9.8, 0.45), arrowprops=dict(arrowstyle="<->", color=SOLUK, lw=1.4))
ax.text(0.2, 0.1, "az", ha="left", va="center", fontsize=11, color=SOLUK)
ax.text(9.8, 0.1, "çok", ha="right", va="center", fontsize=11, color=SOLUK)

kaydet(fig, __file__)
