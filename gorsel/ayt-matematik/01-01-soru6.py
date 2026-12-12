import sys; sys.path.insert(0, "tools")
from cizim import *

# Depoda 40 L; 250 km'de 20 L (0,08 L/km). 250. km'de depo 50 L'ye tamamlanıyor, sonra aynı hızla: 500 km'de 30 L.
# Aynı hızla devam ederse 50 L 625 km yeter: depo 875. km'de biter.
fig, ax = sekil(5.8, 3.8)
eksenler(ax, x=(0, 620), y=(0, 58))
ax.set_xticks([50, 100, 150, 200, 250, 300, 350, 400, 450, 500]); ax.set_xticklabels(["", "", "", "", "250", "", "", "", "", "500"])
ax.set_yticks([10, 20, 30, 40, 50]); ax.set_yticklabels(["10", "20", "30", "40", "50"])
ax.plot([0, 250], [40, 20], color=MAVI); ax.plot([250, 500], [50, 30], color=MAVI)
ax.plot([250, 250], [20, 50], "--", color=MAVI, lw=1.2)
ax.plot([250, 250], [0, 20], ":", color=SOLUK, lw=1.2); ax.plot([500, 500], [0, 30], ":", color=SOLUK, lw=1.2)
nokta(ax, 0, 40, renk=MAVI); nokta(ax, 250, 20, renk=MAVI, dolu=False); nokta(ax, 250, 50, renk=MAVI); nokta(ax, 500, 30, renk=MAVI)
ax.text(618, 2, "yol (km)", ha="right", fontsize=12, color=SOLUK)
ax.text(12, 55, "yakıt (L)", fontsize=12, color=SOLUK)
kaydet(fig, __file__)
