import sys; sys.path.insert(0, "tools")
from cizim import *

ulkeler = ["K", "L", "M", "N"]
calisan = [42, 3, 25, 64]
katki = [18, 1, 9, 31]

fig, ax = sekil(6, 3.8)
x = np.arange(len(ulkeler))
g = 0.36
b1 = ax.bar(x - g / 2, calisan, g, color=MAVI, label="Birincil faaliyette çalışanların oranı")
b2 = ax.bar(x + g / 2, katki, g, color=SARI, label="Birincil faaliyetin ekonomiye katkısı")
for cubuk, d in zip(list(b1) + list(b2), calisan + katki):
    ax.text(cubuk.get_x() + cubuk.get_width() / 2, d + 1.2, str(d), ha="center", va="bottom", fontsize=12)
ax.set_xticks(x, [f"{u} ülkesi" for u in ulkeler])
ax.set_ylim(0, 80)
ax.set_yticks(range(0, 81, 20))
ax.set_ylabel("Oran (%)")
for s in ("top", "right"): ax.spines[s].set_visible(False)
ax.grid(True, axis="y", color=CIZGI, linewidth=0.6, alpha=0.7)
ax.set_axisbelow(True)
ax.legend(loc="upper left", frameon=False, fontsize=11)
kaydet(fig, __file__)
