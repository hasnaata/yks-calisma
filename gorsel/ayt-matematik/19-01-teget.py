import sys; sys.path.insert(0, "tools")
from cizim import *

# f(x) = x³ − 3x. f' = 3x² − 3. Artan: x < −1 ve x > 1; azalan: (−1, 1).
f = lambda t: t**3 - 3 * t
fp = lambda t: 3 * t**2 - 3
fig, ax = sekil(6.0, 4.0)
eksenler(ax, x=(-2.6, 2.8), y=(-3.4, 3.6), izgara=False)
ax.set_xticks([]); ax.set_yticks([])
xs = np.linspace(-2.15, 2.15, 300); ax.plot(xs, f(xs), color=MAVI, lw=2.4)
for x0, renk, yazi, dx, dy in ((-1.6, YESIL, "m > 0", -0.95, 0.0), (0.0, KIRMIZI, "m < 0", 0.3, 0.45),
                              (1.6, YESIL, "m > 0", 0.3, -0.45), (-1.0, SARI, "m = 0", -0.35, 0.35), (1.0, SARI, "m = 0", 0.1, -0.55)):
    y0 = f(x0); m = fp(x0); h = 0.8 / np.sqrt(1 + m * m)
    ax.plot([x0 - h, x0 + h], [y0 - m * h, y0 + m * h], color=renk, lw=1.8, ls="--", zorder=4)
    nokta(ax, x0, y0, renk=renk)
    ax.text(x0 + dx, y0 + dy, yazi, color=renk, fontsize=12)
ax.text(-2.5, -3.2, "artan", color=YESIL, fontsize=12)
ax.text(-0.45, -2.2, "azalan", color=KIRMIZI, fontsize=12)
ax.text(2.05, 1.2, "artan", color=YESIL, fontsize=12)
ax.text(0.75, 3.1, "y = f(x)", color=MAVI, fontsize=13)
for r, s in ((-1, "−1"), (1, "1")):
    ax.plot([r, r], [-0.08, 0.08], color=SOLUK, lw=1.2)
ax.text(-1.0, -0.25, "−1", ha="center", va="top", fontsize=12)
ax.text(1.0, 0.25, "1", ha="center", va="bottom", fontsize=12)
kaydet(fig, __file__)
