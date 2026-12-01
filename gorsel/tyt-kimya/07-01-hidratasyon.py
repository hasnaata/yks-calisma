import sys; sys.path.insert(0, "tools")
from cizim import *

# Hidratasyon: Na+ çevresinde suyun O (δ−) ucu, Cl− çevresinde H (δ+) uçları
fig, ax = sekil(6.4, 3.4)
ax.axis("off"); ax.set_aspect("equal"); ax.set_xlim(-3.4, 11.4); ax.set_ylim(-3.9, 3.6)
def su(cx, cy, yon_iyon, o_iceride):
    # yon_iyon: su molekülünden iyona doğru açı (radyan)
    if o_iceride:   # O iyona dönük, H'ler dışarıda
        ox, oy = cx, cy
        for d in (+0.92, -0.92):
            a = yon_iyon + np.pi + d
            ax.add_patch(patches.Circle((ox + 0.5 * np.cos(a), oy + 0.5 * np.sin(a)), 0.22, fc="white", ec=SOLUK, lw=1.1, zorder=3))
        ax.add_patch(patches.Circle((ox, oy), 0.38, fc=KIRMIZI_ACIK, ec=KIRMIZI, lw=1.3, zorder=4))
    else:           # bir H iyona dönük
        hx, hy = cx, cy
        ax.add_patch(patches.Circle((hx, hy), 0.22, fc="white", ec=SOLUK, lw=1.1, zorder=4))
        ox, oy = hx - 0.55 * np.cos(yon_iyon), hy - 0.55 * np.sin(yon_iyon)
        ax.add_patch(patches.Circle((ox, oy), 0.38, fc=KIRMIZI_ACIK, ec=KIRMIZI, lw=1.3, zorder=3))
        a = np.arctan2(hy - oy, hx - ox) + 1.82
        ax.add_patch(patches.Circle((ox + 0.5 * np.cos(a), oy + 0.5 * np.sin(a)), 0.22, fc="white", ec=SOLUK, lw=1.1, zorder=4))
for (x0, iyon, r, fc, ec, o_ic, ad) in ((0, "Na$^+$", 0.68, MAVI_ACIK, MAVI, True, "O ucu (δ−) iyona dönük"),
                                        (8, "Cl$^-$", 0.8, YESIL_ACIK, YESIL, False, "H ucu (δ+) iyona dönük")):
    ax.add_patch(patches.Circle((x0, 0), r, fc=fc, ec=ec, lw=1.8, zorder=5))
    ax.text(x0, 0, iyon, ha="center", va="center", fontsize=12, fontweight="bold", color=ec, zorder=6)
    R = r + (0.95 if o_ic else 0.32)
    for k in range(6):
        a = np.radians(90 + 60 * k)
        su(x0 + R * np.cos(a), R * np.sin(a), a + np.pi, o_ic)
    ax.text(x0, -3.0, ad, ha="center", va="center", fontsize=11.5, color=SOLUK)
# lejant
ax.add_patch(patches.Circle((2.9, 3.1), 0.25, fc=KIRMIZI_ACIK, ec=KIRMIZI, lw=1.2)); ax.text(3.3, 3.1, "O", va="center", fontsize=11)
ax.add_patch(patches.Circle((4.3, 3.1), 0.17, fc="white", ec=SOLUK, lw=1.1)); ax.text(4.6, 3.1, "H", va="center", fontsize=11)
kaydet(fig, __file__)
