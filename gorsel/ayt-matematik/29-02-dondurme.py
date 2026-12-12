import sys; sys.path.insert(0, "tools")
from cizim import *

# 3 x 5 dikdörtgen: 5'lik kenar etrafında -> r = 3, h = 5, V = 45π; 3'lük kenar etrafında -> r = 5, h = 3, V = 75π.
fig, ax = sekil(6.2, 3.9); ax.set_aspect("equal"); ax.axis("off")

def silindir(cx, r, h, baslik, hacim):
    e = 0.25 * r
    ax.add_patch(patches.Ellipse((cx, h), 2 * r, 2 * e, facecolor="none", edgecolor=SOLUK, lw=1.3))
    ax.add_patch(patches.Arc((cx, 0), 2 * r, 2 * e, theta1=180, theta2=360, color=SOLUK, lw=1.3))
    ax.add_patch(patches.Arc((cx, 0), 2 * r, 2 * e, theta1=0, theta2=180, color=SOLUK, lw=1.0, ls="--"))
    ax.plot([cx - r, cx - r], [0, h], color=SOLUK, lw=1.3); ax.plot([cx + r, cx + r], [0, h], color=SOLUK, lw=1.3)
    ax.add_patch(patches.Rectangle((cx, 0), r, h, facecolor=MAVI_ACIK, edgecolor=MAVI, lw=2, zorder=3))
    ax.plot([cx, cx], [-0.6, h + 0.6], color=YAZI, lw=1.3, ls="--", zorder=4)
    ax.text(cx + r / 2, 0.08, f"r = {r}", ha="center", va="bottom", fontsize=12, color=MAVI, zorder=5)
    ax.text(cx + r + 0.12, h / 2, f"h = {h}", ha="left", va="center", fontsize=12, color=MAVI)
    ax.text(cx, -1.9, baslik, ha="center", va="top", fontsize=11.5)
    ax.text(cx, -2.6, hacim, ha="center", va="top", fontsize=13, color=KIRMIZI)

silindir(0, 3, 5, "5'lik kenar etrafında", "V = 45π")
silindir(10.2, 5, 3, "3'lük kenar etrafında", "V = 75π")
ax.set_xlim(-3.4, 16.8); ax.set_ylim(-3.5, 6.0)
kaydet(fig, __file__)
