import sys; sys.path.insert(0, "tools")
from cizim import *

veri = [("Venezuela", 25.5), ("Suudi Arabistan", 22.4), ("İran", 13.1), ("Irak", 12.2), ("Kuveyt", 8.5), ("BAE", 8.2)]
fig, ax = sekil(6, 3.4)
ad = [v[0] for v in veri][::-1]; d = [v[1] for v in veri][::-1]
renk = [KIRMIZI if a != "Venezuela" else SOLUK for a in ad]
y = np.arange(len(ad))
ax.barh(y, d, color=renk, height=0.6)
for yi, v in zip(y, d):
    ax.text(v + 0.4, yi, f"%{v}".replace(".", ","), va="center", fontsize=11, color=YAZI)
ax.set_yticks(y); ax.set_yticklabels(ad)
ax.set_xlim(0, 30); ax.set_xlabel("OPEC petrol rezervleri içindeki pay (%), 2020")
for s in ("top", "right"): ax.spines[s].set_visible(False)
ax.grid(axis="x", color=CIZGI, lw=0.6); ax.set_axisbelow(True)
kaydet(fig, __file__)
