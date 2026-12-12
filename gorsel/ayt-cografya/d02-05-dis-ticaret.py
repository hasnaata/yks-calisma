import sys; sys.path.insert(0, "tools")
from cizim import *

ulke = ["K", "L", "M", "N", "S"]; ihr = [420, 250, 300, 180, 390]; ith = [380, 330, 300, 120, 450]
fig, ax = sekil(6, 3.6)
x = np.arange(5); w = 0.36
ax.bar(x - w/2, ihr, w, color=YESIL, label="İhracat")
ax.bar(x + w/2, ith, w, color=KIRMIZI, label="İthalat")
for i in range(5):
    ax.text(x[i] - w/2, ihr[i] + 8, str(ihr[i]), ha="center", fontsize=10, color=YAZI)
    ax.text(x[i] + w/2, ith[i] + 8, str(ith[i]), ha="center", fontsize=10, color=YAZI)
ax.set_xticks(x); ax.set_xticklabels(ulke)
ax.set_xlabel("Ülke"); ax.set_ylabel("Milyar dolar"); ax.set_ylim(0, 560)
for s in ("top", "right"): ax.spines[s].set_visible(False)
ax.grid(axis="y", color=CIZGI, lw=0.6); ax.set_axisbelow(True)
ax.legend(frameon=False, fontsize=11, loc="upper left", ncol=2)
kaydet(fig, __file__)
