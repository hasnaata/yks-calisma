import sys; sys.path.insert(0, "tools")
from cizim import *

# Deneme 1, Soru 6: şarj doğrusal azalıyor; (0, 90) ve (4, 60). Eğim −7,5 %/saat; %15'e t = 10'da iner.
fig, ax = sekil(6, 3.8)
t = np.linspace(0, 8, 50); ax.plot(t, 90 - 7.5 * t, color=MAVI, zorder=3)
nokta(ax, 0, 90, renk=MAVI); nokta(ax, 4, 60, renk=MAVI)
ax.plot([0, 4], [60, 60], ":", color=SOLUK, lw=1.2); ax.plot([4, 4], [0, 60], ":", color=SOLUK, lw=1.2)
ax.set_xlim(0, 9); ax.set_ylim(0, 100)
ax.set_xticks(range(0, 9)); ax.set_yticks([0, 30, 60, 90])
for s in ("top", "right"): ax.spines[s].set_visible(False)
ax.grid(True, color=CIZGI, linewidth=0.6, alpha=0.7); ax.set_axisbelow(True)
ax.set_xlabel("Süre (saat)"); ax.set_ylabel("Şarj düzeyi (%)")
kaydet(fig, __file__)
