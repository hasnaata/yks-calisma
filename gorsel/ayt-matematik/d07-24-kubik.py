import sys; sys.path.insert(0, "tools")
from cizim import *

# Deneme 7, Soru 24: f(x) = x^3 - 3x + 2; yerel maksimum (-1, 4), x eksenine x = 1'de teğet.
fig, ax = sekil(5.5, 4.4)
eksenler(ax, x=(-3, 3), y=(-2.5, 6), izgara=False)
ax.set_xticks([]); ax.set_yticks([])
x = np.linspace(-2.45, 2.15, 300)
ax.plot(x, x**3 - 3*x + 2, color=MAVI)
ax.plot([-1, -1], [0, 4], color=SOLUK, lw=1.1, ls="--"); ax.plot([-1, 0], [4, 4], color=SOLUK, lw=1.1, ls="--")
nokta(ax, -1, 4, renk=KIRMIZI); nokta(ax, 1, 0, renk=KIRMIZI)
ax.text(-1, -0.25, "−1", ha="center", va="top"); ax.text(0.12, 4, "4", ha="left", va="center")
ax.text(1, -0.25, "1", ha="center", va="top")
ax.text(-0.85, 4.35, "(−1, 4)", color=KIRMIZI, ha="right", va="bottom", fontsize=12)
ax.text(0.5, 4.9, "y = f(x)", color=MAVI)
ax.text(-0.12, -0.25, "O", ha="right", va="top", color=SOLUK, fontsize=11)
kaydet(fig, __file__)
