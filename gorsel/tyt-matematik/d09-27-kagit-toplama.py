import sys; sys.path.insert(0, "tools")
from cizim import *

# Deneme 9, soru 27: geri dönüşüm kampanyasında sınıfların topladığı atık kâğıt (kg).
sinif = ["9-A", "9-B", "10-A", "10-B", "11-A"]
kg = [48, 62, 35, 74, 56]
fig, ax = sekil(6, 3.6)
x = np.arange(len(sinif))
ax.bar(x, kg, width=0.55, color=YESIL, zorder=3)
for i, v in enumerate(kg):
    ax.text(i, v + 1.5, str(v), ha="center", va="bottom", fontsize=12, color=YAZI)
ax.set_xticks(x); ax.set_xticklabels(sinif)
ax.set_ylim(0, 90); ax.set_yticks(range(0, 91, 15))
ax.set_ylabel("Toplanan kâğıt (kg)")
ax.set_xlabel("Sınıf")
for s in ("top", "right"): ax.spines[s].set_visible(False)
ax.grid(True, axis="y", color=CIZGI, linewidth=0.6, alpha=0.7, zorder=0)
kaydet(fig, __file__)
