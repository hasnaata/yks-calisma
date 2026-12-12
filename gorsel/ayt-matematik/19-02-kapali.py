import sys; sys.path.insert(0, "tools")
from cizim import *

# f(x) = x³ − 3x, [−2, 3]. f(−2) = −2, f(−1) = 2, f(1) = −2, f(3) = 18.
f = lambda t: t**3 - 3 * t
fig, ax = sekil(5.6, 4.6)
eksenler(ax, x=(-3.0, 4.6), y=(-5, 21), izgara=False)
ax.set_xticks([]); ax.set_yticks([])
xs = np.linspace(-2, 3, 300); ax.plot(xs, f(xs), color=MAVI)
for x0, s, renk, dx, dy, ha in ((-2, "(−2, −2)", SARI, -0.1, -1.2, "right"), (-1, "(−1, 2)", YESIL, 0, 1.1, "center"),
                                (1, "(1, −2)", SARI, 0.15, -1.6, "left"), (3, "(3, 18)", KIRMIZI, -0.15, 0.4, "right")):
    nokta(ax, x0, f(x0), renk=renk)
    ax.text(x0 + dx, f(x0) + dy, s, ha=ha, va="center", fontsize=12, color=renk)
ax.plot([3, 3], [0, 18], "--", color=SOLUK, lw=1); ax.plot([-2, -2], [0, -2], "--", color=SOLUK, lw=1)
ax.text(3, -0.6, "3", ha="center", va="top", fontsize=12); ax.text(-2, 0.6, "−2", ha="center", va="bottom", fontsize=12)
ax.text(-2.9, 16, "mutlak maks. = 18\nmutlak min. = −2", fontsize=12, color=YAZI, va="center")
kaydet(fig, __file__)
