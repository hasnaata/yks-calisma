import sys; sys.path.insert(0, "tools")
from cizim import *

# y = bx² (dar, yukarı; b = 2), y = dx² (geniş, yukarı; d = 1/2),
# y = ax² (geniş, aşağı; a = −1/2), y = cx² (dar, aşağı; c = −2)
fig, ax = sekil(5.2, 5.2)
eksenler(ax, x=(-3.6, 3.6), y=(-6.3, 6.5), izgara=False); ax.set_aspect(0.6)
ax.set_xticks([]); ax.set_yticks([])
kutu = dict(facecolor="white", edgecolor="none", pad=1.0, alpha=0.9)
def ciz(k, renk, ad, tx, ty):
    xm = (5.4 / abs(k)) ** 0.5; xm = min(xm, 3.5)
    xs = np.linspace(-xm, xm, 300); ax.plot(xs, k * xs**2, color=renk)
    ax.text(tx, ty, ad, color=renk, fontsize=13, ha="center", va="center", bbox=kutu)
ciz(2, KIRMIZI, "y = bx²", 1.55, 6.0)
ciz(0.5, MAVI, "y = dx²", 3.0, 1.5)
ciz(-0.5, YESIL, "y = ax²", 3.0, -1.5)
ciz(-2, SARI, "y = cx²", 1.55, -5.9)
ax.text(-0.25, -0.45, "O", fontsize=12, color=YAZI)
kaydet(fig, __file__)
