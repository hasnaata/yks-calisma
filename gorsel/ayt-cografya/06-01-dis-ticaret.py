import sys; sys.path.insert(0, "tools")
from cizim import *

ulke = ["K", "L", "M"]; ihr = [120, 200, 90]; ith = [80, 260, 90]
fig, ax = sekil(6, 3.6)
x = np.arange(3); w = 0.36
ax.bar(x - w/2, ihr, w, color=YESIL, label="İhracat (dış satım)")
ax.bar(x + w/2, ith, w, color=KIRMIZI, label="İthalat (dış alım)")
for i in range(3):
    ax.text(x[i] - w/2, ihr[i] + 5, str(ihr[i]), ha="center", fontsize=11, color=YAZI)
    ax.text(x[i] + w/2, ith[i] + 5, str(ith[i]), ha="center", fontsize=11, color=YAZI)
ax.set_xticks(x); ax.set_xticklabels([f"{u} ülkesi" for u in ulke])
ax.set_ylabel("Milyar dolar"); ax.set_ylim(0, 300)
for s in ("top", "right"): ax.spines[s].set_visible(False)
ax.grid(axis="y", color=CIZGI, lw=0.6); ax.set_axisbelow(True)
ax.legend(frameon=False, fontsize=11, loc="upper left")
kaydet(fig, __file__)
