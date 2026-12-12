import sys; sys.path.insert(0, "tools")
from cizim import *

# Duvar boyunca dikdörtgen bahçe: duvara dik kenarlar x, paralel kenar 40 − 2x.
fig, ax = sekil(5.4, 3.0)
ax.axis("off"); ax.set_aspect("equal")
ax.set_xlim(-1.2, 9.2); ax.set_ylim(-1.2, 4.6)
ax.add_patch(patches.Rectangle((-0.6, 3.2), 9.2, 0.45, facecolor=SARI_ACIK, edgecolor=SARI, hatch="///", lw=1.2))
ax.text(4.0, 3.95, "duvar", ha="center", color=SARI, fontsize=13)
ax.add_patch(patches.Rectangle((1.0, 0.6), 6.0, 2.6, facecolor=YESIL_ACIK, edgecolor="none"))
ax.plot([1.0, 1.0, 7.0, 7.0], [3.2, 0.6, 0.6, 3.2], color=MAVI, lw=2.6)
ax.text(0.65, 1.9, "x", ha="right", va="center", fontsize=14, color=MAVI)
ax.text(7.35, 1.9, "x", ha="left", va="center", fontsize=14, color=MAVI)
ax.text(4.0, 0.2, "40 − 2x", ha="center", va="top", fontsize=14, color=MAVI)
ax.text(4.0, 1.9, "bahçe", ha="center", va="center", fontsize=13, color=YESIL)
kaydet(fig, __file__)
