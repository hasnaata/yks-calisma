import sys; sys.path.insert(0, "tools")
from cizim import *

# Silecek: O'da dönen 50 cm kol; lastik kolun dış 30 cm'si (O'dan 20 ile 50 cm arası). Kol 120° süpürür.
fig, ax = sekil(5, 3.4)
a1, a2 = 30, 150
ax.add_patch(patches.Wedge((0, 0), 50, a1, a2, width=30, facecolor=MAVI_ACIK, edgecolor=MAVI, lw=1.8))
ax.add_patch(patches.Arc((0, 0), 100, 100, theta1=a1, theta2=a2, color=MAVI, lw=1.8))
for a in (a1, a2):
    c, s = np.cos(np.radians(a)), np.sin(np.radians(a))
    ax.plot([0, 20 * c], [0, 20 * s], color=SOLUK, lw=1.4, ls="--")
c, s = np.cos(np.radians(a1)), np.sin(np.radians(a1))
ax.plot([0, 50 * c], [0, 50 * s], color=YAZI, lw=2.4)
ax.plot([20 * c, 50 * c], [20 * s, 50 * s], color=KIRMIZI, lw=5, solid_capstyle="butt")
ax.text(10 * c + 1.5, 10 * s - 3, "20 cm", ha="left", va="top", fontsize=12)
ax.text(35 * c + 2, 35 * s - 2.5, "30 cm", ha="left", va="top", fontsize=12, color=KIRMIZI)
aci(ax, (0, 0), (c, s), (np.cos(np.radians(a2)), np.sin(np.radians(a2))), r=8, ad="120°", renk=YAZI)
nokta(ax, 0, 0); ax.text(0, -2, "O", ha="center", va="top", fontsize=13)
ax.set_xlim(-48, 52); ax.set_ylim(-6, 52); ax.set_aspect("equal"); ax.axis("off")
kaydet(fig, __file__)
