import sys; sys.path.insert(0, "tools")
from cizim import *

# a = 0 (F <= 10 N), F = 30 N iken a = 4 m/s² (m = 5 kg, k = 0,2).
fig, ax = sekil(5.4, 3.6)
ax.set_xlim(0, 36); ax.set_ylim(0, 5.5)
for s in ("top", "right"): ax.spines[s].set_visible(False)
ax.plot([0, 10], [0, 0], color=MAVI, lw=3, clip_on=False)
ax.plot([10, 35], [0, 5], color=MAVI, lw=2.6)
nokta(ax, 30, 4)
ax.plot([30, 30], [0, 4], ":", color=SOLUK); ax.plot([0, 30], [4, 4], ":", color=SOLUK)
ax.set_xticks([0, 10, 30]); ax.set_yticks([0, 4])
ax.set_xlabel("Uygulanan kuvvet F (N)"); ax.set_ylabel("İvme a (m/s²)")
kaydet(fig, __file__)
