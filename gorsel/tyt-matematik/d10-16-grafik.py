import sys; sys.path.insert(0, "tools")
from cizim import *

fig, ax = sekil(5.6, 4.6)
eksenler(ax, x=(-5, 6), y=(-3, 5))
ax.set_xticks(range(-4, 6)); ax.set_yticks(range(-2, 5))
ax.set_xticklabels([])
for t in range(-4, 6):
    if t == -3: ax.text(-2.96, -0.22, "−3", ha="left", va="top", fontsize=11, color=SOLUK)  # doğru −3'ten geçtiği için etiket hafif sağda, öbürleriyle aynı hizada
    elif t: ax.text(t, -0.22, str(t).replace("-", "−"), ha="center", va="top", fontsize=11, color=SOLUK)
ax.set_yticklabels([str(t).replace("-", "−") if t != 0 else "" for t in range(-2, 5)], fontsize=11)
ax.text(-0.25, -0.35, "0", fontsize=11, color=SOLUK, ha="right")
xs = [-4, -2, 0, 2, 5]; ys = [-2, 2, 0, 4, 1]
ax.plot(xs, ys, color=MAVI)
ax.plot([-4, 5], [-2, 1], "o", color=MAVI, markersize=6, zorder=5)
ax.text(4.2, 3.4, "y = f(x)", color=MAVI, fontsize=12)
kaydet(fig, __file__)
