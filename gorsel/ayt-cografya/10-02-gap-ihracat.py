import sys; sys.path.insert(0, "tools")
from cizim import *

# GAP Bölgesi ihracatı (MEBİ konu özeti): 2000'de 503 milyon dolar, 2023'te 14 milyar doların üzeri.
fig, ax = sekil(5.0, 3.2)
yil = ["2000", "2023"]; deger = [0.503, 14.0]
ax.bar(yil, deger, color=[SOLUK, KIRMIZI], width=0.5)
ax.text(0, 0.503 + 0.4, "0,5", ha="center", va="bottom", fontsize=13)
ax.text(1, 14.0 + 0.4, "14'ün üzeri", ha="center", va="bottom", fontsize=13)
ax.set_ylim(0, 17); ax.set_yticks([])
ax.set_title("GAP Bölgesi ihracatı (milyar dolar)", fontsize=13)
for s in ("top", "right", "left"): ax.spines[s].set_visible(False)
fig.tight_layout()
kaydet(fig, __file__)
