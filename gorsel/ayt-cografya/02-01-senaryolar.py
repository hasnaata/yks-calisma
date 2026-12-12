import sys; sys.path.insert(0, "tools")
from cizim import *

# TÜİK senaryoları, 2075 tahmini: yaş gruplarının oranı (%) ve toplam nüfus (MEBİ konu özeti)
adlar = ["1. senaryo\n140,7 milyon", "2. senaryo\n119,3 milyon", "3. senaryo\n89,2 milyon"]
genc = [25.5, 21.4, 14.6]; yetiskin = [57.0, 57.9, 57.7]; yasli = [17.5, 20.7, 27.7]
fig, ax = sekil(6.4, 3.6)
y = np.arange(3)[::-1]
sol = np.zeros(3)
for veri, renk, ad in ((genc, YESIL, "0–14 yaş"), (yetiskin, "#9fb6d6", "15–64 yaş"), (yasli, KIRMIZI, "65 yaş ve üstü")):
    ax.barh(y, veri, left=sol, color=renk, height=0.6, label=ad)
    for yi, s, v in zip(y, sol, veri):
        ax.text(s + v / 2, yi, f"%{v:.1f}".replace(".", ","), ha="center", va="center", fontsize=11,
                color="white" if renk != "#9fb6d6" else YAZI)
    sol += np.array(veri)
ax.set_yticks(y); ax.set_yticklabels(adlar, fontsize=11)
ax.set_xlim(0, 100); ax.set_xticks([])
for s in ("top", "right", "bottom"): ax.spines[s].set_visible(False)
ax.legend(loc="upper center", bbox_to_anchor=(0.5, 1.17), ncol=3, frameon=False, fontsize=11, handlelength=1.2)
print(sol)
kaydet(fig, __file__)
