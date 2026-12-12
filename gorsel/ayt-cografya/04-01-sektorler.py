import sys; sys.path.insert(0, "tools")
from cizim import *

# Kaynak: MEBİ konu özeti a3b4edacba, s. 2 (GSMH içinde sektör payları, %)
veri = {"1924": (48, 8, 44), "1980": (24, 21, 55), "2023": (7, 25.6, 67.4)}
renkler = (YESIL, "#e0b23c", MAVI)
adlar = ("Tarım", "Sanayi", "Hizmetler")
fig, ax = sekil(6.2, 3.0)
for i, (yil, d) in enumerate(veri.items()):
    y = 2 - i; sol = 0
    for deger, renk in zip(d, renkler):
        ax.barh(y, deger, left=sol, color=renk, edgecolor="white", linewidth=1.5, height=0.62)
        ax.text(sol + deger / 2, y, ("%" + f"{deger:g}").replace(".", ","), ha="center", va="center",
                fontsize=11 if deger >= 10 else 10, color="white", weight="bold")
        sol += deger
ax.set_yticks([2, 1, 0]); ax.set_yticklabels(list(veri)); ax.tick_params(axis="y", length=0, labelsize=13, labelcolor=YAZI)
ax.set_xlim(0, 100); ax.set_xticks([])
for s_ in ("top", "right", "bottom", "left"): ax.spines[s_].set_visible(False)
ax.legend(handles=[patches.Patch(color=c, label=l) for c, l in zip(renkler, adlar)],
          loc="upper center", ncol=3, frameon=False, fontsize=12, bbox_to_anchor=(0.5, -0.02))
kaydet(fig, __file__)
