import sys; sys.path.insert(0, "tools")
from cizim import *

# Deneme 10, Soru 6: f(x) = (x + 2)(x − 3); kökler −2 ve 3, y eksenini −6'da keser.
fig, ax = sekil(5.2, 4.8)
eksenler(ax, x=(-4.2, 5.4), y=(-7.2, 4.6), izgara=False)
ax.set_xticks([]); ax.set_yticks([])
xs = np.linspace(-3.4, 4.4, 300); ax.plot(xs, (xs + 2) * (xs - 3), color=MAVI)
kutu = dict(facecolor="white", edgecolor="none", pad=1.0, alpha=0.9)
nokta(ax, -2, 0); nokta(ax, 3, 0); nokta(ax, 0, -6)
ax.text(-2.2, 0.3, "−2", ha="right", va="bottom", fontsize=13, bbox=kutu)
ax.text(3.2, 0.3, "3", ha="left", va="bottom", fontsize=13, bbox=kutu)
ax.text(-0.25, -6.0, "−6", ha="right", va="center", fontsize=13, bbox=kutu)
ax.text(-0.25, -0.3, "O", ha="right", va="top", fontsize=12)
ax.text(4.3, 3.2, "y = f(x)", color=MAVI, fontsize=13, ha="right", bbox=kutu)
kaydet(fig, __file__)
