import sys; sys.path.insert(0, "tools")
from cizim import *

fig, ax = sekil(6.4, 3.6)
ax.axis("off"); ax.set_aspect("equal")
ax.set_xlim(-0.2, 13.6); ax.set_ylim(-0.9, 6.4)

def terazi(x0, egim, baslik, renk, renk_acik, alt):
    # ayak ve direk
    ax.add_patch(patches.Rectangle((x0 - 0.9, 0), 1.8, 0.25, color=SOLUK))
    ax.plot([x0, x0], [0.25, 4.2], color=SOLUK, lw=3)
    # kol
    L = 2.4
    dy = L * np.sin(np.radians(egim))
    dx = L * np.cos(np.radians(egim))
    sol = (x0 - dx, 4.2 + dy); sag = (x0 + dx, 4.2 - dy)
    ax.plot([sol[0], sag[0]], [sol[1], sag[1]], color=YAZI, lw=3)
    ax.plot(x0, 4.2, "o", color=YAZI, markersize=7)
    for (px, py), icerik in ((sol, "mal"), (sag, "agirlik")):
        kefe_y = py - 1.8
        ax.plot([px, px - 0.8], [py, kefe_y], color=SOLUK, lw=1.2)
        ax.plot([px, px + 0.8], [py, kefe_y], color=SOLUK, lw=1.2)
        ax.add_patch(patches.Wedge((px, kefe_y), 0.9, 180, 360, color=renk_acik, ec=renk, lw=1.5))
        if icerik == "agirlik":
            ax.add_patch(patches.Rectangle((px - 0.5, kefe_y), 1.0, 0.55, color=renk))
            ax.text(px, kefe_y + 0.27, "1 kg", ha="center", va="center", color="white", fontsize=10)
        else:
            n = 3 if egim == 0 else 2
            for i in range(n):
                ax.add_patch(patches.Circle((px - 0.3 * (n - 1) + 0.6 * i, kefe_y + 0.25), 0.25, color=SARI_ACIK, ec=SARI, lw=1.2))
    ax.text(x0, 5.75, baslik, ha="center", va="center", fontsize=13, color=renk, fontweight="bold")
    ax.text(x0, -0.5, alt, ha="center", va="center", fontsize=11, color=YAZI)

terazi(3.1, 0, "Alırken: tam ölçer", YESIL, YESIL_ACIK, "Mal ile ağırlık denk")
terazi(10.1, 12, "Verirken: eksiltir", KIRMIZI, KIRMIZI_ACIK, "Mal, ağırlıktan hafif")

kaydet(fig, __file__)
