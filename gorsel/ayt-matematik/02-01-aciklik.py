import sys; sys.path.insert(0, "tools")
from cizim import *

# y = 3x², y = x², y = (1/3)x² ve y = −x², y = −3x²
fig, ax = sekil(5.4, 5.4)
eksenler(ax, x=(-3.6, 3.6), y=(-6.5, 6.7)); ax.set_aspect(0.6)
ax.set_xticks(range(-3, 4)); ax.set_yticks(range(-5, 6)); ax.set_xticklabels([]); ax.set_yticklabels([])
kutu = dict(facecolor="white", edgecolor="none", pad=1.0, alpha=0.9)
def ciz(a, renk, xmax, ad, tx, ty):
    xs = np.linspace(-xmax, xmax, 300); ax.plot(xs, a * xs**2, color=renk)
    ax.text(tx, ty, ad, color=renk, fontsize=13, ha="center", va="center", bbox=kutu)
ciz(3, KIRMIZI, 5.5 ** 0.5 / 3 ** 0.5, "y = 3x²", -1.3, 6.1)
ciz(1, MAVI, 5.5 ** 0.5, "y = x²", 2.5, 6.1)
ciz(1/3, YESIL, 3.6, "y = ⅓x²", 2.85, 1.0)
ciz(-1, SARI, 5.5 ** 0.5, "y = −x²", 2.5, -6.0)
ciz(-3, SOLUK, 5.5 ** 0.5 / 3 ** 0.5, "y = −3x²", -1.3, -6.0)
kaydet(fig, __file__)
