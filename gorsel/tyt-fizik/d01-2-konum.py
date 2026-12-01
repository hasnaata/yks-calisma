import sys; sys.path.insert(0, "tools")
from cizim import *
fig, ax = sekil(5.6, 3.8)
t = [0, 4, 6, 10]; x = [0, 20, 20, -10]
ax.plot(t, x, color=MAVI, lw=2.6, zorder=4)
ax.set_xlim(0, 12); ax.set_ylim(-15, 27)
ax.set_xticks(range(0, 11, 2)); ax.set_yticks([-10, 0, 10, 20])
ax.set_yticklabels(["−10", "0", "10", "20"])
ax.grid(True, color=CIZGI, lw=0.6); ax.set_axisbelow(True)
for s in ("top", "right"): ax.spines[s].set_visible(False)
ax.spines["bottom"].set_position("zero")
ax.set_ylabel("Konum (m)"); ax.text(11.9, 1.2, "Zaman (s)", ha="right", va="bottom", fontsize=13)

kaydet(fig, __file__)
