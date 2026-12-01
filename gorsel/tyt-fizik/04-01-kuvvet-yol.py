import sys; sys.path.insert(0, "tools")
from cizim import *

# F = 10 N (0–4 m), sonra 6 m'de 0'a düşüyor. Alan: 40 + 10 = 50 J.
fig, ax = sekil(6, 3.8)
ax.set_xlim(0, 7.5); ax.set_ylim(0, 14)
for s in ("top", "right"): ax.spines[s].set_visible(False)
x = [0, 4, 6]; y = [10, 10, 0]
ax.fill_between([0, 4], [10, 10], color=MAVI_ACIK, zorder=0)
ax.fill([4, 6, 4], [10, 0, 0], color=YESIL_ACIK, zorder=0)
ax.plot(x, y, color=MAVI, lw=2.6)
ax.plot([4, 4], [0, 10], ":", color=SOLUK, lw=1.2)
ax.text(2, 5, "40 J", ha="center", va="center", color=MAVI, fontsize=14)
ax.text(4.6, 3.0, "10 J", ha="center", va="center", color=YESIL, fontsize=14)
ax.set_xticks([0, 2, 4, 6]); ax.set_yticks([0, 5, 10])
ax.set_xlabel("Yer değiştirme x (m)"); ax.set_ylabel("Kuvvet F (N)")
kaydet(fig, __file__)
