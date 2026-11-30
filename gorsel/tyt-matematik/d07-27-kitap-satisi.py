import sys; sys.path.insert(0, "tools")
from cizim import *

# Deneme 7, soru 27: kitap fuarında bir standın günlere göre roman ve şiir kitabı satışları.
gun = ["Çarşamba", "Perşembe", "Cuma", "Cumartesi", "Pazar"]
roman = [30, 45, 40, 70, 45]
siir = [50, 30, 45, 40, 75]
fig, ax = sekil(6, 3.8)
x = np.arange(5); w = 0.36
ax.bar(x - w / 2, roman, width=w, color=MAVI, zorder=3, label="Roman")
ax.bar(x + w / 2, siir, width=w, color=SARI, zorder=3, label="Şiir")
for i in range(5):
    ax.text(i - w / 2, roman[i] + 1.2, str(roman[i]), ha="center", va="bottom", fontsize=11.5, color=YAZI)
    ax.text(i + w / 2, siir[i] + 1.2, str(siir[i]), ha="center", va="bottom", fontsize=11.5, color=YAZI)
ax.set_xticks(x); ax.set_xticklabels(gun, fontsize=10.5)
ax.set_ylim(0, 90); ax.set_yticks(range(0, 91, 10))
ax.set_ylabel("Satılan kitap sayısı")
for s in ("top", "right"): ax.spines[s].set_visible(False)
ax.grid(True, axis="y", color=CIZGI, linewidth=0.6, alpha=0.7, zorder=0)
ax.legend(frameon=False, fontsize=11, loc="upper left", ncol=2)
kaydet(fig, __file__)
