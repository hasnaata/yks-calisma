import sys; sys.path.insert(0, "tools")
from cizim import *

# f(x) = (4/3)(x − 1)(x − 4): [1, 4] altta alan 6, [4, c] üstte alan 4 (c ≈ 5,251).
c = 4.250979895 + 1
f = lambda x: 4 / 3 * (x - 1) * (x - 4)
fig, ax = sekil(5, 4.2)
eksenler(ax, x=(-0.4, 6.2), y=(-3.6, 7.8), izgara=False)
ax.set_xticks([1, 4, c]); ax.set_xticklabels(["", "", ""])
for xx, ad, dx in ((1, "a", -0.2), (4, "b", 0.22), (c, "c", 0.18)): ax.text(xx + dx, -0.75, ad, fontsize=13, color=YAZI, ha="center")
ax.set_yticks([])
t = np.linspace(1, 4, 200); ax.fill_between(t, f(t), 0, color=KIRMIZI_ACIK)
t = np.linspace(4, c, 200); ax.fill_between(t, f(t), 0, color=YESIL_ACIK)
t2 = np.linspace(0.75, 5.45, 300); ax.plot(t2, f(t2), color=MAVI)
ax.plot([c, c], [0, f(c)], color=YESIL, lw=1.4)
ax.text(2.5, -1.5, "6", fontsize=16, color=KIRMIZI, ha="center")
ax.text(4.8, 1.3, "4", fontsize=16, color=YESIL, ha="center")
ax.text(4.3, 6.6, "y = f(x)", fontsize=12, color=MAVI, ha="right")
ax.text(-0.25, -0.45, "O", fontsize=12, color=SOLUK)
kaydet(fig, __file__)
