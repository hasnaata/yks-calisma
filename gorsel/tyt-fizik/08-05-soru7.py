import sys; sys.path.insert(0, "tools")
from cizim import *

# Küp ipe bağlı olarak sıvıya indiriliyor: Fk 0 -> 64 N (0-20 cm), sonra sabit.
fig, ax = sekil(5.6, 3.6)
ax.plot([0, 20, 30], [0, 64, 64], color=MAVI)
ax.set_xlim(0, 31); ax.set_ylim(0, 80)
for s in ("top", "right"): ax.spines[s].set_visible(False)
ax.set_xticks([0, 10, 20, 30]); ax.set_yticks([0, 16, 32, 48, 64])
ax.grid(True, color=CIZGI, linewidth=0.6, alpha=0.7); ax.set_axisbelow(True)
ax.set_xlabel("Küpün alt yüzünün derinliği (cm)", fontsize=11)
ax.set_ylabel("Kaldırma kuvveti (N)", fontsize=11)
kaydet(fig, __file__)
