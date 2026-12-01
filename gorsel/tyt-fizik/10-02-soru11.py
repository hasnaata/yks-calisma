import sys; sys.path.insert(0, "tools")
from cizim import *

# Soldan paralel ışık; top merkezde; X, Y, Z gözlemcileri ve bakış yönleri.
fig, ax = sekil(5.6, 4.2)
ax.set_aspect("equal"); ax.axis("off")
ISIK = "#e0a800"
for y in (-0.9, -0.55, 0.55, 0.9):
    ax.annotate("", xy=(-np.sqrt(1 - y * y) - 0.05, y), xytext=(-4.4, y), arrowprops=dict(arrowstyle="-|>", color=ISIK, lw=1.8))
ax.text(-4.4, 1.2, "paralel ışık", ha="left", va="bottom", fontsize=12)
ax.add_patch(patches.Circle((0, 0), 1, facecolor="white", edgecolor=YAZI, lw=1.5, zorder=3))
ax.text(0, 0, "top", ha="center", va="center", fontsize=12, zorder=4)
for ad, (x, y), (dx, dy) in (("X", (-2.3, 0), (1, 0)), ("Y", (0, 2.3), (0, -1)), ("Z", (2.3, 0), (-1, 0))):
    ax.plot(x, y, "o", color=MAVI, ms=9, zorder=5)
    ax.annotate("", xy=(x + dx * 0.95, y + dy * 0.95), xytext=(x + dx * 0.2, y + dy * 0.2), arrowprops=dict(arrowstyle="-|>", color=MAVI, lw=1.4), zorder=5)
    ox, oy, ha, va = {"X": (-0.3, 0, "right", "center"), "Y": (0.35, 0, "left", "center"), "Z": (0, 0.3, "center", "bottom")}[ad]
    ax.text(x + ox, y + oy, ad, ha=ha, va=va, fontsize=14, fontweight="bold", color=MAVI, zorder=6, bbox=dict(facecolor="white", edgecolor="none", pad=0.5))
ax.set_xlim(-4.6, 3.0); ax.set_ylim(-1.4, 2.9)
kaydet(fig, __file__)
