import sys; sys.path.insert(0, "tools")
from cizim import *

# Sefere katılan tımarlı sipahi sayısı (MEBİ konu özeti: yaklaşık değerler)
fig, ax = sekil(5.6, 3.6)
yillar = ["1527-1528", "1655"]
sayi = [37000, 6000]
cubuk = ax.bar(yillar, sayi, color=[MAVI, KIRMIZI], width=0.5)
for x, s in zip(range(2), sayi):
    ax.text(x, s + 900, f"yaklaşık {s // 1000}.000", ha="center", va="bottom", fontsize=12, fontweight="bold")
ax.set_ylim(0, 43000)
ax.set_yticks([0, 10000, 20000, 30000, 40000])
ax.set_yticklabels(["0", "10.000", "20.000", "30.000", "40.000"])
ax.set_ylabel("Sipahi sayısı")
for s in ("top", "right"): ax.spines[s].set_visible(False)
ax.set_title("Sefere katılan tımarlı sipahi", fontsize=13, color=YAZI)
kaydet(fig, __file__)
