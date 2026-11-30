import sys; sys.path.insert(0, "tools")
from cizim import *

# Deneme 5, Soru 39: iç ölçüleri 40 x 25 x 20 cm olan kapalı kap. 1. durumda 40 x 25 yüzü üzerinde, su 10 cm.
# 2. durumda 25 x 20 yüzü üzerinde (yükseklik 40); cevabı vermemek için 2. durumda su çizilmedi (gerçek su yüksekliği 20 cm).
k = 0.5 * np.array([np.cos(np.radians(35)), np.sin(np.radians(35))])
def kutu(ax, x0, en, der, boy, su):
    P = lambda x, y, z: np.array([x0 + x, z]) + y * k
    # su
    on = [P(0, 0, 0), P(en, 0, 0), P(en, 0, su), P(0, 0, su)]
    yan = [P(en, 0, 0), P(en, der, 0), P(en, der, su), P(en, 0, su)]
    ust = [P(0, 0, su), P(en, 0, su), P(en, der, su), P(0, der, su)]
    for poly in ((on, yan, ust) if su > 0 else ()):
        ax.add_patch(patches.Polygon(poly, closed=True, facecolor=MAVI_ACIK, edgecolor=MAVI, lw=1.0, zorder=1))
    g = lambda a, b, **kw: ax.plot(*zip(a, b), **({"color": YAZI, "lw": 2.0, "zorder": 3} | kw))
    for a, b in ((P(0, 0, 0), P(en, 0, 0)), (P(en, 0, 0), P(en, 0, boy)), (P(en, 0, boy), P(0, 0, boy)), (P(0, 0, boy), P(0, 0, 0)),
                 (P(en, 0, 0), P(en, der, 0)), (P(en, der, 0), P(en, der, boy)), (P(en, der, boy), P(en, 0, boy)),
                 (P(0, 0, boy), P(0, der, boy)), (P(0, der, boy), P(en, der, boy))):
        g(a, b)
    for a, b in ((P(0, 0, 0), P(0, der, 0)), (P(0, der, 0), P(en, der, 0)), (P(0, der, 0), P(0, der, boy))):
        g(a, b, color=SOLUK, lw=1.2, ls=(0, (4, 3)), zorder=2)
    return P
fig, ax = sekil(6.2, 4.4)
ax.set_aspect("equal"); ax.axis("off")
P1 = kutu(ax, 0, 40, 25, 20, 10)
ax.text(20, -2.0, "40", ha="center", va="top")
q = (P1(40, 0, 0) + P1(40, 25, 0)) / 2; ax.text(q[0] + 1.6, q[1] - 0.8, "25", ha="left", va="center")
q = P1(40, 25, 10); ax.text(q[0] + 1.5, q[1], "20", ha="left", va="center")
ax.plot([-1.5, -1.5], [0, 10], color=MAVI, lw=1.4); ax.plot([-2.3, -0.7], [10, 10], color=MAVI, lw=1.4); ax.plot([-2.3, -0.7], [0, 0], color=MAVI, lw=1.4)
ax.text(-3, 5, "10", ha="right", va="center", color=MAVI)
ax.text(26, 35, "1. durum", ha="center", va="bottom", color=SOLUK, fontsize=12)
P2 = kutu(ax, 72, 25, 20, 40, 0)
ax.text(72 + 12.5, -2.0, "25", ha="center", va="top")
q = (P2(25, 0, 0) + P2(25, 20, 0)) / 2; ax.text(q[0] + 1.6, q[1] - 0.8, "20", ha="left", va="center")
q = P2(25, 20, 20); ax.text(q[0] + 1.5, q[1], "40", ha="left", va="center")
ax.text(72 + 16, 48, "2. durum", ha="center", va="bottom", color=SOLUK, fontsize=12)
ax.set_xlim(-9, 112); ax.set_ylim(-6, 53)
kaydet(fig, __file__)
