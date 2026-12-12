import sys; sys.path.insert(0, "tools")
from cizim import *

# Soru 11: f grafiği A(1, 7) ve B(5, 3) noktalarından geçer. Kesen d: y = −x + 8, x eksenini 8'de keser, açı 135°.
f = lambda t: -t + 8 + 0.5 * (t - 1) * (5 - t)
fig, ax = sekil(5.6, 4.2)
eksenler(ax, x=(-0.8, 9.6), y=(-1.0, 10.0), izgara=False)
ax.set_aspect("equal")
ax.set_xticks([]); ax.set_yticks([])
xs = np.linspace(0.3, 5.7, 200); ax.plot(xs, f(xs), color=YESIL)
xs = np.array([-0.2, 9.0]); ax.plot(xs, -xs + 8, color=MAVI, lw=1.8)
kutu = dict(facecolor="white", edgecolor="none", pad=1.0, alpha=0.9)
for (px, py) in ((1, 7), (5, 3)):
    ax.plot([px, px], [0, py], ":", color=SOLUK, lw=1.2)
nokta(ax, 1, 7, "A", dx=-0.35, dy=0.55, renk=MAVI); nokta(ax, 5, 3, "B", dx=-0.6, dy=-0.75, renk=MAVI)
ax.text(1, -0.3, "1", ha="center", va="top", fontsize=13, bbox=kutu)
ax.text(5, -0.3, "5", ha="center", va="top", fontsize=13, bbox=kutu)
aci(ax, (8, 0), (9, 0), (7, 1), r=0.6, renk=KIRMIZI)
ax.text(8.25, 0.85, "135°", color=KIRMIZI, fontsize=12, ha="left", va="bottom")
ax.text(4.2, 7.3, "y = f(x)", color=YESIL, fontsize=13)
ax.text(-0.75, 8.5, "d", color=MAVI, fontsize=15, fontweight="bold")
kaydet(fig, __file__)
