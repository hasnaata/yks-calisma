import sys; sys.path.insert(0, "tools")
from cizim import *

# Deneme 9, Soru 31: ekran dikdörtgeni, kenarlar 4 : 3, köşegen 100 cm  =>  80 cm ve 60 cm, alan 4800 cm².
G, Y = 80.0, 60.0
fig, ax = sekil(5.0, 4.0)
ax.set_aspect("equal"); ax.axis("off")
ax.add_patch(patches.FancyBboxPatch((-4, -4), G + 8, Y + 8, boxstyle="round,pad=0,rounding_size=3",
                                    facecolor="#3a3f48", edgecolor="none", zorder=0))
ax.add_patch(patches.Rectangle((0, 0), G, Y, facecolor=MAVI_ACIK, edgecolor=YAZI, lw=1.6, zorder=1))
ax.add_patch(patches.Rectangle((G / 2 - 12, -14), 24, 10, facecolor="#3a3f48", edgecolor="none", zorder=0))
ax.add_patch(patches.Rectangle((G / 2 - 22, -16), 44, 3, facecolor="#3a3f48", edgecolor="none", zorder=0))
ax.plot([0, G], [0, Y], color=KIRMIZI, lw=2.0, ls="--", zorder=2)
for P in ((0, 0), (G, Y)): nokta(ax, *P, renk=KIRMIZI)
ax.text(G / 2 - 3, Y / 2 + 3, "100 cm", ha="right", va="bottom", color=KIRMIZI, fontsize=14,
        bbox=dict(facecolor=MAVI_ACIK, edgecolor="none", pad=1.5), zorder=3)
ax.set_xlim(-8, G + 8); ax.set_ylim(-19, Y + 8)
kaydet(fig, __file__)
