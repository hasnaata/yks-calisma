import sys; sys.path.insert(0, "tools")
from cizim import *

# d1: y = 2x − 1, d2: x + 2y − 8 = 0 (y = −x/2 + 4). Kesim (2, 3), aralarında 90°.
fig, ax = sekil(5, 4)
eksenler(ax, x=(-1.5, 6.5), y=(-1.8, 5.8), izgara=True)
ax.set_aspect("equal")
ax.set_xticks(range(-1, 7)); ax.set_yticks(range(-1, 6))
ax.set_xticklabels(["−1" if t == -1 else ("" if t == 0 else str(t)) for t in range(-1, 7)])
ax.set_yticklabels(["−1" if t == -1 else ("" if t == 0 else str(t)) for t in range(-1, 6)])
xs = np.array([-0.35, 3.3]); ax.plot(xs, 2 * xs - 1, color=MAVI)
xs2 = np.array([-1.3, 6.3]); ax.plot(xs2, -xs2 / 2 + 4, color=YESIL)
# dik açı işareti
u = np.array([1, 2]) / np.sqrt(5); v = np.array([2, -1]) / np.sqrt(5); s = 0.4; P = np.array([2, 3])
kare = [P + s * u, P + s * u + s * v, P + s * v]
ax.plot([k[0] for k in kare], [k[1] for k in kare], color=KIRMIZI, lw=1.6)
nokta(ax, 2, 3, renk=KIRMIZI)
ax.text(0.35, 2.45, "(2, 3)", fontsize=12, color=KIRMIZI)
ax.text(3.5, 5.0, "d₁: y = 2x − 1", fontsize=12, color=MAVI, ha="left")
ax.text(2.3, 0.45, "d₂: x + 2y − 8 = 0", fontsize=12, color=YESIL, va="center")
kaydet(fig, __file__)
