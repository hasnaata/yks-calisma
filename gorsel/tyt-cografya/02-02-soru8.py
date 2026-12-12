import sys; sys.path.insert(0, "tools")
from cizim import *

# Soru 8: öğle vakti ışınlar sağdan; eksen 23°27' eğik, kuzey ucu Güneş'in tersine (21 Aralık durumu).
R, E = 2.3, 23.45
n = np.array([-np.sin(np.radians(E)), np.cos(np.radians(E))])
e = np.array([n[1], -n[0]])
fig, ax = sekil(5.6, 4.6)
ax.set_aspect("equal"); ax.axis("off")
ax.add_patch(patches.Circle((0, 0), R, facecolor=SARI_ACIK, edgecolor="none"))
ax.add_patch(patches.Wedge((0, 0), R, 90, 270, facecolor="#d9dde6", edgecolor="none"))
ax.add_patch(patches.Circle((0, 0), R, fill=False, edgecolor=MAVI, lw=2))
ax.plot([0, 0], [-R - 0.2, R + 0.2], color=YAZI, lw=1.2, ls=(0, (4, 3)))
ax.plot([-R * e[0], R * e[0]], [-R * e[1], R * e[1]], color=KIRMIZI, lw=2)
ax.text(-1.95, -0.62, "Ekvator", color=KIRMIZI, fontsize=12, ha="left", va="bottom")
ax.plot([-(R + 0.45) * n[0], (R + 0.45) * n[0]], [-(R + 0.45) * n[1], (R + 0.45) * n[1]], color=YAZI, lw=1.8)
K, G = R * n, -R * n
nokta(ax, *K); ax.text(K[0] - 0.4, K[1], "Kuzey Kutbu", fontsize=12, ha="right", va="center")
nokta(ax, *G); ax.text(G[0] + 0.4, G[1], "Güney Kutbu", fontsize=12, ha="left", va="center")
for y in (-1.6, -0.8, 0, 0.8, 1.6):
    x0 = np.sqrt(R ** 2 - y ** 2)
    ax.annotate("", xy=(x0, y), xytext=(4.9, y), arrowprops=dict(arrowstyle="-|>", color=SARI, lw=1.4, alpha=0.55 if y else 1))
ax.text(4.9, 1.85, "Güneş ışınları", color=SARI, fontsize=12, ha="right", va="bottom")
ax.set_xlim(-3.6, 5.0); ax.set_ylim(-3.0, 3.0)
kaydet(fig, __file__)
