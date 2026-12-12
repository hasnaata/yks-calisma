import sys; sys.path.insert(0, "tools")
from cizim import *

# Alıştırma sorusu 9: iki ülkenin ihracatında ham madde ve işlenmiş ürün payı (varsayımsal veri)
fig, ax = sekil(6, 3.4)
ulke = ["K ülkesi", "L ülkesi"]
ham = [85, 10]; islenmis = [15, 90]
x = np.arange(2); w = 0.34
b1 = ax.bar(x - w/2, ham, w, color=SARI, label="Ham madde, yarı işlenmiş ürün")
b2 = ax.bar(x + w/2, islenmis, w, color=MAVI, label="İşlenmiş sanayi ürünü")
for b in list(b1) + list(b2):
    ax.text(b.get_x() + b.get_width()/2, b.get_height() + 2, f"%{b.get_height():.0f}", ha="center", va="bottom", fontsize=12)
ax.set_xticks(x, ulke)
ax.set_ylim(0, 110); ax.set_yticks([0, 25, 50, 75, 100])
ax.set_ylabel("İhracattaki pay (%)")
for s in ("top", "right"): ax.spines[s].set_visible(False)
ax.legend(loc="upper center", bbox_to_anchor=(0.5, -0.14), ncol=1, frameon=False, fontsize=11)
kaydet(fig, __file__)
