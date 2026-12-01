import sys; sys.path.insert(0, "tools")
from cizim import *

# Soru 11: K (V su, 4 tanecik), L (2V su, 4 tanecik), M (2V su, 8 tanecik). Sıvı yükseklikleri hacimle orantılı.
rng = np.random.default_rng(3)

def kap(ax, x0, yuk, n, ad, hacim):
    ax.add_patch(patches.Rectangle((x0 + 0.05, 0.05), 1.5, yuk, color=MAVI_ACIK, zorder=1))
    ax.plot([x0, x0, x0 + 1.6, x0 + 1.6], [2.2, 0, 0, 2.2], color=SOLUK, lw=2.4, zorder=3)
    ax.plot([x0 - 0.1, x0 + 0.08], [yuk + 0.05, yuk + 0.05], color=SOLUK, lw=1.2)
    noktalar = []
    while len(noktalar) < n:
        p = (x0 + 0.25 + rng.random() * 1.1, 0.2 + rng.random() * (yuk - 0.35))
        if all((p[0] - q[0]) ** 2 + (p[1] - q[1]) ** 2 > 0.1 for q in noktalar):
            noktalar.append(p)
    for p in noktalar:
        ax.add_patch(patches.Circle(p, 0.09, color=MAVI, zorder=4))
    ax.text(x0 + 0.8, -0.3, ad, ha="center", va="top", fontsize=14, fontweight="bold")
    ax.text(x0 + 0.8, -0.78, hacim, ha="center", va="top", fontsize=11.5, color=SOLUK)

fig, ax = sekil(5.8, 3.3)
ax.set_aspect("equal"); ax.axis("off")
kap(ax, 0, 0.8, 4, "K", "V hacim")
kap(ax, 2.2, 1.6, 4, "L", "2V hacim")
kap(ax, 4.4, 1.6, 8, "M", "2V hacim")
ax.add_patch(patches.Circle((0.2, 2.55), 0.09, color=MAVI))
ax.text(0.4, 2.55, "= çözünmüş şeker taneciği", va="center", fontsize=11.5)
ax.set_xlim(-0.2, 6.1); ax.set_ylim(-1.25, 2.8)
kaydet(fig, __file__)
