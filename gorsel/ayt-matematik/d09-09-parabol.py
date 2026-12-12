import sys; sys.path.insert(0, "tools")
from cizim import *

# Deneme 9, Soru 9: f(x) = x² − 6x + 5 = (x − 3)² − 4; tepe T(3, −4), y eksenini 5'te keser.
# f(x) = m'nin iki farklı pozitif kökü: −4 < m < 5 -> 8 tam sayı.
fig, ax = sekil(5, 4.6)
eksenler(ax, x=(-1.5, 7), y=(-5.5, 9), izgara=False)
ax.set_xticks([]); ax.set_yticks([])
x = np.linspace(-0.6, 6.6, 300)
ax.plot(x, (x - 3) ** 2 - 4, color=MAVI)
nokta(ax, 0, 5); nokta(ax, 3, -4)
ax.plot([3, 3], [0, -4], ":", color=SOLUK, lw=1.1); ax.plot([0, 3], [-4, -4], ":", color=SOLUK, lw=1.1)
ax.text(-0.2, 5.0, "5", ha="right", va="center")
ax.text(3.0, 0.35, "3", ha="center", va="bottom")
ax.text(-0.2, -4.0, "−4", ha="right", va="center")
ax.text(3.3, -4.6, "T", ha="left", va="center")
ax.text(-0.15, -0.35, "O", ha="right", va="top", color=SOLUK)
ax.text(3.9, 7.5, "y = f(x)", color=MAVI, fontsize=12)
kaydet(fig, __file__)
