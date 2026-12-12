import sys; sys.path.insert(0, "tools")
from cizim import *

# Fransa ve Somali'de arazi kullanımı (%), MEBİ konu özetindeki grafiklerden.
turler = ["Ekili\narazi", "Çayır ve\nmera", "Orman", "Diğer"]
fransa = [16.6, 35.5, 16.9, 31.0]
somali = [1.8, 68.5, 10.1, 19.6]
x = np.arange(len(turler)); g = 0.36
fig, ax = sekil(6.2, 3.6)
for i, (veri, renk, ad) in enumerate(((fransa, MAVI, "Fransa"), (somali, SARI, "Somali"))):
    b = ax.bar(x + (i - 0.5) * g, veri, g, color=renk, label=ad)
    for xi, v in zip(x + (i - 0.5) * g, veri):
        ax.text(xi, v + 1.2, f"{v:.1f}".replace(".", ","), ha="center", va="bottom", fontsize=10, color=renk)
ax.set_xticks(x); ax.set_xticklabels(turler, fontsize=11)
ax.set_ylim(0, 80); ax.set_yticks([0, 20, 40, 60, 80]); ax.set_ylabel("Arazinin payı (%)")
ax.grid(axis="y", color=CIZGI, lw=0.6); ax.set_axisbelow(True)
for s_ in ("top", "right"): ax.spines[s_].set_visible(False)
ax.legend(frameon=False, loc="upper right", fontsize=12)
kaydet(fig, __file__)
