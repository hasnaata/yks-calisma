import sys; sys.path.insert(0, "tools")
from cizim import *

# f'(x) = (x + 2)(x − 1)²(x − 4) / 10. Kökler −2, 1 (çift katlı), 4.
g = lambda t: (t + 2) * (t - 1)**2 * (t - 4) / 10
fig, ax = sekil(6.0, 4.0)
eksenler(ax, x=(-3.6, 5.6), y=(-3.4, 4.6), izgara=False)
ax.set_xticks([]); ax.set_yticks([])
xs = np.linspace(-2.4, 4.4, 400); ys = g(xs)
ax.fill_between(xs, ys, 0, where=ys > 0, color=YESIL_ACIK, interpolate=True)
ax.fill_between(xs, ys, 0, where=ys < 0, color=KIRMIZI_ACIK, interpolate=True)
ax.plot(xs, ys, color=SARI)
for r in (-2, 1, 4): nokta(ax, r, 0, renk=YAZI)
ax.text(-2.15, -0.3, "−2", ha="right", va="top", fontsize=12)
ax.text(1.0, 0.25, "1", ha="center", va="bottom", fontsize=12)
ax.text(4.15, -0.3, "4", ha="left", va="top", fontsize=12)
ax.text(0.2, 3.6, "y = f′(x)", color=SARI, fontsize=13)
ax.text(-2.55, 3.3, "f artan", color=YESIL, fontsize=12, ha="right")
ax.text(4.55, 3.3, "f artan", color=YESIL, fontsize=12, ha="left")
ax.text(1.5, -3.15, "f azalan", color=KIRMIZI, fontsize=12, ha="center")
kaydet(fig, __file__)
