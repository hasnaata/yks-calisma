import sys; sys.path.insert(0, "tools")
from cizim import *

# Soru 11: ince kenarlı mercek, f = 2 birim. Asal eksen üzerinde K (−6), N (−3), L (−1) noktaları. Işınlar çizilmez.
fig, ax = sekil(6.0, 2.2)
H = 1.5; yy = np.linspace(-H, H, 80); w = 0.28 * (1 - (yy / H) ** 2) + 0.03
ax.fill(np.r_[w, -w[::-1]], np.r_[yy, yy[::-1]], color=MAVI_ACIK, ec=MAVI, lw=1.8, zorder=2)
ax.plot([-6.8, 4.8], [0, 0], color=SOLUK, lw=1.2, ls=(0, (4, 3)), zorder=1)
for x, ad in ((-4, "2F"), (-2, "F"), (2, "F"), (4, "2F")):
    ax.plot(x, 0, "o", color=YAZI, markersize=5, zorder=5)
    ax.text(x, -0.22, ad, ha="center", va="top", fontsize=12, zorder=6)
ax.text(0.35, -0.22, "O", ha="left", va="top", fontsize=12, color=MAVI, zorder=6)
for x, ad in ((-6, "K"), (-3, "N"), (-1, "L")):
    ax.plot(x, 0, "o", color=KIRMIZI, markersize=6.5, zorder=5)
    ax.text(x, 0.22, ad, ha="center", va="bottom", fontsize=12.5, color=KIRMIZI, zorder=6)
ax.set_xlim(-7.0, 5.0); ax.set_ylim(-1.8, 1.8); ax.set_aspect("equal"); ax.axis("off")
kaydet(fig, __file__)
