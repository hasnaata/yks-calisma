import sys; sys.path.insert(0, "tools")
from cizim import *

# Metalik bağ: düzenli dizilmiş metal katyonları ve aralarında serbest dolaşan elektronlar (elektron denizi).
fig, ax = sekil(6.3, 3.4)
ax.set_xlim(-0.6, 10.3); ax.set_ylim(-1.5, 4.0); ax.set_aspect("equal"); ax.axis("off")
ax.add_patch(patches.FancyBboxPatch((-0.45, -0.45), 7.45, 3.9, boxstyle="round,pad=0.05,rounding_size=0.4",
                                    facecolor=MAVI_ACIK, edgecolor=MAVI, lw=1.2, zorder=1))
for i in range(5):
    for j in range(3):
        x, y = 0.5 + 1.5 * i, 0.4 + 1.3 * j
        ax.add_patch(patches.Circle((x, y), 0.36, facecolor=KIRMIZI_ACIK, edgecolor=KIRMIZI, lw=1.4, zorder=3))
        ax.text(x, y, "+", ha="center", va="center", fontsize=16, color=KIRMIZI, fontweight="bold", zorder=4)
rng = np.random.default_rng(4)
say = 0
while say < 30:
    x, y = rng.uniform(-0.25, 6.85), rng.uniform(-0.25, 3.25)
    if min(np.hypot(x - (0.5 + 1.5 * i), y - (0.4 + 1.3 * j)) for i in range(5) for j in range(3)) < 0.5: continue
    ax.add_patch(patches.Circle((x, y), 0.07, color=MAVI, zorder=5)); say += 1
ax.add_patch(patches.Circle((6.85, 2.35), 0.07, color=MAVI, zorder=5))
ax.annotate("Metal katyonu", xy=(6.88, 3.1), xytext=(7.6, 3.35), fontsize=12, color=KIRMIZI, va="center",
            arrowprops=dict(arrowstyle="-|>", color=KIRMIZI, lw=1.2, shrinkA=2, shrinkB=0))
ax.text(7.6, 1.3, "Serbest\ndolaşan\ndeğerlik\nelektronu", fontsize=12, color=MAVI, va="center")
ax.annotate("", xy=(6.95, 2.32), xytext=(7.55, 2.1), arrowprops=dict(arrowstyle="-|>", color=MAVI, lw=1.2, shrinkA=0, shrinkB=0))
ax.text(3.3, -1.1, "Katyonlar ile elektron denizi arasındaki çekim = metalik bağ", ha="center", fontsize=11.5, color=YAZI)
kaydet(fig, __file__)
