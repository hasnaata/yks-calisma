import sys; sys.path.insert(0, "tools")
from cizim import *

# Deneme 5, Soru 30: y = x², y = 6 − x ve x ekseni arasındaki sınırlı bölge (köşeler O, (2, 4), (6, 0)).
f = lambda x: x ** 2
g = lambda x: 6 - x
fig, ax = sekil(6, 4.4)
eksenler(ax, x=(-3.4, 7.2), y=(-1.2, 9.5))
ax.set_aspect(0.7)
ax.set_xticks([-3, -2, -1, 1, 2, 3, 4, 5, 6]); ax.set_xticklabels(["−3", "−2", "−1", "1", "2", "3", "4", "5", "6"])
ax.set_yticks([2, 4, 8]); ax.set_yticklabels(["2", "4", "8"])
x1 = np.linspace(0, 2, 200); ax.fill_between(x1, 0, f(x1), color=YESIL_ACIK, edgecolor="none")
x2 = np.linspace(2, 6, 200); ax.fill_between(x2, 0, g(x2), color=YESIL_ACIK, edgecolor="none")
xs = np.linspace(-3.05, 3.05, 300); ax.plot(xs, f(xs), color=MAVI)
xl = np.linspace(-3.3, 7.0, 50); ax.plot(xl, g(xl), color=KIRMIZI)
ax.text(3.15, 8.2, "y = x²", color=MAVI, fontsize=13)
ax.text(4.4, 2.6, "y = 6 − x", color=KIRMIZI, fontsize=13)
kaydet(fig, __file__)
