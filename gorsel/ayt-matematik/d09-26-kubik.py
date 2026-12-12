import sys; sys.path.insert(0, "tools")
from cizim import *

# Deneme 9, Soru 26: f(x) = (x^3 - 3x^2 - 9x + 5)/4; yerel maks x=-1 (2,5), yerel min x=3 (-5,5), f(0)=1,25.
fig, ax = sekil(5.4, 4.6)
eksenler(ax, x=(-3.2, 5.6), y=(-7, 4.5), izgara=False)
ax.set_xticks([]); ax.set_yticks([])
x = np.linspace(-2.6, 5.15, 400)
f = lambda x: (x**3 - 3 * x**2 - 9 * x + 5) / 4
ax.plot(x, f(x), color=MAVI)
ax.plot([-1, -1], [0, f(-1)], ls="--", color=SOLUK, lw=1)
ax.plot([3, 3], [0, f(3)], ls="--", color=SOLUK, lw=1)
ax.text(-1, -0.35, "−1", ha="center", va="top")
ax.text(3.15, 0.3, "3", ha="left", va="bottom")
ax.text(0.15, -0.35, "O", ha="left", va="top", color=SOLUK)
ax.text(4.6, 3.6, "y = f(x)", color=MAVI, fontsize=12, ha="right")
kaydet(fig, __file__)
