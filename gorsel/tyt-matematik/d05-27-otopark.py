import sys; sys.path.insert(0, "tools")
from cizim import *

# Deneme 5, soru 27: otoparka saat dilimlerine göre giren ve çıkan araç sayıları.
dilim = ["08.00–09.00", "09.00–10.00", "10.00–11.00", "11.00–12.00"]
giren = [50, 40, 25, 30]
cikan = [10, 15, 30, 20]
fig, ax = sekil(6, 3.8)
x = np.arange(4); w = 0.36
ax.bar(x - w / 2, giren, width=w, color=MAVI, zorder=3, label="Giren araç")
ax.bar(x + w / 2, cikan, width=w, color="#f2b632", edgecolor=SARI, linewidth=1.4, zorder=3, label="Çıkan araç")   # sarı dolgu, koyu kenar
for i in range(4):
    ax.text(i - w / 2, giren[i] + 1.2, str(giren[i]), ha="center", va="bottom", fontsize=12, color=YAZI)
    ax.text(i + w / 2, cikan[i] + 1.2, str(cikan[i]), ha="center", va="bottom", fontsize=12, color=YAZI)
ax.set_xticks(x); ax.set_xticklabels(dilim, fontsize=10.5)
ax.set_ylim(0, 60); ax.set_yticks(range(0, 61, 10))
ax.set_ylabel("Araç sayısı")
for s in ("top", "right"): ax.spines[s].set_visible(False)
ax.grid(True, axis="y", color=CIZGI, linewidth=0.6, alpha=0.7, zorder=0)
ax.legend(frameon=False, fontsize=11, loc="upper right")
kaydet(fig, __file__)
