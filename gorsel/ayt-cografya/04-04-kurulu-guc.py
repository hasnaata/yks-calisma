import sys; sys.path.insert(0, "tools")
from cizim import *

# Türkiye elektrik kurulu gücünün kaynaklara göre dağılımı, Kasım 2024 (MEBİ konu özeti)
veri = [("Hidrolik", 28.0, YESIL), ("Doğal gaz", 21.4, SARI), ("Kömür", 19.0, SARI), ("Güneş", 16.8, YESIL),
        ("Rüzgâr", 10.9, YESIL), ("Diğer", 2.3, SOLUK), ("Jeotermal", 1.5, YESIL)]
fig, ax = sekil(6.2, 3.6)
y = np.arange(len(veri))[::-1]
for yi, (ad, d, r) in zip(y, veri):
    ax.barh(yi, d, color=r, height=0.62)
    ax.text(d + 0.5, yi, f"%{str(d).replace('.', ',')}", va="center", fontsize=11, color=YAZI)
ax.set_yticks(y); ax.set_yticklabels([v[0] for v in veri], fontsize=12)
ax.set_xlim(0, 33); ax.set_xticks([])
for s in ("top", "right", "bottom"): ax.spines[s].set_visible(False)
ax.text(33, -1.0, "Yeşil: yenilenebilir   Kahverengi: fosil", ha="right", va="center", fontsize=10, color=SOLUK)
kaydet(fig, __file__)
