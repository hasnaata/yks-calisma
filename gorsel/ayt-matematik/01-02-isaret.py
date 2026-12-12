import sys; sys.path.insert(0, "tools")
from cizim import *

# f(x) = −x(x + 3)(x − 2)(x − 4) / 8. Kökler −3, 0, 2, 4.
# Pozitif: (−3, 0) ∪ (2, 4). Negatif: (−∞, −3) ∪ (0, 2) ∪ (4, ∞).
f = lambda t: -t * (t + 3) * (t - 2) * (t - 4) / 8
fig, ax = sekil(6.0, 4.2)
eksenler(ax, x=(-4.4, 5.4), y=(-4.5, 7.5), izgara=False)
ax.set_xticks([]); ax.set_yticks([])
xs = np.linspace(-3.55, 4.6, 400); ys = f(xs)
ax.fill_between(xs, ys, 0, where=ys > 0, color=YESIL_ACIK, interpolate=True)
ax.fill_between(xs, ys, 0, where=ys < 0, color=KIRMIZI_ACIK, interpolate=True)
ax.plot(xs, ys, color=MAVI)
for r in (-3, 0, 2, 4): nokta(ax, r, 0, renk=YAZI)
for r, s in ((-3, "−3"), (2, "2"), (4, "4")): ax.text(r, -0.45, s, ha="center", va="top", fontsize=13)
ax.text(-0.15, -0.45, "O", ha="right", va="top", fontsize=13)
for xp, yp, s, c in ((-1.6, 2.5, "+", YESIL), (3.0, 0.8, "+", YESIL), (1.0, -0.6, "−", KIRMIZI), (-3.75, -2.2, "−", KIRMIZI), (4.75, -2.2, "−", KIRMIZI)):
    ax.text(xp, yp, s, ha="center", va="center", fontsize=20, color=c, fontweight="bold")
ax.text(-2.7, 6.0, "y = f(x)", color=MAVI, fontsize=13)
kaydet(fig, __file__)
