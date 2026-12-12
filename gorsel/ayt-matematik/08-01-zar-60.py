import sys; sys.path.insert(0, "tools")
from cizim import *

# Bir zar 60 kez atıldı. Gözlenen sıklıklar (toplam 60); teorik beklenen her yüz için 60 · 1/6 = 10.
yuz = [1, 2, 3, 4, 5, 6]
siklik = [8, 11, 9, 13, 7, 12]
assert sum(siklik) == 60
fig, ax = sekil(5.6, 3.6)
ax.bar(yuz, siklik, color=MAVI_ACIK, edgecolor=MAVI, width=0.6)
for x, s in zip(yuz, siklik):
    ax.text(x, 0.4, str(s), ha="center", va="bottom", color=MAVI, fontsize=13, fontweight="bold")
ax.hlines(10, 0.5, 6.45, color=KIRMIZI, ls="--", lw=1.6)
ax.text(6.55, 10, "beklenen: 10", color=KIRMIZI, fontsize=11, ha="left", va="center")
ax.set_xlim(0.5, 8.1)
ax.set_xticks(yuz); ax.set_ylim(0, 15); ax.set_yticks([0, 5, 10, 15])
for s in ("top", "right"): ax.spines[s].set_visible(False)
ax.set_xlabel("üst yüze gelen sayı"); ax.set_ylabel("kaç kez geldi")
kaydet(fig, __file__)
