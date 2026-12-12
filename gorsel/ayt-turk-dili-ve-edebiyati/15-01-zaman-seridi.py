import sys; sys.path.insert(0, "tools")
from cizim import *

# Tanzimat ve Servetifünun hikâyesi: dönemler ve etkili akımlar (ölçekli zaman şeridi)
fig, ax = sekil(6.4, 2.6)
ax.set_xlim(1855, 1907); ax.set_ylim(-2.4, 1.9); ax.axis("off")
donemler = [(1860, 1876, MAVI, "Tanzimat\nI. Dönem", "romantizm"),
            (1876, 1896, SARI, "Tanzimat\nII. Dönem", "realizm,\nnatüralizm"),
            (1896, 1901, YESIL, "Servetifünun", "realizm")]
for a, b, renk, ad, akim in donemler:
    ax.add_patch(patches.Rectangle((a, -0.15), b - a, 0.3, color=renk, lw=0))
    ax.text((a + b) / 2, 0.35, ad, ha="center", va="bottom", fontsize=10.5, color=renk, fontweight="bold")
    ax.text((a + b) / 2, -0.4, akim, ha="center", va="top", fontsize=9.5, color=SOLUK,
            bbox=dict(facecolor="white", edgecolor="none", pad=1.5), zorder=3)
for yil in (1860, 1876, 1896, 1901):
    ax.plot([yil, yil], [-0.15, -1.55], color=CIZGI, lw=1, zorder=0)
    ax.text(yil, -1.65, str(yil), ha="center", va="top", fontsize=10.5, fontweight="bold")
kaydet(fig, __file__)
