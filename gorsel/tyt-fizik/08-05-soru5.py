import sys; sys.path.insert(0, "tools")
from cizim import *

# Hacimleri eşit K, L, M küreleri aynı sıvıda: K yarısı batık yüzüyor, L askıda, M tabanda.
fig, ax = sekil(4.6, 3.0)
ax.set_aspect("equal"); ax.axis("off")
W, H, r = 6.0, 3.0, 0.45
ax.add_patch(patches.Rectangle((0, 0), W, H, facecolor=MAVI_ACIK, edgecolor="none"))
ax.plot([0, 0, W, W], [H + 1.0, 0, 0, H + 1.0], color=YAZI, lw=2)
ax.plot([0, W], [H, H], color=MAVI, lw=1.2)
for x, y, ad, renk in ((1.2, H, "K", "#e9c46a"), (3.0, 1.7, "L", "#a8c5a0"), (4.8, r, "M", "#8f959e")):
    ax.add_patch(patches.Circle((x, y), r, facecolor=renk, edgecolor=YAZI, lw=1.4, zorder=4))
    ax.text(x, y, ad, ha="center", va="center", fontsize=13, zorder=5)
ax.text(W - 0.15, H - 0.3, "sıvı", ha="right", va="top", fontsize=11, color=MAVI)
ax.set_xlim(-0.2, W + 0.2); ax.set_ylim(-0.2, H + 1.1)
kaydet(fig, __file__)
