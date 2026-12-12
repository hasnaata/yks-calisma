import sys; sys.path.insert(0, "tools")
from cizim import *

# f(x) = x², g(x) = (x − 3)² + 2: tepe (0, 0) → (3, 2).
fig, ax = sekil(5.6, 4.2)
eksenler(ax, x=(-2.6, 6.2), y=(-1.0, 7.2)); ax.set_aspect("equal")
ax.set_xticks(range(-2, 7)); ax.set_yticks(range(0, 8))
ax.set_xticklabels(["−2", "", "", "1", "2", "3", "4", "5", "6"]); ax.set_yticklabels(["", "1", "2", "3", "4", "5", "6", "7"])
xs = np.linspace(-2.5, 2.5, 200); ax.plot(xs, xs**2, color=MAVI)
xs = np.linspace(0.5, 5.5, 200); ax.plot(xs, (xs - 3)**2 + 2, color=KIRMIZI)
ax.annotate("", xy=(3, 0), xytext=(0, 0), arrowprops=dict(arrowstyle="->", color=SARI, lw=1.8))
ax.annotate("", xy=(3, 2), xytext=(3, 0), arrowprops=dict(arrowstyle="->", color=SARI, lw=1.8))
ax.text(1.5, 0.25, "3 sağa", color=SARI, ha="center", fontsize=11.5)
ax.text(2.88, 0.95, "2 yukarı", color=SARI, ha="right", fontsize=11.5)
nokta(ax, 0, 0, renk=MAVI); nokta(ax, 3, 2, "T(3, 2)", dx=0.25, dy=-0.55, renk=KIRMIZI)
ax.text(-2.5, 6.4, "y = x²", color=MAVI, fontsize=13)
ax.text(3.55, 0.45, "y = (x − 3)² + 2", color=KIRMIZI, fontsize=11)
kaydet(fig, __file__)
