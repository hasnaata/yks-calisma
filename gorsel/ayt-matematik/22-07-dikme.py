import sys; sys.path.insert(0, "tools")
from cizim import *

# d: 3x + 4y − 14 = 0. A(5, 6), dikme ayağı H(2, 2), |AH| = 5. B(6, −1) d üzerinde başka bir nokta, |AB| > 5.
fig, ax = sekil(5, 4.2)
eksenler(ax, x=(-1.2, 8.2), y=(-2.2, 7.4), izgara=True)
ax.set_aspect("equal"); ax.set_xticks([]); ax.set_yticks([])
xs = np.array([-0.8, 7.6]); ax.plot(xs, (14 - 3 * xs) / 4, color=MAVI)
ax.plot([5, 2], [6, 2], color=KIRMIZI, lw=2.2)
ax.plot([5, 6], [6, -1], color=SOLUK, lw=1.4, ls="--")
u = np.array([3, 4]) / 5; v = np.array([4, -3]) / 5; s = 0.4; H = np.array([2, 2])
kare = [H + s * u, H + s * u + s * v, H + s * v]
ax.plot([k[0] for k in kare], [k[1] for k in kare], color=KIRMIZI, lw=1.5)
nokta(ax, 5, 6, renk=YAZI); nokta(ax, 2, 2, renk=KIRMIZI); nokta(ax, 6, -1, renk=SOLUK)
ax.text(5.25, 6.1, "A(5, 6)", fontsize=12)
ax.text(1.75, 1.6, "H(2, 2)", fontsize=12, color=KIRMIZI, ha="right", va="top")
ax.text(6.25, -1.1, "B", fontsize=12, color=SOLUK)
ax.text(3.6, 3.6, "h = 5", fontsize=13, color=KIRMIZI)
ax.text(-0.9, -1.9, "d: 3x + 4y − 14 = 0", fontsize=12, color=MAVI)
kaydet(fig, __file__)
