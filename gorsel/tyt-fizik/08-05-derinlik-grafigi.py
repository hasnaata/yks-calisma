import sys; sys.path.insert(0, "tools")
from cizim import *

# Kenarı 10 cm olan küp ipe bağlı olarak suya yavaş yavaş indiriliyor: Fk = 0 -> 10 N (0-10 cm), sonra sabit.
fig, ax = sekil(5.6, 3.6)
x = [0, 10, 25]; y = [0, 10, 10]
ax.plot(x, y, color=MAVI)
ax.set_xlim(0, 26); ax.set_ylim(0, 13)
for s in ("top", "right"): ax.spines[s].set_visible(False)
ax.set_xticks([0, 5, 10, 15, 20, 25]); ax.set_yticks([0, 5, 10])
ax.grid(True, color=CIZGI, linewidth=0.6, alpha=0.7); ax.set_axisbelow(True)
ax.set_xlabel("Küpün alt yüzünün derinliği (cm)", fontsize=11)
ax.set_ylabel("Kaldırma kuvveti (N)", fontsize=11)
ax.plot([10, 10], [0, 10], ls="--", color=SOLUK, lw=1)
ax.text(0.8, 7.2, "batan hacim\nartıyor", color=YESIL, fontsize=10, ha="left", va="center")
ax.text(17.5, 11.0, "tamamen battı:\nkuvvet sabit", color=KIRMIZI, fontsize=10, ha="center", va="bottom")
kaydet(fig, __file__)
