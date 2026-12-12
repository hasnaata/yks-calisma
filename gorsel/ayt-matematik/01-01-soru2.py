import sys; sys.path.insert(0, "tools")
from cizim import *

# d doğrusu x eksenini (−3, 0)'da keser, x ekseniyle 60° açı yapar: y = √3(x + 3), y eksenini 3√3'te keser.
fig, ax = sekil(4.6, 4.4)
eksenler(ax, x=(-4.6, 1.8), y=(-1.0, 7.2), izgara=False)
ax.set_aspect("equal"); ax.set_xticks([]); ax.set_yticks([])
r3 = np.sqrt(3)
xs = np.array([-3.5, 0.9]); ax.plot(xs, r3 * (xs + 3), color=MAVI)
nokta(ax, -3, 0, renk=MAVI); nokta(ax, 0, 3 * r3, renk=MAVI)
ax.text(-3, -0.35, "−3", ha="center", va="top", fontsize=13)
ax.text(-0.2, 3 * r3, "B", ha="right", va="center", fontsize=13, color=MAVI)
aci(ax, (-3, 0), (0, 0), (-2, r3), r=0.8, ad="60°", renk=KIRMIZI)
ax.text(1.0, 5.6, "d", color=MAVI, fontsize=15, fontweight="bold")
ax.text(0.15, -0.35, "O", ha="left", va="top", fontsize=13)
kaydet(fig, __file__)
