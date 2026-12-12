import sys; sys.path.insert(0, "tools")
from cizim import *

# x² + y² = 4 ve y = x² − 4 (kesişimler soruda gizli; yalnız grafikler çizilir).
fig, ax = sekil(4.6, 4.6)
eksenler(ax, x=(-3.4, 3.4), y=(-4.8, 3.2)); ax.set_aspect("equal")
ax.set_xticks(range(-3, 4)); ax.set_yticks(range(-4, 4))
ax.set_xticklabels([]); ax.set_yticklabels([])
u = np.linspace(0, 2 * np.pi, 300); ax.plot(2 * np.cos(u), 2 * np.sin(u), color=MAVI)
xs = np.linspace(-2.75, 2.75, 200); ax.plot(xs, xs**2 - 4, color=KIRMIZI)
ax.text(-3.3, -4.6, "x² + y² = 4", color=MAVI, fontsize=12)
ax.text(0.9, -4.6, "y = x² − 4", color=KIRMIZI, fontsize=12)
kaydet(fig, __file__)
