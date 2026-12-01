import sys; sys.path.insert(0, "tools")
from cizim import *

# Pistonlu kapta su ve su buharı dengede; piston yukarı çekiliyor
fig, ax = sekil(4.4, 3.8)
ax.plot([0.5, 0.5, 3.5, 3.5], [4.6, 0.3, 0.3, 4.6], color=SOLUK, lw=2.2)
ax.add_patch(patches.Rectangle((0.52, 0.32), 2.96, 1.0, facecolor=MAVI_ACIK, edgecolor="none"))
ax.plot([0.52, 3.48], [1.32, 1.32], color=MAVI, lw=1.4)
ax.add_patch(patches.Rectangle((0.52, 3.2), 2.96, 0.25, facecolor=CIZGI, edgecolor=SOLUK, lw=1.2))
ax.plot([2.0, 2.0], [3.45, 4.5], color=SOLUK, lw=3)
ax.annotate("", xy=(3.85, 4.55), xytext=(3.85, 3.4), arrowprops=dict(arrowstyle="-|>", color=KIRMIZI, lw=2))
ax.text(4.0, 3.95, "piston\nyukarı\nçekiliyor", fontsize=10, color=KIRMIZI, va="center")
ax.text(2.0, 2.25, "su buharı", ha="center", fontsize=11.5, color=SOLUK)
ax.text(2.0, 0.8, "su (sıvı)", ha="center", fontsize=11.5, color=MAVI)
ax.text(2.0, -0.15, "sabit sıcaklık", ha="center", fontsize=10.5, color=SOLUK, va="top")
ax.set_xlim(0.2, 5.4); ax.set_ylim(-0.6, 4.8); ax.set_aspect("equal"); ax.axis("off")
kaydet(fig, __file__)
