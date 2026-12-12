import sys; sys.path.insert(0, "tools")
from cizim import *

# Deneme 10, Soru 40: yarıçapı 6 olan yarım kürenin dik kesiti; içinden oyulan koninin kesiti (taban yarıçapı 6, yükseklik 6).
r = 6.0
th = np.linspace(0, np.pi, 300)
fig, ax = sekil(5.4, 3.4)
ax.set_aspect("equal"); ax.axis("off")
ax.fill(r * np.cos(th), r * np.sin(th), color=SARI_ACIK)
ax.fill([-r, 0, r], [0, r, 0], color="white")
ax.plot(r * np.cos(th), r * np.sin(th), color=YAZI, lw=2)
ax.plot([-r, r], [0, 0], color=YAZI, lw=2)
ax.plot([-r, 0, r], [0, r, 0], color=KIRMIZI, lw=1.8, ls="--")
ax.plot([0, 0], [0, r], color=SOLUK, lw=1.2, ls=":")
nokta(ax, 0, 0); nokta(ax, 0, r)
ax.text(0, -0.4, "O", ha="center", va="top")
ax.text(0.15, r + 0.3, "T", ha="left", va="bottom")
ax.text(r / 2, -0.4, "6", ha="center", va="top")
ax.set_xlim(-r - 0.6, r + 0.6); ax.set_ylim(-1.3, r + 1.0)
kaydet(fig, __file__)
