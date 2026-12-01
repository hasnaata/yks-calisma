import sys; sys.path.insert(0, "tools")
from cizim import *

# Magnezyumun (2 8 2) ardışık iyonlaşma enerjileri, kJ/mol (yuvarlatılmış ölçüm değerleri)
deger = [738, 1451, 7733, 10543]
ad = ["İE$_1$", "İE$_2$", "İE$_3$", "İE$_4$"]
fig, ax = sekil(5.6, 3.9)
renk = [MAVI, MAVI, KIRMIZI, KIRMIZI]
ax.bar(range(4), deger, width=0.6, color=[MAVI_ACIK, MAVI_ACIK, KIRMIZI_ACIK, KIRMIZI_ACIK], edgecolor=renk, lw=1.5)
for i, d in enumerate(deger):
    ax.text(i, d + 200, f"{d:,}".replace(",", "."), ha="center", va="bottom", fontsize=11, color=renk[i], fontweight="bold")
ax.set_xticks(range(4)); ax.set_xticklabels(ad, fontsize=13)
ax.set_ylim(0, 12900); ax.set_yticks([])
for s in ("top", "right", "left"): ax.spines[s].set_visible(False)
ax.annotate("", xy=(1.65, 7000), xytext=(1.1, 2000), arrowprops=dict(arrowstyle="-|>", color=SARI, lw=1.8, connectionstyle="arc3,rad=-0.3"))
ax.text(0.35, 5200, "büyük sıçrama\n(yaklaşık 5 kat)", ha="center", va="center", fontsize=10.5, color=SARI, fontweight="bold")
ax.text(0.5, 12300, "Son katman: 2 elektron", ha="center", va="center", fontsize=10.5, color=MAVI)
ax.text(2.5, 12300, "İç katmanlar", ha="center", va="center", fontsize=10.5, color=KIRMIZI)
ax.set_ylabel("kJ/mol", color=SOLUK)
kaydet(fig, __file__)
