import sys; sys.path.insert(0, "tools")
from cizim import *

# f(x) = 3(x + 3)(x − 1): kökler −3 ve 1, y eksenini −9'da keser
fig, ax = sekil(4.8, 4.4)
eksenler(ax, x=(-4.8, 2.6), y=(-14, 9), izgara=False)
ax.set_xticks([]); ax.set_yticks([])
xs = np.linspace(-4.0, 2.0, 200); ax.plot(xs, 3 * (xs + 3) * (xs - 1), color=MAVI)
kutu = dict(facecolor="white", edgecolor="none", pad=1.2, alpha=0.9)
nokta(ax, -3, 0, renk=YAZI); nokta(ax, 1, 0, renk=YAZI); nokta(ax, 0, -9, renk=YAZI)
ax.text(-3.25, -0.5, "−3", fontsize=12, ha="right", va="top", bbox=kutu)
ax.text(1.25, -0.5, "1", fontsize=12, va="top", bbox=kutu)
ax.text(0.2, -9.4, "−9", fontsize=12, va="top", bbox=kutu)
ax.text(-0.35, 0.5, "O", color=SOLUK, fontsize=12)
ax.text(-1.7, 5.0, "y = f(x)", color=MAVI, fontsize=13, ha="center", bbox=kutu)
kaydet(fig, __file__)
