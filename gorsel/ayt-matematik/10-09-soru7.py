import sys; sys.path.insert(0, "tools")
from cizim import *

# Periyodu 4 olan kırık çizgi: f(0) = 1, f(1) = 3, f(2) = 1, f(3) = −1, f(4) = 1.
xk = np.arange(-2, 7); yk = np.array([[1, 3, 1, -1][k % 4] for k in xk])
fig, ax = sekil(5.6, 3.4)
eksenler(ax, x=(-2.6, 7.4), y=(-1.8, 3.7))
ax.set_xticks(range(-2, 7)); ax.set_xticklabels(["−2", "−1", "", "1", "2", "3", "4", "5", "6"], fontsize=10, bbox=dict(facecolor="white", edgecolor="none", pad=0.5))
ax.set_yticks([-1, 1, 2, 3]); ax.set_yticklabels(["−1", "1", "2", "3"], fontsize=10)
ax.plot(xk, yk, color=MAVI)
ax.text(6.3, 2.6, "y = f(x)", color=MAVI, fontsize=12)
kaydet(fig, __file__)
