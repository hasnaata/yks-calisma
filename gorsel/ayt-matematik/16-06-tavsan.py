import sys; sys.path.insert(0, "tools")
from cizim import *

# Tavşan problemi: her ay önceden var olan çiftler (mavi) + bu ay doğan çiftler (yeşil).
F = [1, 1, 2, 3, 5, 8]
fig, ax = sekil(6, 4.4)
ax.axis("off"); ax.set_aspect("equal")
for m in range(1, 7):
    y = -(m - 1) * 1.0
    eski = F[m - 2] if m >= 2 else 0
    yeni = F[m - 3] if m >= 3 else (1 if m == 1 else 0)
    ax.text(-0.2, y, f"{m}. ay", ha="right", va="center", fontsize=12, color=YAZI)
    x = 0.4
    for i in range(eski):
        ax.add_patch(patches.Circle((x, y), 0.3, facecolor=MAVI_ACIK, edgecolor=MAVI, lw=1.6)); x += 0.75
    for i in range(yeni):
        ax.add_patch(patches.Circle((x, y), 0.3, facecolor=YESIL_ACIK, edgecolor=YESIL, lw=1.6)); x += 0.75
    ax.text(6.6, y, f"{eski} + {yeni} = {F[m - 1]} çift" if m >= 2 else "1 çift", ha="left", va="center", fontsize=12, color=YAZI)
ax.add_patch(patches.Circle((0.4, 0.95), 0.18, facecolor=MAVI_ACIK, edgecolor=MAVI, lw=1.4))
ax.text(0.7, 0.95, "önceki aydan kalan çift", va="center", fontsize=11, color=MAVI)
ax.add_patch(patches.Circle((6.1, 0.95), 0.18, facecolor=YESIL_ACIK, edgecolor=YESIL, lw=1.4))
ax.text(6.4, 0.95, "bu ay doğan çift", va="center", fontsize=11, color=YESIL)
ax.set_xlim(-1.4, 9.6); ax.set_ylim(-5.5, 1.35)
kaydet(fig, __file__)
