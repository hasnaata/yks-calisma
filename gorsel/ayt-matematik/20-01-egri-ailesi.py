import sys; sys.path.insert(0, "tools")
from cizim import *

# f'(x) = 2x − 4 olan eğriler: y = x² − 4x + c, c = 1, 3, 5, 7.
# (1, 2) noktasından geçen c = 5: f(x) = x² − 4x + 5. x = 3'te hepsinin teğet eğimi 2.
fig, ax = sekil(5.8, 4.4)
eksenler(ax, x=(-0.8, 5.2), y=(-4.6, 9.2))
ax.set_xticks(range(0, 6)); ax.set_xticklabels(["", "1", "2", "3", "4", ""])
ax.set_yticks(range(-4, 10)); ax.set_yticklabels([])
xs = np.linspace(-0.4, 4.6, 200)
kutu = dict(facecolor="white", edgecolor="none", pad=1.2, alpha=0.9)
for c in (1, 3, 7):
    ax.plot(xs, xs**2 - 4 * xs + c, color=CIZGI, lw=1.8)
ax.plot(xs, xs**2 - 4 * xs + 5, color=MAVI, lw=2.6)
for c in (1, 3, 5, 7):
    y3 = 9 - 12 + c
    tx = np.array([2.5, 3.5]); ax.plot(tx, y3 + 2 * (tx - 3), color=SARI, lw=1.6, ls="--")
nokta(ax, 1, 2, renk=MAVI)
ax.text(0.85, 2.3, "(1, 2)", color=MAVI, fontsize=12, ha="right", bbox=kutu)
ax.text(4.65, 5.6, "c = 5", color=MAVI, fontsize=12, bbox=kutu)
ax.text(4.65, 7.8, "c = 7", color=SOLUK, fontsize=11, bbox=kutu)
ax.text(4.65, 3.4, "c = 3", color=SOLUK, fontsize=11, bbox=kutu)
ax.text(4.65, 1.4, "c = 1", color=SOLUK, fontsize=11, bbox=kutu)
ax.text(5.1, -4.15, "x = 3 noktasında teğetler paralel", color=SARI, fontsize=11, ha="right", bbox=kutu)
kaydet(fig, __file__)
