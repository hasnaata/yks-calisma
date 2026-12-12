import sys; sys.path.insert(0, "tools")
from cizim import *

aylar = ["O", "Ş", "M", "N", "M", "H", "T", "A", "E", "E", "K", "A"]
duzenli = [85, 70, 75, 70, 75, 80, 85, 90, 80, 95, 95, 90]
duzensiz = [170, 130, 90, 45, 25, 8, 3, 3, 12, 60, 120, 180]
fig, axs = plt.subplots(1, 2, figsize=(6.4, 3.4), sharey=True)
for ax, veri, ad, renk in ((axs[0], duzenli, "Düzenli rejim", YESIL), (axs[1], duzensiz, "Düzensiz rejim", KIRMIZI)):
    ax.bar(range(12), veri, color=renk, width=0.7)
    ax.set_xticks(range(12)); ax.set_xticklabels(aylar, fontsize=10)
    ax.set_title(ad, color=renk, fontsize=13)
    ax.set_ylim(0, 200)
    for s in ("top", "right"): ax.spines[s].set_visible(False)
    print(ad, sum(veri))
axs[0].set_ylabel("Yağış (mm)")
fig.tight_layout()
kaydet(fig, __file__)
