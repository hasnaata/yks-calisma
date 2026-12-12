import sys; sys.path.insert(0, "tools")
from cizim import *

# Dizi bir fonksiyondur: a_n = 2n + 1, ℤ⁺ → ℝ. 1→3, 2→5, 3→7, n→2n+1.
fig, ax = sekil(5.6, 4.2)
ax.axis("off"); ax.set_xlim(0, 10); ax.set_ylim(0, 8)
ax.add_patch(patches.Ellipse((2.2, 3.6), 2.6, 6.0, fill=True, facecolor=MAVI_ACIK, edgecolor=MAVI, lw=1.6))
ax.add_patch(patches.Ellipse((8.0, 3.6), 3.4, 6.0, fill=True, facecolor=YESIL_ACIK, edgecolor=YESIL, lw=1.6))
ax.text(2.2, 7.25, "ℤ⁺", ha="center", fontsize=15, color=MAVI)
ax.text(8.0, 7.25, "ℝ", ha="center", fontsize=15, color=YESIL)
sol = [("1", 5.6), ("2", 4.6), ("3", 3.6), ("n", 1.9)]
sag = [("$a_1 = 3$", 5.6), ("$a_2 = 5$", 4.6), ("$a_3 = 7$", 3.6), ("$a_n = 2n + 1$", 1.9)]
for (s, y), (t, _) in zip(sol, sag):
    ax.plot(2.4, y, "o", color=YAZI, ms=4); ax.text(2.0, y, s, ha="right", va="center", fontsize=14)
    ax.plot(6.75, y, "o", color=YAZI, ms=4); ax.text(6.95, y, t, ha="left", va="center", fontsize=13)
    ax.annotate("", xy=(6.65, y), xytext=(2.5, y), arrowprops=dict(arrowstyle="->", color=MAVI, lw=1.5))
for x in (2.3, 8.0):
    ax.text(x, 2.75, "⋮", ha="center", va="center", fontsize=14, color=SOLUK)
    ax.text(x, 1.05, "⋮", ha="center", va="center", fontsize=14, color=SOLUK)
ax.text(2.2, 0.1, "tanım kümesi", ha="center", fontsize=12, color=SOLUK)
ax.text(8.0, 0.1, "değer kümesi", ha="center", fontsize=12, color=SOLUK)
kaydet(fig, __file__)
