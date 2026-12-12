import sys; sys.path.insert(0, "tools")
from cizim import *

# Kemer: genişlik 20 m, en yüksek nokta 8 m. Yerden 5 m içerideki nokta.
fig, ax = sekil(5.6, 3.4)
ax.set_aspect("equal"); ax.axis("off")
ax.set_xlim(-2.5, 22.5); ax.set_ylim(-4.2, 10)
ax.plot([-2, 22], [0, 0], color=SOLUK, lw=1.4)
xs = np.linspace(0, 20, 200); ax.plot(xs, -0.08 * xs * (xs - 20), color=MAVI, lw=2.6)
ax.plot([10, 10], [0, 8], "--", color=SARI, lw=1.4); ax.text(10.4, 4.0, "8 m", color=SARI, fontsize=12)
ax.plot([5, 5], [0, 6], "--", color=KIRMIZI, lw=1.4); ax.text(4.6, 3.0, "h", color=KIRMIZI, fontsize=13, ha="right")
ax.annotate("", xy=(0, -3.4), xytext=(20, -3.4), arrowprops=dict(arrowstyle="<->", color=YAZI, lw=1.2))
ax.text(10, -3.2, "20 m", ha="center", va="bottom", fontsize=12)
ax.annotate("", xy=(0, -0.9), xytext=(5, -0.9), arrowprops=dict(arrowstyle="<->", color=KIRMIZI, lw=1.2))
ax.text(2.5, -1.2, "5 m", ha="center", va="top", fontsize=11, color=KIRMIZI)
kaydet(fig, __file__)
