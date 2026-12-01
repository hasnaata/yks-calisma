import sys; sys.path.insert(0, "tools")
from cizim import *

fig, ax = sekil(5.0, 4.0)
for s in ("top", "right"): ax.spines[s].set_visible(False)
ax.set_xlim(0, 7); ax.set_ylim(0, 3.6); ax.set_xticks(range(0, 8)); ax.set_yticks(range(0, 4))
ax.grid(True, color=CIZGI, lw=0.6, alpha=0.7); ax.set_axisbelow(True)
ax.plot([0, 6], [0, 3], color=KIRMIZI); ax.text(6.1, 3, "X", color=KIRMIZI, fontsize=14, fontweight="bold", va="center")
ax.plot([0, 6], [0, 1], color=MAVI); ax.text(6.1, 1, "Y", color=MAVI, fontsize=14, fontweight="bold", va="center")
ax.set_xlabel("Potansiyel farkı, V (V)"); ax.set_ylabel("Akım, I (A)")
kaydet(fig, __file__)
