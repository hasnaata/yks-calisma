import sys; sys.path.insert(0, "tools")
from cizim import *

# Aynı 4 km x 4 km'lik kare alan: 1/400.000'de 1 cm x 1 cm, 1/200.000'de 2 cm x 2 cm (1 birim = 1 cm).
fig, ax = sekil(5.6, 3.2)
ax.set_aspect("equal"); ax.axis("off")
ax.add_patch(plt.Rectangle((0, 0), 1, 1, fc=MAVI_ACIK, ec=MAVI, lw=2))
x = 2.6
ax.add_patch(plt.Rectangle((x, 0), 2, 2, fc=YESIL_ACIK, ec=YESIL, lw=2))
for i in (1,):
    ax.plot([x + i, x + i], [0, 2], color=YESIL, lw=1, ls=(0, (3, 2)))
    ax.plot([x, x + 2], [i, i], color=YESIL, lw=1, ls=(0, (3, 2)))
ax.text(0.5, -0.2, "1 cm", ha="center", va="top", fontsize=11)
ax.text(x + 1, -0.2, "2 cm", ha="center", va="top", fontsize=11)
ax.text(0.5, 2.75, "1/400.000", ha="center", va="bottom", fontsize=12, weight="bold", color=MAVI)
ax.text(0.5, 2.35, "harita alanı 1 cm²", ha="center", va="bottom", fontsize=11, color=MAVI)
ax.text(x + 1, 2.75, "1/200.000", ha="center", va="bottom", fontsize=12, weight="bold", color=YESIL)
ax.text(x + 1, 2.35, "harita alanı 4 cm²", ha="center", va="bottom", fontsize=11, color=YESIL)
ax.text(2.55 / 2 + 0.4, -0.85, "İkisi de gerçekte aynı 16 km²'lik alan", ha="center", va="top", fontsize=11, color=SOLUK)
ax.set_xlim(-0.9, 5.0); ax.set_ylim(-1.3, 3.2)
kaydet(fig, __file__)
