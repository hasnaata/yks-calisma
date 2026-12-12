import sys; sys.path.insert(0, "tools")
from cizim import *

# Deneme 9, soru 2: K ve L ülkelerinde nüfusun yaş gruplarına dağılımı (varsayımsal veri)
gruplar = ["0–14 yaş", "15–64 yaş", "65 yaş ve üstü"]
K = [43, 54, 3]
L = [12, 60, 28]

fig, ax = sekil(6, 3.8)
x = np.arange(3); w = 0.36
for kaydir, deger, renk, ad in ((-w/2, K, SARI, "K ülkesi"), (w/2, L, MAVI, "L ülkesi")):
    ax.bar(x + kaydir, deger, w, color=renk, label=ad)
    for i, d in enumerate(deger):
        ax.text(x[i] + kaydir, d + 1.5, f"%{d}", ha="center", va="bottom", fontsize=11)
ax.set_xticks(x, gruplar)
ax.set_ylim(0, 72); ax.set_yticks([0, 20, 40, 60])
ax.set_ylabel("Toplam nüfus içindeki pay (%)", fontsize=11)
ax.grid(True, axis="y", color=CIZGI, linewidth=0.6, alpha=0.7); ax.set_axisbelow(True)
for s in ("top", "right"): ax.spines[s].set_visible(False)
ax.legend(loc="upper right", frameon=False, fontsize=11)
fig.tight_layout()
kaydet(fig, __file__)
