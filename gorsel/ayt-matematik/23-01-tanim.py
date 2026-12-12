import sys; sys.path.insert(0, "tools")
from cizim import *

# Merkez M(a, b) = (3, 2), yarıçap 2,5; P(x, y) çember üzerinde (5, 3,5). Dik üçgenin kenarları x − a ve y − b.
fig, ax = sekil(5.0, 4.4)
eksenler(ax, x=(-0.6, 6.8), y=(-0.6, 5.4), izgara=False)
ax.set_aspect("equal")
ax.set_xticks([3, 5]); ax.set_xticklabels(["a", "x"])
ax.set_yticks([2, 3.5]); ax.set_yticklabels(["b", "y"])
kutu = dict(facecolor="white", edgecolor="none", pad=1.2, alpha=0.9)
M = (3, 2); P = (5, 3.5); r = 2.5
ax.add_patch(patches.Circle(M, r, fill=True, facecolor=MAVI_ACIK, edgecolor=MAVI, lw=2.2))
ax.plot([0, 3], [2, 2], ":", color=SOLUK, lw=1.2); ax.plot([3, 3], [0, 2], ":", color=SOLUK, lw=1.2)
ax.plot([0, 5], [3.5, 3.5], ":", color=SOLUK, lw=1.2); ax.plot([5, 5], [0, 3.5], ":", color=SOLUK, lw=1.2)
ax.plot([3, 5], [2, 2], "--", color=SARI, lw=1.8); ax.plot([5, 5], [2, 3.5], "--", color=SARI, lw=1.8)
ax.plot([3, 5], [2, 3.5], color=KIRMIZI, lw=2.2)
nokta(ax, *M, renk=KIRMIZI); nokta(ax, *P, renk=KIRMIZI)
ax.text(2.85, 1.65, "M(a, b)", color=KIRMIZI, fontsize=12, ha="right", va="top", bbox=kutu)
ax.text(5.2, 3.7, "P(x, y)", color=KIRMIZI, fontsize=12, ha="left", bbox=kutu)
ax.text(3.85, 2.95, "r", color=KIRMIZI, fontsize=13, ha="right", bbox=kutu)
ax.text(4.0, 1.75, "x − a", color=SARI, fontsize=12, ha="center", va="top", bbox=kutu)
ax.text(5.15, 2.75, "y − b", color=SARI, fontsize=12, ha="left", va="center", bbox=kutu)
kaydet(fig, __file__)
