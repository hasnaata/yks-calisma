import sys; sys.path.insert(0, "tools")
from cizim import *

# Soru 5: X (r, h), Y (2r, h), Z (r, 2h) silindirleri (ölçekli: r = 0,5; h = 1,5).
fig, ax = sekil(5.6, 3.8); ax.set_aspect("equal"); ax.axis("off")
def silindir(cx, r, h, etr, eth, ad):
    ry = 0.18
    ax.add_patch(patches.Rectangle((cx - r, 0), 2 * r, h, facecolor=MAVI_ACIK, edgecolor="none"))
    ax.add_patch(patches.Arc((cx, 0), 2 * r, 2 * ry, theta1=180, theta2=360, color=MAVI, lw=1.8))
    ax.add_patch(patches.Ellipse((cx, h), 2 * r, 2 * ry, facecolor="#d4e2f8", edgecolor=MAVI, lw=1.8))
    ax.plot([cx - r, cx - r], [0, h], color=MAVI, lw=1.8); ax.plot([cx + r, cx + r], [0, h], color=MAVI, lw=1.8)
    ax.plot([cx, cx + r], [h, h], color=YAZI, lw=1.3); nokta(ax, cx, h, "")
    ax.text(cx + r / 2, h + 0.08, etr, ha="center", va="bottom", fontsize=13)
    ax.annotate("", xy=(cx + r + 0.22, h), xytext=(cx + r + 0.22, 0), arrowprops=dict(arrowstyle="<->", color=SOLUK, lw=1.2))
    ax.text(cx + r + 0.32, h / 2, eth, ha="left", va="center", fontsize=13)
    ax.text(cx, -0.35, ad, ha="center", va="top", fontsize=15, fontweight="bold", color=MAVI)
silindir(0.6, 0.5, 1.5, "r", "h", "X")
silindir(2.9, 1.0, 1.5, "2r", "h", "Y")
silindir(5.5, 0.5, 3.0, "r", "2h", "Z")
ax.set_xlim(-0.1, 6.6); ax.set_ylim(-0.9, 3.6)
kaydet(fig, __file__)
