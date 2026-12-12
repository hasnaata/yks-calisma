import sys; sys.path.insert(0, "tools")
from cizim import *

# 16 m'den bırakılan top her sıçramada önceki yüksekliğin 3/4'ü kadar yükselir: 12 m, 9 m.
fig, ax = sekil(6, 3.9)
ax.axis("off")
ax.plot([-0.6, 11.3], [0, 0], color=SOLUK, lw=2)
ax.plot([0, 0], [16, 0], color=MAVI, lw=2.2)
nokta(ax, 0, 16, renk=MAVI)
x0 = 0
genislik = [4.2, 3.6]
for h, w in zip([12, 9], genislik):
    x = np.linspace(x0, x0 + w, 200)
    ax.plot(x, h * (1 - ((x - x0 - w / 2) / (w / 2)) ** 2), color=MAVI, lw=2.2)
    ax.plot([x0 + w / 2] * 2, [0, h], "--", color=SARI, lw=1.4)
    ax.text(x0 + w / 2 + 0.15, h / 2, f"{h} m", color=SARI, fontsize=12, va="center")
    x0 += w
# son kısmi yay
w = 3.0; x = np.linspace(x0, x0 + w / 2, 100)
ax.plot(x, 6.75 * (1 - ((x - x0 - w / 2) / (w / 2)) ** 2), ":", color=MAVI, lw=2)
ax.text(-0.2, 8, "16 m", color=SARI, fontsize=12, va="center", ha="right")
for i, xc in enumerate([0, 4.2, 7.8], start=1):
    ax.plot(xc, 0, "o", color=KIRMIZI, markersize=7, zorder=5)
    ax.text(xc, -0.8, f"{i}. çarpma", ha="center", va="top", fontsize=11, color=KIRMIZI)
ax.set_xlim(-2.2, 11.4); ax.set_ylim(-2.6, 17)
kaydet(fig, __file__)
