import sys; sys.path.insert(0, "tools")
from cizim import *

# Deneme 7, Soru 35: A dik açılı üçgen (dik kenarlar 6 ve 8), iç teğet r = 2, çevrel R = 5.
A = np.array([0.0, 0.0]); B = np.array([8.0, 0.0]); C = np.array([0.0, 6.0])
I = np.array([2.0, 2.0]); M = (B + C)/2
fig, ax = sekil(4.8, 4.6)
ax.set_aspect("equal"); ax.axis("off")
ax.add_patch(patches.Circle(M, 5, fill=False, color=MAVI, lw=1.8))
ax.add_patch(patches.Circle(I, 2, fill=False, color=YESIL, lw=1.8))
ax.plot(*zip(A, B, C, A), color=YAZI)
ax.plot(*zip(A + (0.5, 0), A + (0.5, 0.5), A + (0, 0.5)), color=SOLUK, lw=1.2)
ax.plot(*zip(I, I - (0, 2)), color=YESIL, lw=1.4, ls="--"); ax.text(2.15, 1.0, "r = 2", color=YESIL, ha="left", va="center", fontsize=12)
ax.plot(*zip(M, M + (0, 5)), color=MAVI, lw=1.4, ls="--"); ax.text(4.2, 5.6, "R = 5", color=MAVI, ha="left", va="center", fontsize=12)
for X in (A, B, C): nokta(ax, *X)
nokta(ax, *I, renk=YESIL); nokta(ax, *M, renk=MAVI)
ax.text(-0.3, -0.2, "A", ha="right", va="top"); ax.text(8.3, -0.2, "B", ha="left", va="top"); ax.text(-0.3, 6.2, "C", ha="right", va="bottom")
ax.set_xlim(-2, 10); ax.set_ylim(-2.4, 8.4)
kaydet(fig, __file__)
