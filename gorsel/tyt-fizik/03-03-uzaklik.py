import sys; sys.path.insert(0, "tools")
from cizim import *

# Kütleler sabitken çekim kuvveti: d -> 36 N, 2d -> 9 N, 3d -> 4 N (ters kare).
fig, ax = sekil(5.5, 3.8)
d = [1, 2, 3]; F = [36, 9, 4]
ax.bar(d, F, width=0.5, color=MAVI_ACIK, edgecolor=MAVI, lw=1.6)
for x, y, t in zip(d, F, ("F", "F/4", "F/9")):
    ax.text(x, y + 1, f"{y} N\n({t})", ha="center", va="bottom", fontsize=12, color=YAZI)
ax.set_xticks(d); ax.set_xticklabels(["d", "2d", "3d"])
ax.set_xlabel("Merkezler arası uzaklık"); ax.set_ylabel("Çekim kuvveti (N)")
ax.set_ylim(0, 48); ax.set_xlim(0.4, 3.6)
for s in ("top", "right"): ax.spines[s].set_visible(False)
ax.grid(True, axis="y", color=CIZGI, lw=0.6); ax.set_axisbelow(True)
kaydet(fig, __file__)
