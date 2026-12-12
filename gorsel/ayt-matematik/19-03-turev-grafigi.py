import sys; sys.path.insert(0, "tools")
from cizim import *

# f'(x) = 0,15(x + 2)(x − 1)(x − 3)². İşaret: + | − | + | + ; f: maks x=−2, min x=1, x=3'te ekstremum yok.
fig, ax = sekil(5.8, 4.0)
eksenler(ax, x=(-3.0, 4.6), y=(-6, 6.5))
ax.set_xticks([-2, -1, 1, 2, 3, 4]); ax.set_xticklabels(["", "", "1", "", "3", ""])
ax.set_yticks([])
xs = np.linspace(-2.8, 4.3, 400)
ys = 0.15 * (xs + 2) * (xs - 1) * (xs - 3)**2
m = ys < 6.3
ax.plot(xs[m], ys[m], color=MAVI)
ax.fill_between(xs, 0, ys, where=(ys > 0) & m, color=YESIL_ACIK)
ax.fill_between(xs, 0, ys, where=ys < 0, color=KIRMIZI_ACIK)
kutu = dict(facecolor="white", edgecolor="none", pad=1.2, alpha=0.9)
ax.text(-2.6, 1.8, "+", color=YESIL, fontsize=18, ha="center")
ax.text(-0.5, -2.0, "−", color=KIRMIZI, fontsize=18, ha="center")
ax.text(2.0, 0.9, "+", color=YESIL, fontsize=18, ha="center")
ax.text(3.5, 2.2, "+", color=YESIL, fontsize=18, ha="center")
ax.text(3.0, -3.6, "işaret\ndeğişmiyor", color=SOLUK, fontsize=11, ha="center", bbox=kutu)
ax.text(-1.0, 4.6, "y = f′(x)", color=MAVI, fontsize=13, bbox=kutu)
ax.text(-2.15, -0.9, "−2", color=SOLUK, fontsize=13, ha="right", bbox=kutu)
ax.annotate("", xy=(3, -1.0), xytext=(3, -2.3), arrowprops=dict(arrowstyle="->", color=SOLUK, lw=1.2))
kaydet(fig, __file__)
