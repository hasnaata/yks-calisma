import sys; sys.path.insert(0, "tools")
from cizim import *

# Kareli zeminde sağa ilerleyen doğrusal dalgalar ve 45° eğik düz engel.
fig, ax = sekil(5.0, 3.6)
ax.set_aspect("equal"); ax.axis("off")
for k in range(0, 11): ax.plot([k, k], [0, 7], color=CIZGI, lw=0.6)
for k in range(0, 8): ax.plot([0, 10], [k, k], color=CIZGI, lw=0.6)
for x in (1, 2, 3): ax.plot([x, x], [1, 4], color=MAVI, lw=2.6)
ax.annotate("", xy=(5.2, 2.5), xytext=(3.6, 2.5), arrowprops=dict(arrowstyle="-|>", color=YAZI, lw=1.8))
ax.text(4.4, 2.7, "v", ha="center", fontsize=13, style="italic")
ax.plot([6, 10], [0.5, 4.5], color=YAZI, lw=3.6)
ax.text(9.0, 4.6, "engel", ha="right", fontsize=12, color=SOLUK)
ax.set_xlim(-0.2, 10.2); ax.set_ylim(-0.2, 7.2)
kaydet(fig, __file__)
