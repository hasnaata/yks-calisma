import sys; sys.path.insert(0, "tools")
from cizim import *

# f(x) = 3x(2 − x): [0, 2] üstte alan 4 (S1), [2, c] altta alan 7 (S2), c ≈ 3,279.
c = 3.27901878616659
f = lambda x: 3 * x * (2 - x)
fig, ax = sekil(5, 4.6)
eksenler(ax, x=(-0.5, 4.0), y=(-13.4, 4.2), izgara=False)
ax.set_xticks([2, c]); ax.set_xticklabels(["", ""])
ax.text(1.78, -1.3, "2", fontsize=13, ha="center"); ax.text(c + 0.14, 0.5, "c", fontsize=13, ha="center")
ax.set_yticks([])
t = np.linspace(0, 2, 200); ax.fill_between(t, f(t), 0, color=YESIL_ACIK)
t = np.linspace(2, c, 200); ax.fill_between(t, f(t), 0, color=KIRMIZI_ACIK)
t2 = np.linspace(-0.25, 3.4, 300); ax.plot(t2, f(t2), color=MAVI)
ax.plot([c, c], [0, f(c)], color=KIRMIZI, lw=1.4)
ax.text(1.0, 1.0, "S₁", fontsize=15, color=YESIL, ha="center")
ax.text(2.95, -3.4, "S₂", fontsize=15, color=KIRMIZI, ha="center")
ax.text(1.7, 3.3, "y = f(x)", fontsize=12, color=MAVI)
ax.text(-0.35, -1.2, "O", fontsize=12, color=SOLUK)
kaydet(fig, __file__)
