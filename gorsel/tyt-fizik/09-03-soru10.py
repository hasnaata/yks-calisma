import sys; sys.path.insert(0, "tools")
from cizim import *

# Soru 10: genlik ve genişlikleri eşit, biri tepe biri çukur iki atma; zıt yönlerde eşit hızla.
def tepe(x, a, b, A):
    return np.where((x > a) & (x < b), A * np.sin(np.pi * (x - a) / (b - a)), 0)
fig, ax = sekil(5.6, 3.3); ax.set_aspect("equal"); ax.axis("off")
for i in range(0, 11): ax.plot([i, i], [-3, 3], color=CIZGI, lw=0.7)
for j in range(-3, 4): ax.plot([0, 10], [j, j], color=CIZGI, lw=0.7)
x = np.linspace(0, 10, 600)
ax.plot(x, tepe(x, 1, 3, 2) + tepe(x, 7, 9, -2), color=MAVI, lw=2.4)
ax.text(2, -0.6, "K", ha="center", fontsize=13, color=MAVI, fontweight="bold")
ax.text(8, 0.25, "L", ha="center", fontsize=13, color=MAVI, fontweight="bold")
ax.annotate("", xy=(4.7, 1.5), xytext=(3.5, 1.5), arrowprops=dict(arrowstyle="-|>", color=YAZI, lw=1.6))
ax.text(4.1, 1.6, "v", ha="center", va="bottom", fontsize=12, style="italic")
ax.annotate("", xy=(5.3, -1.5), xytext=(6.5, -1.5), arrowprops=dict(arrowstyle="-|>", color=YAZI, lw=1.6))
ax.text(5.9, -1.4, "v", ha="center", va="bottom", fontsize=12, style="italic")
ax.set_xlim(-0.2, 10.2); ax.set_ylim(-3.2, 3.2)
kaydet(fig, __file__)
