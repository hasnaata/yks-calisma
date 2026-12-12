import sys; sys.path.insert(0, "tools")
from cizim import *

# f(x) = (x + 2)(x − 4) / 2: kökler −2 ve 4, kollar yukarı. g doğrusu: kökü 1, azalan, g(x) = −(x − 1).
f = lambda t: (t + 2) * (t - 4) / 2
g = lambda t: -(t - 1)
fig, ax = sekil(5.6, 4.4)
eksenler(ax, x=(-4.0, 6.0), y=(-5.4, 5.2), izgara=False)
ax.set_xticks([]); ax.set_yticks([])
xs = np.linspace(-3.3, 5.3, 300); ax.plot(xs, f(xs), color=MAVI)
xl = np.linspace(-3.6, 5.6, 2); ax.plot(xl, g(xl), color=KIRMIZI)
for r in (-2, 1, 4): nokta(ax, r, 0, renk=YAZI)
ax.text(-2.12, -0.3, "−2", ha="right", va="top", fontsize=12)
ax.text(1.12, 0.3, "1", ha="left", va="bottom", fontsize=12)
ax.text(4.12, -0.3, "4", ha="left", va="top", fontsize=12)
ax.text(-0.15, -0.3, "O", ha="right", va="top", fontsize=12)
ax.text(4.9, 1.4, "y = f(x)", color=MAVI, fontsize=13, ha="left")
ax.text(-1.0, 3.2, "y = g(x)", color=KIRMIZI, fontsize=13, ha="left")
kaydet(fig, __file__)
