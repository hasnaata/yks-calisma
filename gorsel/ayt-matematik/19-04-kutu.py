import sys; sys.path.insert(0, "tools")
from cizim import *

# 12 cm'lik kare karton, köşelerden x cm'lik kareler kesiliyor; taban 12 − 2x.
fig, ax = sekil(4.6, 4.4)
ax.axis("off"); ax.set_aspect("equal")
ax.set_xlim(-1.6, 13.2); ax.set_ylim(-3.2, 13.2)
ax.add_patch(patches.Rectangle((0, 0), 12, 12, facecolor=MAVI_ACIK, edgecolor=MAVI, lw=2))
k = 2.4
for (a, b) in [(0, 0), (12 - k, 0), (0, 12 - k), (12 - k, 12 - k)]:
    ax.add_patch(patches.Rectangle((a, b), k, k, facecolor="white", edgecolor=KIRMIZI, lw=1.6, hatch="//"))
for t in (k, 12 - k):
    ax.plot([t, t], [k, 12 - k], "--", color=SOLUK, lw=1.2); ax.plot([k, 12 - k], [t, t], "--", color=SOLUK, lw=1.2)
ax.text(k / 2, -0.5, "x", ha="center", va="top", fontsize=14, color=KIRMIZI)
ax.text(-0.4, k / 2, "x", ha="right", va="center", fontsize=14, color=KIRMIZI)
ax.text(6, -0.5, "12 − 2x", ha="center", va="top", fontsize=13, color=MAVI)
ax.annotate("", xy=(0, -2.5), xytext=(12, -2.5), arrowprops=dict(arrowstyle="<->", color=SOLUK, lw=1.2))
ax.text(6, -2.5, "12 cm", ha="center", va="center", fontsize=12, color=SOLUK, bbox=dict(facecolor="white", edgecolor="none", pad=0.5))
ax.text(6, 6, "taban", ha="center", va="center", fontsize=13, color=MAVI)
kaydet(fig, __file__)
