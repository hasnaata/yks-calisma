import sys; sys.path.insert(0, "tools")
from cizim import *

# Solda: eksenden geçen, tabana dik düzlemle kesit (2r x h dikdörtgen). Sağda: tabana paralel düzlemle kesit (r yarıçaplı daire).
R, E, H = 1.5, 0.45, 3.4

def silindir(ax, cx):
    ax.add_patch(patches.Ellipse((cx, H), 2 * R, 2 * E, facecolor="none", edgecolor=YAZI, lw=1.6, zorder=4))
    ax.add_patch(patches.Arc((cx, 0), 2 * R, 2 * E, theta1=180, theta2=360, color=YAZI, lw=1.6, zorder=4))
    ax.add_patch(patches.Arc((cx, 0), 2 * R, 2 * E, theta1=0, theta2=180, color=SOLUK, lw=1.1, ls="--"))
    ax.plot([cx - R, cx - R], [0, H], color=YAZI, lw=1.6); ax.plot([cx + R, cx + R], [0, H], color=YAZI, lw=1.6)

fig, ax = sekil(6.2, 4.2); ax.set_aspect("equal"); ax.axis("off")
# sol
silindir(ax, 0)
ax.add_patch(patches.Rectangle((-R, 0), 2 * R, H, facecolor=SARI_ACIK, edgecolor=SARI, lw=2, zorder=3, alpha=0.9))
ax.text(0, -0.75, "2r", ha="center", va="top", fontsize=13, color=SARI)
ax.text(R + 0.12, H / 2, "h", ha="left", va="center", fontsize=13, color=SARI)
ax.text(0, -1.3, "dikdörtgen", ha="center", va="top", fontsize=12)
ax.text(0, H + 0.75, "tabana dik düzlem", ha="center", fontsize=11.5, color=SOLUK)
# sağ
cx = 4.6
silindir(ax, cx)
yk = H * 0.55
ax.add_patch(patches.Ellipse((cx, yk), 2 * R, 2 * E, facecolor=YESIL_ACIK, edgecolor=YESIL, lw=2, zorder=3))
ax.plot([cx, cx + R], [yk, yk], color=YESIL, lw=1.6, zorder=5); ax.text(cx + R / 2, yk + 0.05, "r", ha="center", va="bottom", fontsize=13, color=YESIL, zorder=6)
ax.text(cx, -1.3, "daire", ha="center", va="top", fontsize=12)
ax.text(cx, H + 0.75, "tabana paralel düzlem", ha="center", fontsize=11.5, color=SOLUK)
ax.set_xlim(-R - 0.5, cx + R + 0.6); ax.set_ylim(-1.8, H + 1.1)
kaydet(fig, __file__)
