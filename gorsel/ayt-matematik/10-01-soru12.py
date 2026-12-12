import sys; sys.path.insert(0, "tools")
from cizim import *

# Birim çembere kenarları eksenlere paralel dikdörtgen çizilmiş; K(3/5, 4/5) I. bölgede, yatay kenar 6/5.
fig, ax = sekil(4.8, 4.6)
eksenler(ax, x=(-1.4, 1.5), y=(-1.35, 1.4), izgara=False)
ax.set_aspect("equal"); ax.set_xticks([]); ax.set_yticks([])
t = np.linspace(0, 2 * np.pi, 400)
ax.plot(np.cos(t), np.sin(t), color=MAVI)
x, y = 0.6, 0.8
ax.fill([x, -x, -x, x], [y, y, -y, -y], color=SARI_ACIK, zorder=0)
ax.plot([x, -x, -x, x, x], [y, y, -y, -y, y], color=SARI, lw=2)
kutu = dict(facecolor="white", edgecolor="none", pad=1.0, alpha=0.9)
for (px, py, ad, dx, dy, ha) in ((x, y, "K", 0.07, 0.05, "left"), (-x, y, "L", -0.07, 0.05, "right"),
                                 (-x, -y, "M", -0.07, -0.15, "right"), (x, -y, "N", 0.07, -0.15, "left")):
    nokta(ax, px, py, renk=SARI)
    ax.text(px + dx, py + dy, ad, ha=ha, fontsize=13, color=SARI)
ax.text(-0.3, y - 0.17, "6/5", ha="center", fontsize=12, color=SARI, bbox=kutu)
ax.text(-0.08, -0.13, "O", fontsize=12, ha="right")
kaydet(fig, __file__)
