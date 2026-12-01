import sys; sys.path.insert(0, "tools")
from cizim import *

# Ağzı açık kapta Mg yanması: katı kütlesi 2,4 g -> 4,0 g (MgO), sonra sabit
fig, ax = sekil(5.2, 3.6)
t = [0, 4, 6]; m = [2.4, 4.0, 4.0]
ax.plot(t, m, color=YESIL)
ax.set_xlim(0, 6.3); ax.set_ylim(0, 5)
ax.set_xticks([0, 2, 4, 6]); ax.set_xticklabels(["0", "", "", ""])
ax.set_yticks([0, 2.4, 4.0]); ax.set_yticklabels(["0", "2,4", "4,0"])
ax.plot([0, 4], [4.0, 4.0], ls="--", color=CIZGI, lw=1)
ax.set_xlabel("Zaman"); ax.set_ylabel("Kaptaki katı kütlesi (g)")
for s in ("top", "right"): ax.spines[s].set_visible(False)
kaydet(fig, __file__)
