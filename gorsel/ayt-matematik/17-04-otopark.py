import sys; sys.path.insert(0, "tools")
from cizim import *

# Otopark ücreti: 0 < t ≤ 1: 20 TL, 1 < t ≤ 2: 35 TL, 2 < t ≤ 3: 50 TL.
fig, ax = sekil(5.6, 3.8)
eksenler(ax, x=(-0.3, 3.6), y=(-6, 62))
ax.set_xticks([1, 2, 3]); ax.set_xticklabels(["1", "2", "3"])
ax.set_yticks([20, 35, 50]); ax.set_yticklabels(["20", "35", "50"])
for (s, e, v) in ((0, 1, 20), (1, 2, 35), (2, 3, 50)):
    ax.plot([s, e], [v, v], color=MAVI)
    nokta(ax, s, v, renk=MAVI, dolu=False); nokta(ax, e, v, renk=MAVI, dolu=True)
for e, v in ((1, 35), (2, 50)):
    ax.plot([e, e], [0, v], ls="--", color=SOLUK, lw=1)
ax.text(3.55, 3, "süre (saat)", ha="right", va="bottom", fontsize=11, color=SOLUK)
ax.text(0.08, 60, "ücret (TL)", ha="left", va="top", fontsize=11, color=SOLUK)
kaydet(fig, __file__)
