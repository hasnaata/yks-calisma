import sys; sys.path.insert(0, "tools")
from cizim import *

# Net kuvvet-ivme grafiği: m = 2 kg için F = 2a, m = 1 kg için F = a. Eğim = kütle.
fig, ax = sekil(5.2, 3.8)
for s in ("top", "right"): ax.spines[s].set_visible(False)
a = np.array([0, 3])
ax.plot(a, 2 * a, color=MAVI)
ax.plot([0, 6], [0, 6], color=YESIL)
for x in (1, 2, 3):
    ax.plot(x, 2 * x, "o", color=MAVI, markersize=6)
    ax.plot([x, x], [0, 2 * x], color=CIZGI, lw=1, ls="--", zorder=0)
    ax.plot([0, x], [2 * x, 2 * x], color=CIZGI, lw=1, ls="--", zorder=0)
ax.text(3.1, 6.2, "m = 2 kg", color=MAVI, fontsize=12, va="bottom")
ax.text(5.0, 3.6, "m = 1 kg", color=YESIL, fontsize=12, ha="left", va="top")
ax.set_xlim(0, 6.6); ax.set_ylim(0, 7.2)
ax.set_xticks([0, 1, 2, 3, 4, 5, 6]); ax.set_yticks([0, 2, 4, 6]); ax.tick_params(labelsize=12)
ax.set_xlabel("İvme (m/s²)", fontsize=12); ax.set_ylabel("Net kuvvet (N)", fontsize=12)
kaydet(fig, __file__)
