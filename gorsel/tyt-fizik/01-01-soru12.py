import sys; sys.path.insert(0, "tools")
from cizim import *

# Alıştırma 12: K = (2, 1), L = (2, 1), M = (−4, −2) = −2K, N = (1, 2); |N| = |K| = √5.
V = [((1, 4), (3, 5), "K", MAVI, (1.7, 4.75)), ((5, 1), (7, 2), "L", YESIL, (5.7, 1.75)),
     ((9, 5), (5, 3), "M", KIRMIZI, (6.6, 4.4)), ((1, 0), (2, 2), "N", SARI, (1.25, 1.2))]
fig, ax = sekil(5, 3.2)
ax.set_aspect("equal")
for x in range(0, 11): ax.plot([x, x], [0, 6], color=CIZGI, lw=0.7, zorder=0)
for y in range(0, 7): ax.plot([0, 10], [y, y], color=CIZGI, lw=0.7, zorder=0)
for (p, q, ad, renk, (tx, ty)) in V:
    ax.annotate("", xy=q, xytext=p, arrowprops=dict(arrowstyle="-|>", color=renk, lw=2.4, mutation_scale=18))
    ax.text(tx, ty, ad, color=renk, fontsize=15, ha="center", va="center")
ax.set_xlim(-0.2, 10.2); ax.set_ylim(-0.2, 6.2); ax.axis("off")
kaydet(fig, __file__)
