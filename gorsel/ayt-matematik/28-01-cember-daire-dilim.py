import sys; sys.path.insert(0, "tools")
from cizim import *

# Çember (yalnız eğri), daire (eğri + iç bölge), daire dilimi (iki yarıçap + yay).
fig, ax = sekil(6.4, 2.6)
for cx, baslik in [(0, "Çember"), (2.6, "Daire"), (5.2, "Daire dilimi")]:
    ax.text(cx, -1.35, baslik, ha="center", va="top", fontsize=13)
ax.add_patch(patches.Circle((0, 0), 1, fill=False, edgecolor=MAVI, lw=2.2))
ax.add_patch(patches.Circle((2.6, 0), 1, facecolor=MAVI_ACIK, edgecolor=MAVI, lw=2.2))
ax.add_patch(patches.Circle((5.2, 0), 1, fill=False, edgecolor=CIZGI, lw=1.4))
ax.add_patch(patches.Wedge((5.2, 0), 1, -35, 45, facecolor=MAVI_ACIK, edgecolor=MAVI, lw=2.2))
for cx in (0, 2.6, 5.2):
    ax.plot(cx, 0, "o", color=YAZI, markersize=4)
    ax.text(cx - 0.12, -0.05, "O", ha="right", va="top", fontsize=12)
ax.plot([0, np.cos(np.radians(45))], [0, np.sin(np.radians(45))], color=SOLUK, lw=1.4)
ax.text(0.2, 0.42, "r", fontsize=12, color=SOLUK)
aci(ax, (5.2, 0), (5.2 + np.cos(np.radians(-35)), np.sin(np.radians(-35))), (5.2 + np.cos(np.radians(45)), np.sin(np.radians(45))), r=0.28, ad="α", renk=KIRMIZI)
ax.text(5.42, 0.42, "r", fontsize=12, color=MAVI)
ax.set_xlim(-1.2, 6.4); ax.set_ylim(-1.75, 1.15); ax.set_aspect("equal"); ax.axis("off")
kaydet(fig, __file__)
