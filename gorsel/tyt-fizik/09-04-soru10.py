import sys; sys.path.insert(0, "tools")
from cizim import *

# Tümsek engele gelen doğrusal su dalgaları.
R = 4.0
fig, ax = sekil(5.2, 3.4)
ax.set_aspect("equal"); ax.axis("off")
yy = np.linspace(-2.4, 2.4, 100)
ax.plot(2.0 + R - np.sqrt(R**2 - yy**2), yy, color=YAZI, lw=3.2)
ax.plot([-3.4, 4.6], [0, 0], ls=":", color=SOLUK, lw=1)
for x in (-3.0, -2.2, -1.4): ax.plot([x, x], [-2.0, 2.0], color=MAVI, lw=2.4)
ax.annotate("", xy=(0.4, 0.6), xytext=(-0.9, 0.6), arrowprops=dict(arrowstyle="-|>", color=YAZI, lw=1.6))
ax.text(-0.25, 0.75, "v", ha="center", fontsize=13, style="italic")
ax.plot(4, 0, "o", color=YAZI, ms=5); ax.text(4, -0.4, "F", ha="center", va="top", fontsize=13)
ax.text(2.5, 2.45, "tümsek engel", ha="center", fontsize=12, color=SOLUK)
ax.set_xlim(-3.6, 4.8); ax.set_ylim(-2.6, 2.9)
kaydet(fig, __file__)
