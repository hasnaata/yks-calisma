import sys; sys.path.insert(0, "tools")
from cizim import *

# Duvar boyunca iki bölmeli bahçe: duvara dik 3 kenar x, duvara paralel kenar y. Tel: 3x + y = 60.
fig, ax = sekil(5.2, 3.0)
ax.set_aspect("equal"); ax.axis("off")
ax.add_patch(patches.Rectangle((-0.5, 4), 11, 0.6, facecolor=CIZGI, edgecolor=SOLUK, hatch="//", lw=1))
ax.text(5, 4.85, "duvar", ha="center", fontsize=12, color=SOLUK)
ax.add_patch(patches.Rectangle((0, 0), 10, 4, facecolor=YESIL_ACIK, edgecolor="none"))
for xx in (0, 5, 10): ax.plot([xx, xx], [0, 4], color=YESIL, lw=2.4)
ax.plot([0, 10], [0, 0], color=YESIL, lw=2.4)
kutu = dict(facecolor="white", edgecolor="none", pad=1.2, alpha=0.9)
ax.text(-0.3, 2, "x", ha="right", va="center", fontsize=13)
ax.text(5.3, 2, "x", va="center", fontsize=13)
ax.text(10.3, 2, "x", va="center", fontsize=13)
ax.text(5, -0.4, "y", ha="center", va="top", fontsize=13)
ax.set_xlim(-1.5, 11.5); ax.set_ylim(-1.5, 5.6)
kaydet(fig, __file__)
