import sys; sys.path.insert(0, "tools")
from cizim import *

# Temsilî iki ülkenin yaş yapısı (yüzde). Değerler örnek olarak seçildi; gerçek ülke verisi değildir.
fig, ax = sekil(6.4, 2.6)
ulkeler = ["Az gelişmiş\nülke", "Gelişmiş\nülke"]
veri = [(42, 55, 3), (14, 63, 23)]
renkler = [(YESIL_ACIK, YESIL), (MAVI_ACIK, MAVI), (SARI_ACIK, SARI)]
adlar = ["0-14", "15-64", "65+"]
for i, (u, v) in enumerate(zip(ulkeler, veri)):
    sol = 0
    for d, (dolgu, kenar), ad in zip(v, renkler, adlar):
        ax.barh(i, d, left=sol, color=dolgu, edgecolor=kenar, lw=1.2, height=0.6)
        if d >= 8: ax.text(sol + d / 2, i, f"{ad}\n%{d}", ha="center", va="center", fontsize=11, color=kenar)
        else: ax.text(100, i - 0.34, f"{ad}: %{d}", ha="right", va="bottom", fontsize=11, color=kenar)
        sol += d
ax.set_yticks([0, 1]); ax.set_yticklabels(ulkeler); ax.invert_yaxis(); ax.tick_params(axis="y", length=0); ax.set_ylim(1.45, -0.75)
ax.set_xlim(0, 100); ax.set_xticks([])
for s in ("top", "right", "bottom"): ax.spines[s].set_visible(False)
kaydet(fig, __file__)
