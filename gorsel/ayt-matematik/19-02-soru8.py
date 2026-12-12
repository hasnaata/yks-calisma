import sys; sys.path.insert(0, "tools")
from cizim import *

# f'(x) = −(x + 3) x² (x − 2)(x − 5) / (10 (1 + 0,06 (x − 1)⁴)). Kökler −3, 0 (çift katlı, değme), 2, 5.
g = lambda t: -(t + 3) * t**2 * (t - 2) * (t - 5) / (10 * (1 + 0.06 * (t - 1)**4))
fig, ax = sekil(6.0, 4.2)
eksenler(ax, x=(-4.6, 6.6), y=(-4.2, 6.6), izgara=False)
ax.set_xticks([]); ax.set_yticks([])
xs = np.linspace(-4.1, 6.1, 400); ax.plot(xs, g(xs), color=SARI)
for x0 in (-3, 0, 2, 5): ax.plot([x0, x0], [-0.15, 0.15], color=SOLUK, lw=1.2)
ax.text(-3.15, -0.3, "−3", ha="right", va="top", fontsize=12)
ax.text(-0.15, 0.3, "O", ha="right", va="bottom", fontsize=12)
ax.text(1.85, -0.3, "2", ha="right", va="top", fontsize=12)
ax.text(5.15, 0.3, "5", ha="left", va="bottom", fontsize=12)
ax.text(3.6, 6.0, "y = f′(x)", color=SARI, fontsize=13)
kaydet(fig, __file__)
