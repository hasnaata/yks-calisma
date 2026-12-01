import sys; sys.path.insert(0, "tools")
from cizim import *

# Soru 7: kareli düzlem; ayna x = 4, y = 0..1. Noktasal cisim S(1, 3). Görüntü (7, 3) = M.
fig, ax = sekil(5.4, 3.4)
ax.set_aspect("equal"); ax.axis("off")
for x in range(0, 10): ax.plot([x, x], [-0.5, 4.5], color=CIZGI, lw=0.6)
for y in np.arange(0.05, 1, 0.2): ax.plot([4.03, 4.2], [y, y + 0.12], color=MAVI, lw=1)
for y in range(0, 5): ax.plot([-0.5, 9.5], [y, y], color=CIZGI, lw=0.6)
ax.plot([4, 4], [0, 1], color=MAVI, lw=5, zorder=4)
ax.text(4.25, 0.5, "ayna", ha="left", va="center", fontsize=11, color=MAVI)
ax.plot(1, 3, "o", color=SARI, markersize=10, zorder=5); ax.text(1, 3.25, "S", ha="center", va="bottom", fontsize=13)
for (x, y, ad) in ((5, 3, "K"), (6, 3, "L"), (7, 3, "M"), (7, 1, "N"), (8, 3, "P")):
    nokta(ax, x, y, ""); ax.text(x, y + 0.25, ad, ha="center", va="bottom", fontsize=13)
ax.set_xlim(-0.6, 9.6); ax.set_ylim(-0.7, 4.6)
kaydet(fig, __file__)
