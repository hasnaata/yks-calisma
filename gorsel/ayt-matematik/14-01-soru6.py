import sys; sys.path.insert(0, "tools")
from cizim import *

# f(x) = log_3(x + 2): asimptot x = −2, (7, 2) noktası işaretli.
fig, ax = sekil(5.6, 3.6)
eksenler(ax, x=(-3.2, 8.8), y=(-3.0, 3.2))
ax.set_xticks([7]); ax.set_xticklabels(["7"]); ax.set_yticks([2]); ax.set_yticklabels(["2"])
xs = np.linspace(-2 + 3 ** -3.0, 8.6, 400); ax.plot(xs, np.log(xs + 2) / np.log(3), color=MAVI)
ax.axvline(-2, color=KIRMIZI, ls="--", lw=1.3)
nokta(ax, 7, 2, renk=MAVI)
ax.plot([7, 7], [0, 2], ":", color=SOLUK, lw=1.2); ax.plot([0, 7], [2, 2], ":", color=SOLUK, lw=1.2)
kutu = dict(facecolor="white", edgecolor="none", pad=1.2, alpha=0.9)
ax.text(4.2, 2.65, "y = f(x)", color=MAVI, fontsize=12, bbox=kutu)
ax.text(-1.85, -2.7, "x = −2", color=KIRMIZI, fontsize=12, bbox=kutu)
kaydet(fig, __file__)
