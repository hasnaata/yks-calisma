import sys; sys.path.insert(0, "tools")
from cizim import *

# a_n = 12/n dizisinin ilk 8 terimi: noktalar. Kesikli eğri y = 12/x (x > 0) yalnızca karşılaştırma için.
fig, ax = sekil(5.8, 3.9)
eksenler(ax, x=(0, 9), y=(0, 13.5))
for t in list(ax.texts): t.remove()
x = np.linspace(0.85, 8.8, 300)
ax.plot(x, 12 / x, "--", color=CIZGI, lw=1.6)
for n in range(1, 9):
    nokta(ax, n, 12 / n, renk=MAVI)
ax.set_xticks(range(1, 9)); ax.set_yticks([2, 4, 6, 8, 10, 12])
kutu = dict(facecolor="white", edgecolor="none", pad=1.2, alpha=0.9)
ax.text(1.2, 12.1, "$(1,\\ 12)$", color=MAVI, fontsize=12, bbox=kutu)
ax.text(2.2, 6.3, "$(2,\\ 6)$", color=MAVI, fontsize=12, bbox=kutu)
ax.text(3.2, 4.3, "$(3,\\ 4)$", color=MAVI, fontsize=12, bbox=kutu)
ax.text(9.3, 0, "n", ha="left", va="center", fontsize=12, color=SOLUK)
ax.text(0, 14.1, "$a_n$", ha="center", fontsize=12, color=SOLUK)
kaydet(fig, __file__)
