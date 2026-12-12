import sys; sys.path.insert(0, "tools")
from cizim import *

# Dönme dolap: merkez O, yarıçap 10 m; kabin K merkezin 6 m sağında, 8 m yukarısında.
fig, ax = sekil(4.6, 4.6)
eksenler(ax, x=(-12.5, 13), y=(-12.5, 13), izgara=False)
ax.set_aspect("equal"); ax.set_xticks([]); ax.set_yticks([])
t = np.linspace(0, 2 * np.pi, 400)
ax.plot(10 * np.cos(t), 10 * np.sin(t), color=MAVI, lw=2)
ax.plot([0, 6], [0, 8], color=YESIL, lw=2)
ax.plot([6, 6], [0, 8], ":", color=SOLUK, lw=1.3); ax.plot([0, 6], [8, 8], ":", color=SOLUK, lw=1.3)
nokta(ax, 6, 8, "K", dx=0.5, dy=0.4, renk=YESIL)
ax.text(-0.6, -0.6, "O", ha="right", va="top", fontsize=13, fontweight="bold")
ax.text(3, -0.7, "6", ha="center", va="top", fontsize=12)
ax.text(-0.6, 8, "8", ha="right", va="center", fontsize=12)
ax.text(2.0, 4.6, "10", ha="right", fontsize=12, color=YESIL)
ax.annotate("", xy=(-7.6, 7.6), xytext=(-2.0, 10.6), arrowprops=dict(arrowstyle="->", color=KIRMIZI, lw=1.6, connectionstyle="arc3,rad=0.25"))
kaydet(fig, __file__)
