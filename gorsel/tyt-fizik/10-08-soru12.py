import sys; sys.path.insert(0, "tools")
from cizim import *

# Soru 12: kareli düzlemde, içindeki mercek görünmeyen bir kutu (merkezi x = 0, asal eksen y = 0).
# Gelen ışın y = 2'de asal eksene paralel; çıkan ışın eğimi 1/2 (uzantısı asal ekseni x = −4'te keser).
fig, ax = sekil(6.0, 3.6)
for x in range(-6, 7): ax.plot([x, x], [-1, 5], color=CIZGI, lw=0.6, zorder=0)
for y in range(-1, 6): ax.plot([-6, 6], [y, y], color=CIZGI, lw=0.6, zorder=0)
ax.plot([-6, 6], [0, 0], color=SOLUK, lw=1.2, ls=(0, (4, 3)), zorder=1)
ax.text(6.1, 0, "asal eksen", va="center", fontsize=10, color=SOLUK)
ax.add_patch(patches.Rectangle((-0.5, -0.9), 1.0, 3.8, facecolor="#d9d6cf", edgecolor=SOLUK, lw=1.4, zorder=4))
ax.text(0, 1.0, "?", ha="center", va="center", fontsize=20, color=YAZI, zorder=5)
ax.plot([-6, -0.5], [2, 2], color=SARI, lw=2, zorder=3)
ax.annotate("", xy=(-3.6, 2), xytext=(-4.2, 2), arrowprops=dict(arrowstyle="-|>", color=SARI, lw=2, mutation_scale=15), zorder=4)
ax.plot([0.5, 6], [2.25, 5], color=SARI, lw=2, zorder=3)
ax.annotate("", xy=(3.6, 3.8), xytext=(3.0, 3.5), arrowprops=dict(arrowstyle="-|>", color=SARI, lw=2, mutation_scale=15), zorder=4)
ax.plot(0, 0, "o", color=YAZI, markersize=4, zorder=6)
ax.set_xlim(-6.2, 7.4); ax.set_ylim(-1.2, 5.2); ax.set_aspect("equal"); ax.axis("off")
kaydet(fig, __file__)
