import sys; sys.path.insert(0, "tools")
from cizim import *

# X ve Y levhalarından iletilen ısı–zaman grafiği: 20 s'de X 800 J, Y 400 J.
fig, ax = sekil(5.2, 3.8)
for s in ("top", "right"): ax.spines[s].set_visible(False)
ax.set_xlim(0, 24); ax.set_ylim(0, 950)
ax.set_xticks([0, 10, 20]); ax.set_yticks([0, 200, 400, 600, 800])
ax.grid(True, color=CIZGI, linewidth=0.6, alpha=0.7); ax.set_axisbelow(True)
ax.set_xlabel("Zaman (s)"); ax.set_ylabel("İletilen ısı (J)")
ax.plot([0, 20], [0, 800], color=KIRMIZI); ax.plot([0, 20], [0, 400], color=MAVI)
ax.text(20.4, 800, "X", color=KIRMIZI, va="center", fontsize=14, weight="bold")
ax.text(20.4, 400, "Y", color=MAVI, va="center", fontsize=14, weight="bold")
kaydet(fig, __file__)
