import sys; sys.path.insert(0, "tools")
from cizim import *

# 40 öğrenci: yalnız basketbol 12, ikisi 8, yalnız voleybol 10, hiçbiri 10.
fig, ax = sekil(5.6, 3.6)
ax.set_xlim(0, 10); ax.set_ylim(0, 6.4); ax.set_aspect("equal"); ax.axis("off")
ax.add_patch(patches.Rectangle((0.2, 0.2), 9.6, 6.0, fill=False, edgecolor=SOLUK, lw=1.4))
ax.add_patch(patches.Circle((3.9, 3.1), 2.2, facecolor="none", edgecolor=MAVI, lw=2))
ax.add_patch(patches.Circle((6.1, 3.1), 2.2, facecolor="none", edgecolor=YESIL, lw=2))
ax.text(2.0, 5.55, "Basketbol", fontsize=13, color=MAVI, fontweight="bold", ha="center")
ax.text(8.0, 5.55, "Voleybol", fontsize=13, color=YESIL, fontweight="bold", ha="center")
for x, s in ((2.9, "12"), (5.0, "8"), (7.1, "10")): ax.text(x, 3.1, s, fontsize=15, ha="center", va="center")
ax.text(9.1, 0.75, "10", fontsize=15, ha="center", va="center", color=SOLUK)
kaydet(fig, __file__)
