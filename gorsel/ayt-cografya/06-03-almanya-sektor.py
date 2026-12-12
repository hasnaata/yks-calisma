import sys; sys.path.insert(0, "tools")
from cizim import *

# Almanya'da çalışan nüfusun sektörlere dağılımı (%), MEBİ konu özetindeki grafikten okunmuş yaklaşık değerler.
yillar = ["1850", "1880", "1890", "1900", "1910", "2022"]
tarim  = [55, 48, 43, 38, 35, 1]
sanayi = [25, 30, 34, 37, 38, 24]
hizmet = [20, 22, 23, 25, 27, 75]
x = np.arange(len(yillar)); g = 0.26
fig, ax = sekil(6.2, 3.6)
for i, (veri, renk, ad) in enumerate(((tarim, SARI, "Tarım"), (sanayi, MAVI, "Sanayi"), (hizmet, YESIL, "Hizmet"))):
    ax.bar(x + (i - 1) * g, veri, g, color=renk, label=ad)
ax.set_xticks(x); ax.set_xticklabels(yillar)
ax.set_ylim(0, 80); ax.set_yticks([0, 20, 40, 60, 80]); ax.set_ylabel("Çalışanların payı (%)")
ax.grid(axis="y", color=CIZGI, lw=0.6); ax.set_axisbelow(True)
for s_ in ("top", "right"): ax.spines[s_].set_visible(False)
ax.legend(frameon=False, ncol=3, loc="upper center", bbox_to_anchor=(0.5, 1.13), fontsize=12)
kaydet(fig, __file__)
