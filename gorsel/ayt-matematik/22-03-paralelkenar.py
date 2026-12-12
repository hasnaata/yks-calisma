import sys; sys.path.insert(0, "tools")
from cizim import *

# ABCD paralelkenar: A(1, 1), B(6, 2), C(8, 6), D(3, 5); köşegenlerin kesişimi K(4,5; 3,5).
fig, ax = sekil(5.6, 4.0)
eksenler(ax, x=(-0.6, 9.6), y=(-0.6, 6.8))
ax.set_aspect("equal"); ax.set_xticks([]); ax.set_yticks([])
kutu = dict(facecolor="white", edgecolor="none", pad=1.2, alpha=0.9)
P = [(1, 1), (6, 2), (8, 6), (3, 5)]
xs = [p[0] for p in P] + [1]; ys = [p[1] for p in P] + [1]
ax.fill(xs, ys, color=MAVI_ACIK); ax.plot(xs, ys, color=MAVI)
ax.plot([1, 8], [1, 6], "--", color=YESIL, lw=1.8); ax.plot([6, 3], [2, 5], "--", color=SARI, lw=1.8)
for p in P: nokta(ax, *p, renk=MAVI)
nokta(ax, 4.5, 3.5, renk=KIRMIZI)
ax.text(1.0, 0.45, "A(1, 1)", color=MAVI, fontsize=12, ha="center", va="top", bbox=kutu)
ax.text(6.2, 1.85, "B(6, 2)", color=MAVI, fontsize=12, ha="left", va="top", bbox=kutu)
ax.text(8.15, 6.2, "C(8, 6)", color=MAVI, fontsize=12, ha="left", bbox=kutu)
ax.text(2.8, 5.25, "D(3, 5)", color=MAVI, fontsize=12, ha="right", bbox=kutu)
ax.text(4.55, 3.95, "K", color=KIRMIZI, fontsize=13, ha="left", bbox=kutu)
kaydet(fig, __file__)
