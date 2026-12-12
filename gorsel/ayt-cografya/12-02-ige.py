import sys; sys.path.insert(0, "tools")
from cizim import *

ulke = ["İsviçre", "Danimarka", "Türkiye", "Burundi", "Nijer"]
ige = [0.962, 0.948, 0.838, 0.426, 0.400]
sira = [1, 6, 48, 187, 189]
renk = [YESIL, YESIL, MAVI, KIRMIZI, KIRMIZI]
fig, ax = sekil(6, 3.6)
y = np.arange(len(ulke))[::-1]
ax.barh(y, ige, color=renk, height=0.6)
for yi, v, s in zip(y, ige, sira):
    ax.text(v + 0.015, yi, f"{v:.3f}".replace(".", ",") + f"  ({s}.)", va="center", fontsize=11, color=YAZI)
ax.set_yticks(y); ax.set_yticklabels(ulke)
ax.set_xlim(0, 1.2); ax.set_xticks([0, 0.2, 0.4, 0.6, 0.8, 1.0])
ax.set_xticklabels(["0", "0,2", "0,4", "0,6", "0,8", "1"])
ax.set_xlabel("İnsani Gelişme Endeksi değeri (2021)")
for s in ("top", "right"): ax.spines[s].set_visible(False)
ax.grid(axis="x", color=CIZGI, lw=0.6); ax.set_axisbelow(True)
kaydet(fig, __file__)
