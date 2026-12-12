import sys; sys.path.insert(0, "tools")
from cizim import *

# a_n = 12 + (n − 1)·3 = 3n + 9: terimler 12, 15, 18, 21, 24, 27. Noktalar bir doğru üzerinde, eğim d = 3.
fig, ax = sekil(5.8, 4.2)
eksenler(ax, x=(0, 7.2), y=(0, 31), izgara=True)
for t in list(ax.texts): t.remove()  # x, y yerine n ve aₙ yazılacak
ax.set_xticks(range(1, 7)); ax.set_yticks([3, 6, 9, 12, 15, 18, 21, 24, 27, 30])
ax.set_yticklabels(["", "", "", "12", "", "18", "", "24", "", "30"])
xs = np.linspace(0.6, 6.6, 20)
ax.plot(xs, 3 * xs + 9, "--", color=MAVI, lw=1.3, alpha=0.6)
for n in range(1, 7):
    nokta(ax, n, 3 * n + 9, renk=MAVI)
kutu = dict(facecolor="white", edgecolor="none", pad=1.2, alpha=0.9)
for n in (2, 4):
    y = 3 * n + 9
    ax.plot([n, n + 1], [y, y], color=SARI, lw=1.8)
    ax.plot([n + 1, n + 1], [y, y + 3], color=SARI, lw=1.8)
    ax.text(n + 1.1, y + 1.0, "+3", color=SARI, fontsize=12, bbox=kutu)
    ax.text(n + 0.5, y - 2.2, "1", color=SARI, fontsize=11, ha="center")
ax.text(1.15, 9.2, "a₁ = 12", color=MAVI, fontsize=12, bbox=kutu)
ax.text(5.9, 29.2, "a₆ = 27", color=MAVI, fontsize=12, ha="right", bbox=kutu)
ax.text(7.35, 0, "n", va="center", fontsize=13)
ax.text(0, 32.2, "aₙ", ha="center", fontsize=13)
kaydet(fig, __file__)
