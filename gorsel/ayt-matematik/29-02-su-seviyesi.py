import sys; sys.path.insert(0, "tools")
from cizim import *

# İç yarıçapı 5 cm olan silindir kapta su 6 cm'den 8 cm'ye çıkıyor: taşın hacmi = π · 25 · 2 = 50π cm³.
r, e, H = 5, 1.2, 11
fig, ax = sekil(6.0, 4.4); ax.set_aspect("equal"); ax.axis("off")

def kap(cx, seviye, baslik, tas=False):
    ax.add_patch(patches.Rectangle((cx - r, 0), 2 * r, seviye, facecolor=MAVI_ACIK, edgecolor="none"))
    ax.add_patch(patches.Ellipse((cx, 0), 2 * r, 2 * e, facecolor=MAVI_ACIK, edgecolor="none"))
    ax.add_patch(patches.Ellipse((cx, seviye), 2 * r, 2 * e, facecolor="#cfe0f8", edgecolor=MAVI, lw=1.4))
    ax.add_patch(patches.Ellipse((cx, H), 2 * r, 2 * e, facecolor="none", edgecolor=YAZI, lw=1.5))
    ax.add_patch(patches.Arc((cx, 0), 2 * r, 2 * e, theta1=180, theta2=360, color=YAZI, lw=1.5))
    ax.plot([cx - r, cx - r], [0, H], color=YAZI, lw=1.5); ax.plot([cx + r, cx + r], [0, H], color=YAZI, lw=1.5)
    if tas:
        ax.add_patch(patches.Polygon([(cx - 2.2, 0.2), (cx + 1.8, 0.1), (cx + 2.4, 1.6), (cx + 0.6, 3.0), (cx - 1.6, 2.5), (cx - 2.6, 1.2)],
                                     closed=True, facecolor="#8d8478", edgecolor=YAZI, lw=1, zorder=3))
    ax.text(cx + r + 0.5, seviye, f"{seviye} cm", ha="left", va="center", fontsize=12, color=MAVI)
    ax.text(cx, -e - 0.8, baslik, ha="center", va="top", fontsize=12)

kap(0, 6, "önce")
kap(15, 8, "taş batırılınca", tas=True)
ax.plot([0, r], [H, H], color=KIRMIZI, lw=1.6); ax.text(r / 2, H + e + 0.2, "r = 5", ha="center", va="bottom", fontsize=12, color=KIRMIZI)
ax.set_xlim(-r - 0.5, 15 + r + 3.5); ax.set_ylim(-e - 2.5, H + e + 1.8)
kaydet(fig, __file__)
