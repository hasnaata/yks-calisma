import sys; sys.path.insert(0, "tools")
from cizim import *

# Çukur engel: merkez M, odak F (F, M ile engelin ortasında).
R = 4.0
fig, ax = sekil(4.8, 3.4)
ax.set_aspect("equal"); ax.axis("off")
yy = np.linspace(-2.4, 2.4, 100)
ax.plot(np.sqrt(R**2 - yy**2), yy, color=YAZI, lw=3.2)
ax.plot([-1.2, 4.3], [0, 0], ls=":", color=SOLUK, lw=1)
for x, ad in ((0, "M"), (2, "F")):
    ax.plot(x, 0, "o", color=YAZI, ms=5); ax.text(x, -0.4, ad, ha="center", va="top", fontsize=13)
ax.text(2.9, 2.3, "çukur engel", ha="right", fontsize=12, color=SOLUK)
for x in (0, 2, 4):
    ax.plot([x, x], [0.4, 0.6], color=SOLUK, lw=1)
ax.annotate("", xy=(2, 0.5), xytext=(0, 0.5), arrowprops=dict(arrowstyle="<->", color=SOLUK, lw=1))
ax.annotate("", xy=(4, 0.5), xytext=(2, 0.5), arrowprops=dict(arrowstyle="<->", color=SOLUK, lw=1))
ax.text(1, 0.65, "x", ha="center", va="bottom", fontsize=12, color=SOLUK, style="italic")
ax.text(3, 0.65, "x", ha="center", va="bottom", fontsize=12, color=SOLUK, style="italic")
ax.set_xlim(-1.4, 4.6); ax.set_ylim(-2.6, 2.8)
kaydet(fig, __file__)
