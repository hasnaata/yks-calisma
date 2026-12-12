import sys; sys.path.insert(0, "tools")
from cizim import *

# y = 12 − x²; dikdörtgenin köşeleri (±x, 0) ve (±x, 12 − x²). Örnek çizim x = 1,6.
fig, ax = sekil(5.0, 4.2)
eksenler(ax, x=(-4.3, 4.3), y=(-1.4, 14.0), izgara=False)
ax.set_xticks([]); ax.set_yticks([])
xs = np.linspace(-3.7, 3.7, 300)
ax.plot(xs, 12 - xs**2, color=MAVI)
a = 1.6; h = 12 - a*a
ax.add_patch(patches.Rectangle((-a, 0), 2*a, h, facecolor=YESIL_ACIK, edgecolor=YESIL, lw=2))
nokta(ax, a, h, renk=YAZI)
kutu = dict(facecolor="white", edgecolor="none", pad=1.2, alpha=0.9)
ax.text(a + 0.25, h + 0.4, "P", fontsize=13, bbox=kutu)
ax.text(-0.25, 12.5, "12", fontsize=12, ha="right", bbox=kutu)
ax.text(2.6, 6.5, "y = 12 − x²", color=MAVI, fontsize=12, bbox=kutu)
kaydet(fig, __file__)
