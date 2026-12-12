import sys; sys.path.insert(0, "tools")
from cizim import *

# f(x) = x² − x − 6 = (x + 2)(x − 3). f(x) ≤ 0 çözümü: −2 dahil, 3 dahil.
f = lambda t: t**2 - t - 6
fig, ax = sekil(6.0, 4.4)
eksenler(ax, x=(-4.2, 5.2), y=(-7.6, 7.5), izgara=False)
ax.set_xticks([]); ax.set_yticks([])
xs = np.linspace(-3.6, 4.6, 400); ys = f(xs)
ax.fill_between(xs, ys, 0, where=ys < 0, color=KIRMIZI_ACIK, interpolate=True)
ax.fill_between(xs, ys, 0, where=ys > 0, color=YESIL_ACIK, interpolate=True)
ax.plot(xs, ys, color=MAVI)
ax.plot([-2, 3], [0, 0], color=KIRMIZI, lw=5, solid_capstyle="butt", zorder=4)
nokta(ax, -2, 0, renk=KIRMIZI); nokta(ax, 3, 0, renk=KIRMIZI)
ax.text(-2.15, 0.35, "−2", ha="right", va="bottom", fontsize=13)
ax.text(3.15, 0.35, "3", ha="left", va="bottom", fontsize=13)
ax.text(-0.12, -6.0, "−6", ha="right", va="center", fontsize=12, color=SOLUK)
ax.text(0.5, -3.3, "−", ha="center", va="center", fontsize=22, color=KIRMIZI, fontweight="bold")
ax.text(-3.0, 2.2, "+", ha="center", va="center", fontsize=22, color=YESIL, fontweight="bold")
ax.text(4.0, 2.2, "+", ha="center", va="center", fontsize=22, color=YESIL, fontweight="bold")
ax.text(0.25, 4.0, "y = x² − x − 6", color=MAVI, fontsize=13)
kaydet(fig, __file__)
