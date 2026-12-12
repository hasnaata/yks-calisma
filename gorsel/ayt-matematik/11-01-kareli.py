import sys; sys.path.insert(0, "tools")
from cizim import *

# Kareli zeminde O(0, 0), A(3, 1), B(1, 3). AOB açısı = β − α.
fig, ax = sekil(4.4, 4.2)
ax.set_aspect("equal"); ax.axis("off")
for k in range(0, 5):
    ax.plot([0, 4], [k, k], color=CIZGI, lw=0.9); ax.plot([k, k], [0, 4], color=CIZGI, lw=0.9)
ax.plot([0, 4], [0, 0], color=SOLUK, lw=1.6)
ax.plot([0, 3], [0, 1], color=YESIL, lw=2.4); ax.plot([0, 1], [0, 3], color=MAVI, lw=2.4)
nokta(ax, 0, 0, renk=YAZI); ax.text(-0.15, -0.2, "O", ha="right", va="top", fontsize=14, fontweight="bold")
nokta(ax, 3, 1, renk=YESIL); ax.text(3.12, 1.08, "A", fontsize=14, color=YESIL, fontweight="bold")
nokta(ax, 1, 3, renk=MAVI); ax.text(1.12, 3.08, "B", fontsize=14, color=MAVI, fontweight="bold")
aci(ax, (0, 0), (3, 0), (3, 1), r=1.5, ad="α", renk=YESIL)
aci(ax, (0, 0), (3, 0), (1, 3), r=0.75, ad="β", renk=MAVI)
ax.set_xlim(-0.5, 4.3); ax.set_ylim(-0.5, 4.2)
kaydet(fig, __file__)
