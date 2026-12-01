import sys; sys.path.insert(0, "tools")
from cizim import *

# Sürtünmesiz yatay düzlemde yan yana A (2 kg) ve B (3 kg); A'ya 20 N.
fig, ax = sekil(5.2, 2.2)
ax.set_aspect("equal"); ax.axis("off")
ax.plot([-3.2, 3.4], [0, 0], color=SOLUK, lw=1.4)
ax.add_patch(patches.Rectangle((-1.0, 0), 1.0, 1.0, facecolor=MAVI_ACIK, edgecolor=MAVI, lw=1.8))
ax.add_patch(patches.Rectangle((0, 0), 1.4, 1.4, facecolor=SARI_ACIK, edgecolor=SARI, lw=1.8))
ax.text(-0.5, 0.62, "A", ha="center", fontsize=13, weight="bold"); ax.text(-0.5, 0.2, "2 kg", ha="center", fontsize=11)
ax.text(0.7, 0.85, "B", ha="center", fontsize=13, weight="bold"); ax.text(0.7, 0.35, "3 kg", ha="center", fontsize=11)
ax.annotate("", xy=(-1.0, 0.5), xytext=(-2.6, 0.5), arrowprops=dict(arrowstyle="-|>", color=KIRMIZI, lw=2.6, mutation_scale=16))
ax.text(-1.8, 0.7, "F = 20 N", color=KIRMIZI, ha="center", fontsize=12)
ax.set_xlim(-3.3, 3.5); ax.set_ylim(-0.3, 1.7)
kaydet(fig, __file__)
