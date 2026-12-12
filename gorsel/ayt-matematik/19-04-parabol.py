import sys; sys.path.insert(0, "tools")
from cizim import *

# f(x) = x² − 6x + 5: kökler 1 ve 5, tepe T(3, −4), y eksenini 5'te keser.
fig, ax = sekil(5.4, 4.2)
eksenler(ax, x=(-1.0, 7.0), y=(-5.4, 7.4))
ax.set_xticks([1, 2, 3, 4, 5, 6]); ax.set_xticklabels(["1", "", "3", "", "5", ""])
ax.set_yticks([-4, -2, 2, 4, 6]); ax.set_yticklabels(["−4", "", "", "", ""])
xs = np.linspace(-0.25, 6.25, 300)
ax.plot(xs, xs**2 - 6*xs + 5, color=MAVI)
ax.plot([3, 3], [-0.9, -4], ":", color=SOLUK, lw=1.2); ax.plot([0, 3], [-4, -4], ":", color=SOLUK, lw=1.2)
nokta(ax, 3, -4, renk=KIRMIZI); nokta(ax, 0, 5, renk=YAZI)
kutu = dict(facecolor="white", edgecolor="none", pad=1.2, alpha=0.9)
ax.text(3.3, -4.6, "T(3, −4)  en küçük değer", color=KIRMIZI, fontsize=12, bbox=kutu)
ax.text(0.2, 5.4, "5", fontsize=12, bbox=kutu)
ax.text(5.6, 6.3, "f", color=MAVI, fontsize=14)
ax.text(3.15, 3.0, "x = 3\nsimetri ekseni", color=SOLUK, fontsize=11, bbox=kutu)
ax.plot([3, 3], [0.9, 7], "--", color=SOLUK, lw=1)
kaydet(fig, __file__)
