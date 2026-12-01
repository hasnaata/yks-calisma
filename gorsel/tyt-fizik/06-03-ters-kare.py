import sys; sys.path.insert(0, "tools")
from cizim import *

fig, ax = sekil(5.6, 3.8)
d = np.linspace(0.62, 3.4, 300)
ax.plot(d, 1 / d**2, color=MAVI)
for x in (1, 2, 3):
    y = 1 / x**2
    ax.plot([x, x], [0, y], color=CIZGI, lw=1, ls="--"); ax.plot([0, x], [y, y], color=CIZGI, lw=1, ls="--")
    ax.plot(x, y, "o", color=KIRMIZI, markersize=7, zorder=5)
ax.set_xlim(0, 3.6); ax.set_ylim(0, 1.35)
ax.set_xticks([1, 2, 3]); ax.set_xticklabels(["d", "2d", "3d"])
ax.set_yticks([1 / 9, 1 / 4, 1]); ax.set_yticklabels([r"$\frac{F}{9}$", r"$\frac{F}{4}$", "F"], fontsize=14)
for s in ("top", "right"): ax.spines[s].set_visible(False)
ax.set_xlabel("Yükler arası uzaklık"); ax.set_ylabel("Elektriksel kuvvet")
ax.text(1.12, 1.0, "Uzaklık 2 katı → kuvvet 4'te 1", fontsize=11.5, color=SOLUK, va="center")
kaydet(fig, __file__)
