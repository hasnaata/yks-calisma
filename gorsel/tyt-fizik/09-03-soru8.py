import sys; sys.path.insert(0, "tools")
from cizim import *

# Soru 8: yansıma ve iletilmeden sonraki görünüm. Yansıyan: çukur, genişlik 4, genlik 1. İletilen: tepe, genişlik 2, genlik 2.
def tepe(x, a, b, A):
    return np.where((x > a) & (x < b), A * np.sin(np.pi * (x - a) / (b - a)), 0)
fig, ax = sekil(6.2, 3.2); ax.set_aspect("equal"); ax.axis("off")
for i in range(-10, 7): ax.plot([i, i], [-2, 3], color=CIZGI, lw=0.7)
for j in range(-2, 4): ax.plot([-10, 6], [j, j], color=CIZGI, lw=0.7)
x = np.linspace(-10, 6, 800)
ax.plot(x, tepe(x, -8, -4, -1) + tepe(x, 2, 4, 2), color=MAVI, lw=2.4)
ax.plot(0, 0, "o", color=YAZI, ms=7, zorder=5); ax.text(0.15, 0.2, "O", fontsize=13)
ax.text(-9.8, 0.25, "K yayı", fontsize=12, color=YAZI); ax.text(4.3, 0.25, "L yayı", fontsize=12, color=YAZI)
ax.annotate("", xy=(-6.8, 1.0), xytext=(-5.2, 1.0), arrowprops=dict(arrowstyle="-|>", color=YAZI, lw=1.6))
ax.annotate("", xy=(5.6, 2.3), xytext=(4.4, 2.3), arrowprops=dict(arrowstyle="-|>", color=YAZI, lw=1.6))
ax.set_xlim(-10.2, 6.2); ax.set_ylim(-2.2, 3.2)
kaydet(fig, __file__)
