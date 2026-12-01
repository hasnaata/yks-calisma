import sys; sys.path.insert(0, "tools")
from cizim import *

# Taş havada dinamometrede 15 N, taşma seviyesine kadar dolu su kabına tamamen batınca 10 N gösterir.
TAS = "#8f959e"
def dinamometre(ax, x, ytop, okuma):
    ax.plot([x - 0.5, x + 0.5], [ytop + 0.25, ytop + 0.25], color=YAZI, lw=2.5)
    ax.plot([x, x], [ytop + 0.25, ytop], color=YAZI, lw=1.4)
    ax.add_patch(patches.FancyBboxPatch((x - 0.3, ytop - 1.9), 0.6, 1.9, boxstyle="round,pad=0.02", facecolor="white", edgecolor=YAZI, lw=1.5))
    for k in range(7): ax.plot([x - 0.12, x + 0.12], [ytop - 0.3 - 0.22 * k] * 2, color=SOLUK, lw=0.8)
    ax.text(x + 0.45, ytop - 0.95, okuma, fontsize=13, color=KIRMIZI, va="center", ha="left", fontweight="bold")
    ax.plot([x, x], [ytop - 1.9, ytop - 2.5], color=YAZI, lw=1.2)
    return ytop - 2.5
def tas(ax, x, y):
    ax.add_patch(patches.Ellipse((x, y - 0.4), 1.0, 0.8, facecolor=TAS, edgecolor=YAZI, lw=1.4, zorder=4))

fig, ax = sekil(6.0, 4.2)
ax.set_aspect("equal"); ax.axis("off")
# 1. havada
y = dinamometre(ax, 1.0, 6.0, "15 N"); tas(ax, 1.0, y)
ax.text(1.0, 0.3, "Havada", ha="center", fontsize=12)
# 2. suda: taşırma kabı
x0, x1, ys = 3.0, 6.0, 2.6
ax.add_patch(patches.Rectangle((x0, 0.9), x1 - x0, ys - 0.9, facecolor=MAVI_ACIK, edgecolor="none"))
ax.plot([x0, x0, x1, x1], [4.0, 0.9, 0.9, ys], color=YAZI, lw=2)
ax.plot([x1, x1], [ys + 0.18, 4.0], color=YAZI, lw=2)
ax.plot([x1, x1 + 0.7], [ys, ys - 0.35], color=YAZI, lw=2)                         # oluk
ax.plot([x1, x1 + 0.7], [ys + 0.18, ys - 0.17], color=YAZI, lw=2)
ax.plot([x1 + 0.75, x1 + 0.75], [ys - 0.45, 1.55], color=MAVI, lw=1.2, ls=(0, (2, 2)))
# toplama kabı
cx0, cx1 = 6.35, 7.45
ax.add_patch(patches.Rectangle((cx0, 0.9), cx1 - cx0, 0.55, facecolor=MAVI_ACIK, edgecolor="none"))
ax.plot([cx0, cx0, cx1, cx1], [1.9, 0.9, 0.9, 1.9], color=YAZI, lw=1.6)
ax.text((cx0 + cx1) / 2, 0.75, "taşan su", ha="center", va="top", fontsize=10, color=MAVI)
y = dinamometre(ax, 4.5, 6.0, "10 N")
ax.plot([4.5, 4.5], [y, 1.9], color=YAZI, lw=1.2)
tas(ax, 4.5, 1.9)
ax.text(4.5, 0.3, "Suda", ha="center", fontsize=12)
ax.set_xlim(0, 7.7); ax.set_ylim(0, 6.5)
kaydet(fig, __file__)
