import sys; sys.path.insert(0, "tools")
from cizim import *

R, W, rb = 1.0, 0.14, 0.24          # dış yarıçap, duvar kalınlığı, küçük küre
Ri = R - W
ACIK = (72, 108)                    # üstteki açıklık (derece)

def kure(ax, x0, dis=0, ic=0):
    ax.add_patch(patches.Wedge((x0, 0), R, ACIK[1], ACIK[0] + 360, width=W, facecolor=CIZGI, edgecolor=SOLUK, lw=1.2))
    for t in np.radians(np.linspace(ACIK[1] + 15, ACIK[0] + 345, dis)) if dis else []:
        ax.text(x0 + (R + 0.15) * np.cos(t), (R + 0.15) * np.sin(t), "+", ha="center", va="center", color=KIRMIZI, fontsize=11, fontweight="bold")
    for t in np.radians(np.linspace(ACIK[1] + 25, ACIK[0] + 335, ic)) if ic else []:
        ax.text(x0 + (Ri - 0.14) * np.cos(t), (Ri - 0.14) * np.sin(t), "−", ha="center", va="center", color=MAVI, fontsize=11, fontweight="bold")

def top(ax, x, y, yazi, renk, dolgu):
    ax.plot([x, x], [1.45, y + rb], color=SOLUK, lw=1)
    ax.add_patch(patches.Circle((x, y), rb, facecolor=dolgu, edgecolor=renk, lw=1.6, zorder=4))
    ax.text(x, y, yazi, ha="center", va="center", fontsize=11, color=renk, fontweight="bold", zorder=5)

fig, ax = sekil(6.4, 2.9)
ax.axis("off"); ax.set_aspect("equal")
# 1) içeride, dokunmadan
kure(ax, 0, dis=8, ic=8)
top(ax, 0, -0.05, "+", KIRMIZI, KIRMIZI_ACIK)
ax.text(0, -1.35, "1) İçeride,\ndokunmadan", ha="center", va="top", fontsize=11.5)
# 2) iç yüzeye dokundu
kure(ax, 2.7, dis=10)
top(ax, 2.7, -(Ri - rb), "0", SOLUK, "white")
ax.text(2.7, -1.35, "2) İç yüzeye\ndokundu", ha="center", va="top", fontsize=11.5)
# 3) dış yüzeye dokundu
kure(ax, 5.2, dis=10)
tx = 5.2 + (R + rb) * np.cos(np.radians(20)); ty = (R + rb) * np.sin(np.radians(20))
top(ax, tx, ty, "+", KIRMIZI, KIRMIZI_ACIK)
ax.text(5.4, -1.35, "3) Dış yüzeye\ndokundu", ha="center", va="top", fontsize=11.5)
ax.set_xlim(-1.35, 6.75); ax.set_ylim(-2.05, 1.5)
kaydet(fig, __file__)
