import sys; sys.path.insert(0, "tools")
from cizim import *

# Sayfa düzlemindeki düz tel: akım sağa; üstte alan sayfadan dışarı, altta sayfaya doğru
def disari(ax, x, y, r):
    ax.add_patch(patches.Circle((x, y), r, facecolor="white", edgecolor=MAVI, lw=1.6, zorder=3))
    ax.plot(x, y, "o", color=MAVI, markersize=r * 9, zorder=4)
def iceri(ax, x, y, r):
    ax.add_patch(patches.Circle((x, y), r, facecolor="white", edgecolor=KIRMIZI, lw=1.6, zorder=3))
    d = r / np.sqrt(2)
    ax.plot([x - d, x + d], [y - d, y + d], color=KIRMIZI, lw=1.6, zorder=4); ax.plot([x - d, x + d], [y + d, y - d], color=KIRMIZI, lw=1.6, zorder=4)

fig, ax = sekil(6.0, 4.0); ax.axis("off"); ax.set_aspect("equal")
ax.plot([0, 8], [0, 0], color=YAZI, lw=3, solid_capstyle="round", zorder=2)
ax.annotate("", xy=(5.1, 0), xytext=(3.4, 0), arrowprops=dict(arrowstyle="-|>", color=YAZI, lw=2.5, mutation_scale=22), zorder=5)
ax.text(3.6, 0.3, "i", fontsize=15, style="italic", ha="center")
for satir, (y, r) in enumerate(((0.95, 0.26), (1.95, 0.18))):
    for x in np.arange(0.6, 8.0, 1.2):
        disari(ax, x, y, r); iceri(ax, x, -y, r)
ax.text(8.3, 1.45, "B: sayfadan\ndışarı", color=MAVI, fontsize=12, va="center")
ax.text(8.3, -1.45, "B: sayfaya\ndoğru", color=KIRMIZI, fontsize=12, va="center")
ax.text(8.3, 0, "tel", fontsize=12, va="center", color=YAZI)
ax.set_xlim(-0.2, 10.4); ax.set_ylim(-2.4, 2.4)
kaydet(fig, __file__)
