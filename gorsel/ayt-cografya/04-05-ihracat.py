import sys; sys.path.insert(0, "tools")
from cizim import *

# Türkiye'nin ihracat gelirleri içinde sanayi ürünlerinin payı (TÜİK, MEBİ konu özeti)
yil = ["1965", "1980", "2000", "2023"]
ihracat = [464, 2910, 27775, 255627]; sanayi = [91, 1047, 25339, 240912]
pay = [100 * s / i for s, i in zip(sanayi, ihracat)]
print([round(p, 2) for p in pay])
fig, ax = sekil(6.0, 3.5)
x = np.arange(len(yil))
ax.bar(x, pay, color=MAVI, width=0.55)
for xi, p in zip(x, pay):
    ax.text(xi, p + 2, f"%{p:.1f}".replace(".", ","), ha="center", va="bottom", fontsize=12)
ax.set_xticks(x); ax.set_xticklabels(yil)
ax.set_ylim(0, 110); ax.set_yticks([0, 25, 50, 75, 100]); ax.set_ylabel("Sanayinin payı (%)")
for s in ("top", "right"): ax.spines[s].set_visible(False)
kaydet(fig, __file__)
