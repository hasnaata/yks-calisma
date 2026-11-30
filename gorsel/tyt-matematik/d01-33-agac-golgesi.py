import sys; sys.path.insert(0, "tools")
from cizim import *

# Deneme 1, Soru 33: çubuk 1,2 m, gölgesi 0,8 m. Ağacın yerdeki gölgesi 3,2 m, duvardaki gölgesi 1,5 m. Ağaç 6,3 m.
egim = 1.2 / 0.8
h = 3.2 * egim + 1.5
print("ağaç", h)
fig, ax = sekil(6, 4.6)
ax.set_aspect("equal"); ax.axis("off")
ax.plot([-3.6, 5.0], [0, 0], color=SOLUK, lw=1.4)
# çubuk
x0 = -3.0
ax.plot([x0, x0], [0, 1.2], color=SARI, lw=3)
ax.plot([x0, x0 + 0.8], [0, 0], color=YAZI, lw=4, alpha=0.5)
ax.plot([x0, x0 + 0.8], [1.2, 0], color=SARI, lw=1.2, ls="--")
ax.text(x0 - 0.15, 0.6, "1,2 m", ha="right", va="center", fontsize=12)
ax.text(x0 + 0.4, -0.2, "0,8 m", ha="center", va="top", fontsize=12)
# ağaç
ax.plot([0, 0], [0, h], color=YESIL, lw=4)
ax.text(-0.2, h / 2, "?", ha="right", va="center", fontsize=14, color=KIRMIZI)
# duvar
ax.add_patch(patches.Rectangle((3.2, 0), 0.5, 3.0, facecolor=CIZGI, edgecolor=SOLUK))
ax.plot([0, 3.2], [h, 1.5], color=SARI, lw=1.2, ls="--")
ax.plot([0, 3.2], [0, 0], color=YAZI, lw=4, alpha=0.5)
ax.plot([3.2, 3.2], [0, 1.5], color=YAZI, lw=4, alpha=0.5)
ax.text(1.6, -0.2, "3,2 m", ha="center", va="top", fontsize=12)
ax.text(3.05, 0.75, "1,5 m", ha="right", va="center", fontsize=12)
ax.text(3.45, 3.15, "duvar", ha="center", va="bottom", fontsize=11, color=SOLUK)
ax.text(0, h + 0.15, "ağaç", ha="center", va="bottom", fontsize=11, color=YESIL)
ax.text(x0, 1.35, "çubuk", ha="center", va="bottom", fontsize=11, color=SARI)
ax.set_xlim(-4.4, 4.4); ax.set_ylim(-0.8, h + 0.7)
kaydet(fig, __file__)
