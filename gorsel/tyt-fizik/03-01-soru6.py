import sys; sys.path.insert(0, "tools")
from cizim import *

# Konum-zaman: t=0'da +40 m, t=10 s'de 0.
fig, ax = sekil(4.4, 3.2)
for s in ("top", "right"): ax.spines[s].set_visible(False)
ax.plot([0, 10], [40, 0], color=MAVI)
ax.set_xlim(0, 11.5); ax.set_ylim(0, 47)
ax.set_xticks([0, 10]); ax.set_yticks([0, 40]); ax.tick_params(labelsize=12)
ax.set_xlabel("Zaman (s)", fontsize=12); ax.set_ylabel("Konum (m)", fontsize=12)
kaydet(fig, __file__)
