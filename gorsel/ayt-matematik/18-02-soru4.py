import sys; sys.path.insert(0, "tools")
from cizim import *

# Tanım aralığı (−4, 5). x = −2,5'te düzgün tepe (türevli). x = −1'de sıçrama, x = 1'de kırılma (sivri köşe),
# x = 3'te delik: limit 0, f(3) = 2.
fig, ax = sekil(6.0, 3.8)
eksenler(ax, x=(-4.5, 5.6), y=(-2.6, 3.8))
ax.set_xticks(range(-4, 6)); ax.set_xticklabels(["−4", "", "", "−1", "", "1", "", "3", "", "5"])
ax.set_yticks(range(-2, 4)); ax.set_yticklabels(["", "", "", "", "2", ""])
x = np.linspace(-4, -1, 80); ax.plot(x, -(x + 2.5)**2 / 2 + 3, color=MAVI)
ax.plot([-1, 1], [-1, 2], color=MAVI)
x = np.linspace(1, 5, 80); ax.plot(x, 2 - (x - 1), color=MAVI)
nokta(ax, -4, -(-1.5)**2 / 2 + 3, renk=MAVI, dolu=False)
nokta(ax, -1, -(1.5)**2 / 2 + 3, renk=MAVI, dolu=False)
nokta(ax, -1, -1, renk=MAVI)
nokta(ax, 3, 0, renk=MAVI, dolu=False); nokta(ax, 3, 2, renk=MAVI)
nokta(ax, 5, -2, renk=MAVI, dolu=False)
kutu = dict(facecolor="white", edgecolor="none", pad=1.2, alpha=0.9)
ax.text(1.8, 2.9, "y = f(x)", color=MAVI, fontsize=12, bbox=kutu)
kaydet(fig, __file__)
