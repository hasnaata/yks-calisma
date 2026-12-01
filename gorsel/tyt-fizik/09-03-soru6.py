import sys; sys.path.insert(0, "tools")
from cizim import *

# Soru 6: kareli zeminde K tepe (genlik 2, genişlik 2), L çukur (genlik 3, genişlik 2); her biri 1 kare/s.
def tepe(x, a, b, A):
    return np.where((x > a) & (x < b), A * np.sin(np.pi * (x - a) / (b - a)), 0)
fig, ax = sekil(6.0, 3.3); ax.set_aspect("equal"); ax.axis("off")
for i in range(0, 13): ax.plot([i, i], [-4, 3], color=CIZGI, lw=0.7)
for j in range(-4, 4): ax.plot([0, 12], [j, j], color=CIZGI, lw=0.7)
x = np.linspace(0, 12, 600)
ax.plot(x, tepe(x, 1, 3, 2) + tepe(x, 9, 11, -3), color=MAVI, lw=2.4)
ax.text(2, -0.55, "K", ha="center", fontsize=13, color=MAVI, fontweight="bold")
ax.text(10, 0.25, "L", ha="center", fontsize=13, color=MAVI, fontweight="bold")
ax.annotate("", xy=(5.2, 1.5), xytext=(3.8, 1.5), arrowprops=dict(arrowstyle="-|>", color=YAZI, lw=1.6))
ax.text(4.5, 1.6, "v", ha="center", va="bottom", fontsize=12, style="italic")
ax.annotate("", xy=(6.8, -1.5), xytext=(8.2, -1.5), arrowprops=dict(arrowstyle="-|>", color=YAZI, lw=1.6))
ax.text(7.5, -1.4, "v", ha="center", va="bottom", fontsize=12, style="italic")
ax.set_xlim(-0.2, 12.2); ax.set_ylim(-4.2, 3.2)
kaydet(fig, __file__)
