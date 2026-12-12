import sys; sys.path.insert(0, "tools")
from cizim import *

# Deneme 1, Soru 34: r = 10; |AB| = 16 (merkeze uzaklık 6, üstte); d doğrusu AB'ye paralel, T'de teğet (altta).
fig, ax = sekil(4.8, 4.8); ax.set_aspect("equal"); ax.axis("off")
ax.add_patch(patches.Circle((0, 0), 10, fill=False, color=YAZI, lw=2))
A = (-8, 6); Bp = (8, 6); T = (0, -10)
ax.plot([A[0], Bp[0]], [A[1], Bp[1]], color=MAVI)
ax.plot([-11.5, 11.5], [-10, -10], color=YESIL)
for P in (A, Bp, T, (0, 0)): nokta(ax, *P)
ax.text(-0.6, 0.3, "O", ha="right", va="bottom")
ax.text(A[0] - 0.6, A[1] + 0.2, "A", ha="right", va="bottom"); ax.text(Bp[0] + 0.6, Bp[1] + 0.2, "B", ha="left", va="bottom")
ax.text(-0.6, -10.4, "T", ha="right", va="top"); ax.text(11.3, -10.4, "d", ha="right", va="top", color=YESIL)
ax.text(0, 6.6, "16", ha="center", va="bottom", color=MAVI)
ax.plot([0, 0], [0, -10], color=SOLUK, lw=1.4); ax.text(0.5, -5, "10", ha="left", va="center", color=SOLUK)
ax.plot([0, 0.7, 0.7], [-9.3, -9.3, -10], color=SOLUK, lw=1)
ax.set_xlim(-12, 12); ax.set_ylim(-12, 11.5)
kaydet(fig, __file__)
