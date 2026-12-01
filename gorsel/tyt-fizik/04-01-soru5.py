import sys; sys.path.insert(0, "tools")
from cizim import *

# F = 20 N (0–3 m), sonra 7 m'de 0'a doğrusal düşüyor.
fig, ax = sekil(5.6, 3.6)
ax.set_xlim(0, 8.3); ax.set_ylim(0, 26)
for s in ("top", "right"): ax.spines[s].set_visible(False)
ax.grid(True, color=CIZGI, linewidth=0.6, alpha=0.7); ax.set_axisbelow(True)
ax.plot([0, 3, 7], [20, 20, 0], color=MAVI, lw=2.6)
ax.set_xticks(range(0, 9)); ax.set_yticks([0, 5, 10, 15, 20, 25])
ax.set_xlabel("Yer değiştirme x (m)"); ax.set_ylabel("Kuvvet F (N)")
kaydet(fig, __file__)
