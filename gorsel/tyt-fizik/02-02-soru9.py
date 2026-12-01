import sys; sys.path.insert(0, "tools")
from cizim import *

# Birbirine karışmayan K, L, M sıvıları; X cismi K-L sınırında dengede.
fig, ax = sekil(4.2, 4.0)
ax.set_aspect("equal"); ax.axis("off")
x0, en = 0.5, 2.4
for (a, b, renk, ad) in [(0, 1.1, SARI_ACIK, "M"), (1.1, 2.3, MAVI_ACIK, "L"), (2.3, 3.3, YESIL_ACIK, "K")]:
    ax.add_patch(patches.Rectangle((x0, a), en, b - a, facecolor=renk, edgecolor="none"))
    ax.plot([x0, x0 + en], [b, b], color=SOLUK, lw=1)
    ax.text(x0 + en + 0.3, (a + b) / 2, ad, va="center", fontsize=14, fontweight="bold")
ax.add_patch(patches.Rectangle((x0 + 0.85, 2.3 - 0.3), 0.7, 0.6, facecolor="#8d8478", edgecolor=YAZI, lw=1.2, zorder=3))
ax.text(x0 + 1.2, 2.3, "X", ha="center", va="center", color="white", fontsize=13, fontweight="bold", zorder=4)
ax.plot([x0, x0, x0 + en, x0 + en], [3.9, 0, 0, 3.9], color=SOLUK, lw=2)
ax.set_xlim(0.2, 4.0); ax.set_ylim(-0.2, 4.0)
kaydet(fig, __file__)
