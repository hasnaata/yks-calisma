import sys; sys.path.insert(0, "tools")
from cizim import *

# Ahır 10 m x 8 m dikdörtgen; keçi K köşesine 6 m iple bağlı. Otlanabilen bölge: 270° lik, 6 m yarıçaplı dilim.
fig, ax = sekil(4.6, 4.2)
ax.add_patch(patches.Wedge((0, 0), 6, 90, 360, facecolor=YESIL_ACIK, edgecolor=YESIL, lw=1.8))
ax.add_patch(patches.Rectangle((0, 0), 10, 8, facecolor=SARI_ACIK, edgecolor=SARI, lw=2.2, hatch="//"))
ax.text(5, 4, "AHIR", ha="center", va="center", fontsize=14, color=SARI, bbox=dict(facecolor="white", edgecolor="none", pad=2))
ax.text(5, 8.3, "10 m", ha="center", va="bottom", fontsize=13)
ax.text(10.3, 4, "8 m", ha="left", va="center", fontsize=13)
ax.plot([0, -6 * np.cos(np.radians(40))], [0, -6 * np.sin(np.radians(40))], color=YAZI, lw=1.6)
ax.text(-1.7, -2.4, "6 m", ha="left", va="top", fontsize=13)
nokta(ax, 0, 0); ax.text(0.3, -0.4, "K", ha="left", va="top", fontsize=13)
ax.set_xlim(-6.6, 12.2); ax.set_ylim(-6.6, 9.4); ax.set_aspect("equal"); ax.axis("off")
kaydet(fig, __file__)
