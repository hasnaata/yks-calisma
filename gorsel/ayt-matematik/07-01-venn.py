import sys; sys.path.insert(0, "tools")
from cizim import *

# P(A) = 0,5, P(B) = 0,4, P(A ∩ B) = 0,2. Bölgeler: yalnız A 0,3; A ∩ B 0,2; yalnız B 0,2; dışarı 0,3.
fig, ax = sekil(5.6, 3.6)
ax.set_xlim(0, 10); ax.set_ylim(0, 6.4); ax.set_aspect("equal"); ax.axis("off")
ax.add_patch(patches.Rectangle((0.2, 0.2), 9.6, 6.0, fill=False, edgecolor=SOLUK, lw=1.4))
ax.text(0.5, 5.75, "E", fontsize=14, color=SOLUK, va="center")
ax.add_patch(patches.Circle((3.9, 3.1), 2.2, facecolor="none", edgecolor=MAVI, lw=2))
ax.add_patch(patches.Circle((6.1, 3.1), 2.2, facecolor=SARI_ACIK, edgecolor=SARI, lw=2.4, alpha=0.9, zorder=1))
ax.add_patch(patches.Circle((3.9, 3.1), 2.2, facecolor="none", edgecolor=MAVI, lw=2, zorder=2))
ax.text(2.3, 5.55, "A", fontsize=15, color=MAVI, fontweight="bold", ha="center")
ax.text(7.7, 5.55, "B", fontsize=15, color=SARI, fontweight="bold", ha="center")
ax.text(2.9, 3.1, "0,3", fontsize=14, ha="center", va="center")
ax.text(5.0, 3.1, "0,2", fontsize=14, ha="center", va="center", color=YESIL, fontweight="bold")
ax.text(7.1, 3.1, "0,2", fontsize=14, ha="center", va="center")
ax.text(9.1, 0.75, "0,3", fontsize=14, ha="center", va="center", color=SOLUK)
kaydet(fig, __file__)
