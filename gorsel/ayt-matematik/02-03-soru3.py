import sys; sys.path.insert(0, "tools")
from cizim import *

# f(x) = −(x + 2)² − 1: kollar aşağı, tepe solda ve x ekseninin altında, f(0) = −5 < 0, kök yok
fig, ax = sekil(4.8, 4.2)
eksenler(ax, x=(-5, 2.5), y=(-8, 2), izgara=False)
ax.set_xticks([]); ax.set_yticks([])
xs = np.linspace(-4.6, 0.6, 200); ax.plot(xs, -(xs + 2)**2 - 1, color=MAVI)
ax.text(0.12, -0.75, "O", color=SOLUK, fontsize=12)
ax.text(-4.9, -1.2, "y = f(x)", color=MAVI, fontsize=13)
kaydet(fig, __file__)
