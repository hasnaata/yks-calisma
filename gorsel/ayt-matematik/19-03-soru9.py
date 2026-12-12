import sys; sys.path.insert(0, "tools")
from cizim import *

# f(x) = (x + 1)(x − 2)²: −1'de keser, 2'de teğet; yerel maks (0, 4), yerel min (2, 0).
fig, ax = sekil(5.4, 4.2)
eksenler(ax, x=(-2.2, 3.8), y=(-2.6, 5.6))
ax.set_xticks([-1, 1, 2, 3]); ax.set_xticklabels(["", "", "2", ""])
ax.set_yticks([1, 2, 3, 4, 5]); ax.set_yticklabels(["", "", "", "", ""])
xs = np.linspace(-1.35, 3.35, 300)
ax.plot(xs, (xs + 1)*(xs - 2)**2, color=MAVI)
nokta(ax, -1, 0, renk=YAZI); nokta(ax, 2, 0, renk=YAZI); nokta(ax, 0, 4, renk=YAZI)
kutu = dict(facecolor="white", edgecolor="none", pad=1.2, alpha=0.9)
ax.text(-1.15, 0.35, "−1", fontsize=13, ha="right", bbox=kutu)
ax.text(0.15, 4.25, "4", fontsize=13, bbox=kutu)
ax.text(2.6, 4.5, "f", color=MAVI, fontsize=14)
kaydet(fig, __file__)
