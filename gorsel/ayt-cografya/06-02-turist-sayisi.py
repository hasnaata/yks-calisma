import sys; sys.path.insert(0, "tools")
from cizim import *

ulke = ["Fransa", "İspanya", "ABD", "İtalya", "Türkiye"]; sayi = [100, 85, 66, 57, 55]
fig, ax = sekil(6, 3.2)
y = np.arange(5)[::-1]
renk = [MAVI] * 4 + [KIRMIZI]
ax.barh(y, sayi, color=renk, height=0.6)
for yi, s in zip(y, sayi): ax.text(s + 1.5, yi, str(s), va="center", fontsize=12)
ax.set_yticks(y); ax.set_yticklabels(ulke)
ax.set_xlim(0, 115); ax.set_xlabel("Turist sayısı (milyon kişi, 2023)")
for s in ("top", "right"): ax.spines[s].set_visible(False)
ax.grid(axis="x", color=CIZGI, lw=0.6); ax.set_axisbelow(True)
kaydet(fig, __file__)
