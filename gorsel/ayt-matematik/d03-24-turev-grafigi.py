import sys; sys.path.insert(0, "tools")
from cizim import *

# Deneme 3, Soru 24: f'(x) = −(x + 3)(x + 1)(x − 4)/4; f' grafiği x eksenini yalnızca −3, −1 ve 4'te kesiyor.
fig, ax = sekil(5.6, 4.2)
eksenler(ax, x=(-4.3, 5.2), y=(-5.4, 8.6))
ax.set_xticks([-3, -1, 4]); ax.set_xticklabels(["", "", ""])
ax.text(-3.2, -0.3, "−3", ha="right", va="top", color=SOLUK, fontsize=13)
ax.text(-0.8, 0.35, "−1", ha="left", va="bottom", color=SOLUK, fontsize=13)
ax.text(4.2, 0.35, "4", ha="left", va="bottom", color=SOLUK, fontsize=13)
ax.set_yticks([]); ax.set_yticklabels([])
x = np.linspace(-3.62, 4.45, 400); ax.plot(x, -(x + 3) * (x + 1) * (x - 4) / 4, color=SARI)
for k in (-3, -1, 4):
    nokta(ax, k, 0, renk=SARI)
ax.text(-4.1, 7.4, "y = f′(x)", color=SARI, fontsize=13, ha="left")
kaydet(fig, __file__)
