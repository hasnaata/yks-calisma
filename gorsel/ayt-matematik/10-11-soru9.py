import sys; sys.path.insert(0, "tools")
from cizim import *

# f(x) = a·arctan x + b grafiği; yatay asimptotlar y = 2π ve y = −π (a = 3, b = π/2).
fig, ax = sekil(5.8, 4.2)
eksenler(ax, x=(-8.5, 8.8), y=(-4.4, 7.4), izgara=False)
v = np.linspace(-8.2, 8.2, 500)
ax.plot(v, 3 * np.arctan(v) + np.pi / 2, color=MAVI, lw=2.6)
ax.plot([-8.2, 8.2], [2 * np.pi, 2 * np.pi], color=KIRMIZI, lw=1.3, ls="--")
ax.plot([-8.2, 8.2], [-np.pi, -np.pi], color=KIRMIZI, lw=1.3, ls="--")
ax.text(8.2, 2 * np.pi + 0.25, "y = 2π", color=KIRMIZI, ha="right", va="bottom", fontsize=12)
ax.text(-8.2, -np.pi - 0.25, "y = −π", color=KIRMIZI, ha="left", va="top", fontsize=12)
ax.text(-7.8, 2.2, "y = f(x)", color=MAVI, fontsize=12)
ax.set_xticks([]); ax.set_yticks([])
kaydet(fig, __file__)
