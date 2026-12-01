import sys; sys.path.insert(0, "tools")
from cizim import *

# Sağa ilerleyen tepe atma; K arka yüzde, L ön yüzde, M atmanın henüz ulaşmadığı düz kısımda.
fig, ax = sekil(5.8, 2.6)
ax.set_aspect("equal"); ax.axis("off")
a, b, A = 2.5, 6.5, 1.6
x = np.linspace(0, 10, 500)
f = lambda t: float(A * np.sin(np.pi * (t - a) / (b - a))) if a < t < b else 0.0
ax.plot(x, [f(t) for t in x], color=MAVI, lw=2.6)
for t, ad, dx in ((3.4, "K", -0.55), (5.6, "L", 0.25), (8.4, "M", -0.1)):
    nokta(ax, t, f(t), ad, dx=dx, dy=0.2)
ax.annotate("", xy=(9.6, 1.5), xytext=(8.0, 1.5), arrowprops=dict(arrowstyle="-|>", color=YAZI, lw=1.8))
ax.text(8.8, 1.7, "v", ha="center", va="bottom", fontsize=13, style="italic")
ax.set_xlim(0, 10); ax.set_ylim(-0.5, 2.5)
kaydet(fig, __file__)
