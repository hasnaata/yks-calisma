import sys; sys.path.insert(0, "tools")
from cizim import *

# Çalışan nüfusun sektörlere dağılımı (%): Dünya 2021 (BM), Türkiye 2022 (TÜİK).
sektor = ["Tarım", "Sanayi", "Hizmet"]
dunya = [26.5, 23.1, 50.4]; turkiye = [15.8, 27.7, 56.5]
x = np.arange(3); w = 0.36
fig, ax = sekil(6.0, 3.4)
for dx, veri, renk, ad in ((-w / 2, dunya, SOLUK, "Dünya (2021)"), (w / 2, turkiye, MAVI, "Türkiye (2022)")):
    cub = ax.bar(x + dx, veri, w, color=renk, label=ad)
    for xi, v in zip(x + dx, veri):
        ax.text(xi, v + 1, f"%{v:g}".replace(".", ","), ha="center", va="bottom", fontsize=10.5, color=renk)
ax.set_xticks(x); ax.set_xticklabels(sektor)
ax.set_ylim(0, 65); ax.set_yticks([0, 20, 40, 60]); ax.set_ylabel("Çalışanların payı (%)")
for s in ("top", "right"): ax.spines[s].set_visible(False)
ax.legend(frameon=False, fontsize=11, loc="upper left")
kaydet(fig, __file__)
