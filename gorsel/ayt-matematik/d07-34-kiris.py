import sys; sys.path.insert(0, "tools")
from cizim import *

# Deneme 7, Soru 34: r = 10; aynı taraftaki paralel kirişler: |AB| = 16 (merkeze 6), |CD| = 12 (merkeze 8); aralarında 2.
fig, ax = sekil(4.6, 4.6)
ax.set_aspect("equal"); ax.axis("off")
ax.add_patch(patches.Circle((0, 0), 10, fill=False, color=YAZI, lw=2))
A, B = np.array([-8.0, 6.0]), np.array([8.0, 6.0]); C, D = np.array([-6.0, 8.0]), np.array([6.0, 8.0])
ax.plot(*zip(A, B), color=MAVI); ax.plot(*zip(C, D), color=YESIL)
nokta(ax, 0, 0)
for X in (A, B, C, D): nokta(ax, *X)
ax.text(0.3, -0.3, "O", ha="left", va="top")
ax.text(-8.4, 5.8, "A", ha="right", va="top"); ax.text(8.4, 5.8, "B", ha="left", va="top")
ax.text(-6.3, 8.3, "C", ha="right", va="bottom"); ax.text(6.3, 8.3, "D", ha="left", va="bottom")
ax.text(-3.0, 5.6, "16", color=MAVI, ha="center", va="top"); ax.text(-3.0, 8.3, "12", color=YESIL, ha="center", va="bottom")
ax.plot([2.5, 2.5], [6, 8], color=KIRMIZI, lw=1.5, ls="--"); ax.text(2.8, 7, "2", color=KIRMIZI, ha="left", va="center")
ax.set_xlim(-11, 11); ax.set_ylim(-11, 11)
kaydet(fig, __file__)
