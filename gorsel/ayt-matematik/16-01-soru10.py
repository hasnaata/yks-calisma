import sys; sys.path.insert(0, "tools")
from cizim import *

# Soru 10: a_n = n² − 6n + 8 dizisinin ilk 6 terimi: 3, 0, −1, 0, 3, 8 (yalnızca noktalar).
fig, ax = sekil(5.4, 4.0)
eksenler(ax, x=(0, 7), y=(-2.6, 9))
for t in list(ax.texts): t.remove()
for n in range(1, 7):
    nokta(ax, n, n * n - 6 * n + 8, renk=MAVI)
ax.set_xticks(range(1, 7)); ax.set_xticklabels([])
for n in range(1, 7): ax.text(n, -2.2, str(n), ha="center", va="center", color=SOLUK, fontsize=13)
ax.set_yticks([-1, 1, 2, 3, 4, 5, 6, 7, 8])
ax.set_yticklabels(["−1", "", "", "3", "", "", "", "", "8"])
ax.text(7.25, 0, "n", ha="left", va="center", fontsize=12, color=SOLUK)
ax.text(0, 9.5, "$a_n$", ha="center", fontsize=12, color=SOLUK)
kaydet(fig, __file__)
