import sys; sys.path.insert(0, "tools")
from cizim import *

# Yan yana kareler: 1 kare 4 çubuk, 2 kare 7, 3 kare 10 → aₙ = 3n + 1
fig, ax = sekil(6, 2.1)
ax.axis("off"); ax.set_aspect("equal")
def cubuk(x1, y1, x2, y2):
    ax.plot([x1, x2], [y1, y2], color=SARI, lw=4, solid_capstyle="round")
    ax.plot([x1, x2], [y1, y2], color=SARI_ACIK, lw=1.2)
bas = 0
for k, n in enumerate((1, 2, 3)):
    for i in range(n):
        x = bas + i
        cubuk(x, 0, x + 1, 0); cubuk(x, 1, x + 1, 1)
    for i in range(n + 1):
        cubuk(bas + i, 0, bas + i, 1)
    ax.text(bas + n / 2, -0.45, f"{k + 1}. şekil", ha="center", va="top", fontsize=12, color=YAZI)
    bas += n + 1.2
ax.set_xlim(-0.3, bas - 0.9); ax.set_ylim(-1.0, 1.2)
kaydet(fig, __file__)
