import sys; sys.path.insert(0, "tools")
from cizim import *

# T_Y = 10 °C, T_d = 50 °C, T_X = 70 °C.
fig, ax = sekil(6.0, 1.3)
ax.set_xlim(-2, 82); ax.set_ylim(-0.9, 1.0); ax.axis("off")
ax.annotate("", xy=(81, 0), xytext=(-1, 0), arrowprops=dict(arrowstyle="->", color=SOLUK, lw=1.4))
for x in range(0, 81, 10):
    ax.plot([x, x], [-0.1, 0.1], color=SOLUK, lw=1)
    ax.text(x, -0.25, str(x), ha="center", va="top", color=SOLUK, fontsize=10)
for x, ad, r in ((10, "$T_Y$", MAVI), (50, "$T_d$", YESIL), (70, "$T_X$", KIRMIZI)):
    ax.plot(x, 0, "o", color=r, markersize=8, zorder=5)
    ax.text(x, 0.3, ad, ha="center", color=r, fontsize=13)
ax.text(80, 0.3, "°C", color=SOLUK, fontsize=10, ha="center")
kaydet(fig, __file__)
