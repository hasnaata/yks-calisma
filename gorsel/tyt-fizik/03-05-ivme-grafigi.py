import sys; sys.path.insert(0, "tools")
from cizim import *

# m = 2 kg, k = 0,5, g = 10: Fs = 10 N. a = (F - 10) / 2.
fig, ax = sekil(5.6, 3.8)
ax.set_xlim(0, 22); ax.set_ylim(0, 6.5)
for s in ("top", "right"): ax.spines[s].set_visible(False)
ax.grid(True, color=CIZGI, lw=0.6, alpha=0.7); ax.set_axisbelow(True)
ax.plot([0, 10], [0, 0], color=MAVI, lw=3, clip_on=False)
ax.plot([10, 22], [0, 6], color=MAVI, lw=2.6)
nokta(ax, 16, 3, "")
ax.plot([16, 16], [0, 3], ":", color=SOLUK); ax.plot([0, 16], [3, 3], ":", color=SOLUK)
ax.set_xticks([0, 4, 10, 16, 20]); ax.set_yticks([0, 1, 2, 3, 4, 5, 6])
ax.set_xlabel("Uygulanan kuvvet F (N)"); ax.set_ylabel("İvme a (m/s²)")
ax.text(4.8, 0.45, "a = 0\n(cisim durur)", ha="center", color=MAVI, fontsize=11)
ax.text(16.6, 2.4, "F = 16 N\na = 3 m/s²", color=YAZI, fontsize=11)
kaydet(fig, __file__)
