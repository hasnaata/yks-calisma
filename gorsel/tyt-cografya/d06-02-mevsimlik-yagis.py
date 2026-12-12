import sys; sys.path.insert(0, "tools")
from cizim import *

istasyonlar = ["K", "L", "M", "N", "P"]
# mevsimlik yağış (mm): kış, ilkbahar, yaz, sonbahar
veri = {
    "K": [380, 120, 15, 260],
    "L": [90, 140, 50, 80],
    "M": [80, 150, 170, 90],
    "N": [520, 330, 400, 700],
    "P": [420, 150, 25, 480],
}
mevsimler = ["Kış", "İlkbahar", "Yaz", "Sonbahar"]
renkler = [MAVI, YESIL, KIRMIZI, SARI]

fig, ax = sekil(6.3, 4)
x = np.arange(len(istasyonlar))
w = 0.2
for i, (m, r) in enumerate(zip(mevsimler, renkler)):
    ax.bar(x + (i - 1.5) * w, [veri[s][i] for s in istasyonlar], w, color=r, label=m)
ax.set_xticks(x)
ax.set_xticklabels(istasyonlar, fontsize=14, color=YAZI)
ax.set_ylabel("Yağış (mm)")
ax.set_ylim(0, 800)
ax.set_yticks(range(0, 801, 100))
for s in ("top", "right"): ax.spines[s].set_visible(False)
ax.grid(True, axis="y", color=CIZGI, linewidth=0.6, alpha=0.7)
ax.set_axisbelow(True)
ax.legend(ncol=4, loc="upper center", bbox_to_anchor=(0.5, 1.13), frameon=False, fontsize=11)
kaydet(fig, __file__)
