import sys; sys.path.insert(0, "tools")
from cizim import *

# Deneme 4, Soru 25: f'(x) = (x + 1)(x - 3)(x - 5)^2 / 12 ; x eksenini -1 ve 3'te keser, 5'te teğet.
t = np.linspace(-1.75, 6.15, 400)
y = (t + 1) * (t - 3) * (t - 5) ** 2 / 12
fig, ax = sekil(5.8, 4.0)
eksenler(ax, x=(-2.2, 6.8), y=(-7.2, 5.0), izgara=False)
ax.set_xticks([]); ax.set_yticks([])
ax.plot(t, y, color=SARI)
for k in (-1, 3, 5):
    nokta(ax, k, 0, renk=YAZI)
    ax.text(k - (0.15 if k == -1 else 0), -0.35, str(k).replace("-", "−"), ha="right" if k == -1 else "center", va="top")
ax.text(-0.15, -0.3, "0", ha="right", va="top", color=SOLUK)
ax.text(5.55, 3.2, "y = f′(x)", color=SARI, ha="left", fontsize=12)
kaydet(fig, __file__)
