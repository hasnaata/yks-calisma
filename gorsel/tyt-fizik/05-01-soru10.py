import sys; sys.path.insert(0, "tools")
from cizim import *

# Alıştırma Soru 10: hazneleri özdeş, kılcal boruları farklı iki termometre (başlangıç seviyeleri eşit).
fig, ax = sekil(4.0, 4.4)
ax.axis("off"); ax.set_aspect("equal")

def termometre(x, en, y, ad, adim):
    ax.add_patch(patches.Rectangle((x - en / 2 - 0.08, 0.6), en + 0.16, 6.6, facecolor="white", edgecolor=SOLUK, lw=1.4, zorder=1))
    ax.add_patch(patches.Circle((x, 0.3), 0.55, facecolor=KIRMIZI, edgecolor=SOLUK, lw=1.4, zorder=2))
    ax.add_patch(patches.Rectangle((x - en / 2, 0.6), en, y - 0.6, color=KIRMIZI, zorder=3))
    # Bölme aralığı kesitle ters orantılı: ince boruda bölmeler daha seyrek.
    for k in np.concatenate([np.arange(y, 7.01, adim), np.arange(y - adim, 0.95, -adim)]):
        ax.plot([x + en / 2 + 0.08, x + en / 2 + 0.25], [k, k], color=SOLUK, lw=1, zorder=4)
    ax.text(x, -0.55, ad, ha="center", va="top", fontsize=14, fontweight="bold")

termometre(1.2, 0.12, 2.0, "K", 1.2)
termometre(3.6, 0.48, 2.0, "L", 0.3)
ax.set_xlim(0, 4.6); ax.set_ylim(-1.2, 7.5)
kaydet(fig, __file__)
