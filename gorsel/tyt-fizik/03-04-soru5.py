import sys; sys.path.insert(0, "tools")
from cizim import *

# K: F = 3a (6 N'de 2 m/s²), L: F = a (6 N'de 6 m/s²).
fig, ax = sekil(4.8, 3.4)
for s in ("top", "right"): ax.spines[s].set_visible(False)
ax.plot([0, 2], [0, 6], color=MAVI); ax.plot([0, 6], [0, 6], color=KIRMIZI)
ax.plot([0, 6], [6, 6], color=CIZGI, lw=1, ls="--", zorder=0)
for x in (2, 6): ax.plot([x, x], [0, 6], color=CIZGI, lw=1, ls="--", zorder=0)
ax.text(2.1, 6.25, "K", color=MAVI, fontsize=13, weight="bold")
ax.text(6.1, 6.25, "L", color=KIRMIZI, fontsize=13, weight="bold")
ax.set_xlim(0, 7); ax.set_ylim(0, 7.3)
ax.set_xticks([0, 2, 4, 6]); ax.set_yticks([0, 6]); ax.tick_params(labelsize=12)
ax.set_xlabel("İvme (m/s²)", fontsize=12); ax.set_ylabel("Net kuvvet (N)", fontsize=12)
kaydet(fig, __file__)
