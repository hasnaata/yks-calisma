import sys; sys.path.insert(0, "tools")
from cizim import *

# Kibrit çöpleriyle yan yana kareler: 1. şekil 1 kare (4 çöp), 2. şekil 2 kare (7 çöp), 3. şekil 3 kare (10 çöp).
fig, ax = sekil(6, 2.4)
ax.axis("off"); ax.set_aspect("equal")
def cop(x1, y1, x2, y2):
    ax.plot([x1, x2], [y1, y2], color=SARI, lw=4, solid_capstyle="round")
bas = 0
for s in (1, 2, 3):
    for i in range(s):
        x = bas + i
        cop(x, 0, x + 1, 0); cop(x, 1, x + 1, 1); cop(x + 1, 0, x + 1, 1)
    cop(bas, 0, bas, 1)
    ax.text(bas + s / 2, -0.45, f"{s}. şekil", ha="center", va="top", fontsize=12, color=YAZI)
    bas += s + 1.3
ax.set_xlim(-0.3, bas - 1.0); ax.set_ylim(-1.0, 1.3)
kaydet(fig, __file__)
