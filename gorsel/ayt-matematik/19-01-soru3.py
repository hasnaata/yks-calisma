import sys; sys.path.insert(0, "tools")
from cizim import *

# f: [−4, 6] → R, f(x) = 0,3(x³/3 − x²/2 − 6x) + 1; f'(x) = 0,3(x + 2)(x − 3).
# Yerel maksimum x = −2, yerel minimum x = 3.
f = lambda t: 0.3 * (t**3 / 3 - t**2 / 2 - 6 * t) + 1
fig, ax = sekil(6.0, 4.0)
eksenler(ax, x=(-4.8, 7.0), y=(-4.2, 7.2), izgara=False)
ax.set_xticks([]); ax.set_yticks([])
xs = np.linspace(-4, 6, 300); ax.plot(xs, f(xs), color=MAVI)
nokta(ax, -4, f(-4), renk=MAVI); nokta(ax, 6, f(6), renk=MAVI)
for x0 in (-2, 3):
    ax.plot([x0, x0], [0, f(x0)], "--", color=SOLUK, lw=1)
for x0, s, va, dy in ((-4, "−4", "bottom", 0.3), (-2, "−2", "top", -0.3), (3, "3", "bottom", 0.3), (6, "6", "top", -0.3)):
    ax.plot([x0, x0], [-0.12, 0.12], color=SOLUK, lw=1.2)
    ax.text(x0, dy, s, ha="center", va=va, fontsize=12)
ax.text(-0.15, -0.3, "O", ha="right", va="top", fontsize=12)
ax.text(4.3, 6.2, "y = f(x)", color=MAVI, fontsize=13, ha="right")
kaydet(fig, __file__)
