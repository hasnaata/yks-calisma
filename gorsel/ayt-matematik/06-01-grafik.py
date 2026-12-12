import sys; sys.path.insert(0, "tools")
from cizim import *

# f(x) = x² − 2x − 3 (kökler −1, 3), g(x) = −x² + 4 (kökler −2, 2)
# f(x) < 0 ve g(x) > 0  ->  (−1, 2)
f = lambda t: t**2 - 2*t - 3
g = lambda t: -t**2 + 4
fig, ax = sekil(5.6, 4.6)
eksenler(ax, x=(-3.4, 4.6), y=(-5.0, 5.6), izgara=False)
ax.set_xticks([]); ax.set_yticks([])
xs = np.linspace(-2.2, 4.1, 300); ax.plot(xs, f(xs), color=MAVI)
xs2 = np.linspace(-3.0, 3.0, 300); ax.plot(xs2, g(xs2), color=YESIL)
ax.fill_between([-1, 2], -0.22, 0.22, color=KIRMIZI, alpha=0.35, zorder=2)
for r in (-2, -1, 2, 3): nokta(ax, r, 0, renk=YAZI)
ax.text(-2.12, -0.3, "−2", ha="right", va="top", fontsize=12)
ax.text(-0.85, 0.3, "−1", ha="left", va="bottom", fontsize=12)
ax.text(1.88, -0.3, "2", ha="right", va="top", fontsize=12)
ax.text(3.12, -0.3, "3", ha="left", va="top", fontsize=12)
ax.text(3.75, 1.6, "y = f(x)", color=MAVI, fontsize=13, ha="left")
ax.text(3.2, -4.4, "y = g(x)", color=YESIL, fontsize=13, ha="left")
ax.text(0.5, -1.15, "f < 0 ve g > 0", color=KIRMIZI, fontsize=11, ha="center")
kaydet(fig, __file__)
