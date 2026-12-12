import sys; sys.path.insert(0, "tools")
from cizim import *

# Deneme 1, Soru 9: f(x) = −x²/2 + x + 4; kökler −2 ve 4, y eksenini 4'te keser.
fig, ax = sekil(5.4, 4.4)
eksenler(ax, x=(-3.6, 5.8), y=(-3.6, 5.8), izgara=False); ax.set_aspect("equal")
ax.set_xticks([]); ax.set_yticks([])
xs = np.linspace(-2.9, 4.9, 300); ax.plot(xs, -xs**2 / 2 + xs + 4, color=MAVI)
kutu = dict(facecolor="white", edgecolor="none", pad=1.0, alpha=0.9)
nokta(ax, -2, 0); nokta(ax, 4, 0); nokta(ax, 0, 4)
ax.text(-2.25, -0.25, "−2", ha="right", va="top", fontsize=13, bbox=kutu)
ax.text(4.25, -0.25, "4", ha="left", va="top", fontsize=13, bbox=kutu)
ax.text(-0.2, 4.2, "4", ha="right", va="bottom", fontsize=13, bbox=kutu)
ax.text(-0.25, -0.3, "O", ha="right", va="top", fontsize=12)
ax.text(4.6, 2.2, "y = f(x)", color=MAVI, fontsize=13, ha="center", bbox=kutu)
kaydet(fig, __file__)
