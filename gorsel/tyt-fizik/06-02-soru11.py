import sys; sys.path.insert(0, "tools")
from cizim import *

fig, ax = sekil(5.6, 3.2)
ax.axis("off"); ax.set_aspect("equal")
cx, cy, r = 2.6, 1.6, 0.75
ax.add_patch(patches.Circle((cx, cy), r, facecolor=MAVI_ACIK, edgecolor=MAVI, lw=2))
ax.add_patch(patches.Rectangle((cx - 0.1, 0.0), 0.2, cy - r, facecolor=CIZGI, edgecolor=SOLUK, lw=1))
ax.text(cx, cy, "K", ha="center", va="center", fontsize=14, fontweight="bold")
# negatif çubuk
ax.add_patch(patches.FancyBboxPatch((-0.4, cy - 0.17), 1.6, 0.34, boxstyle="round,pad=0.02,rounding_size=0.12",
                                    facecolor=SARI_ACIK, edgecolor=SARI, lw=1.8))
for x in (0.2, 0.6, 1.0):
    ax.text(x, cy, "−", ha="center", va="center", fontsize=15, color=MAVI, fontweight="bold")
ax.text(0.4, cy + 0.45, "çubuk", ha="center", fontsize=11.5, color=SOLUK)
# tel, anahtar, toprak
ax.plot([cx + r, 4.1], [cy, cy], color=YAZI, lw=1.6)
ax.plot([4.1, 4.65], [cy, cy + 0.32], color=YAZI, lw=1.6)      # açık anahtar
nokta(ax, 4.1, cy); nokta(ax, 4.75, cy)
ax.text(4.42, cy + 0.5, "S", fontsize=13, ha="center")
ax.plot([4.75, 5.3, 5.3], [cy, cy, 0.5], color=YAZI, lw=1.6)
for i, w in enumerate((0.4, 0.27, 0.14)):
    ax.plot([5.3 - w, 5.3 + w], [0.5 - 0.13 * i, 0.5 - 0.13 * i], color=YAZI, lw=2)
ax.set_xlim(-0.5, 5.8); ax.set_ylim(-0.1, 2.6)
kaydet(fig, __file__)
