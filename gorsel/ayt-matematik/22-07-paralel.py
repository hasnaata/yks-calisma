import sys; sys.path.insert(0, "tools")
from cizim import *

# d1: 3x − 4y + 2 = 0 (y = 3x/4 + 1/2), d2: 3x − 4y − 13 = 0 (y = 3x/4 − 13/4). Aradaki uzaklık 3.
# d2 üzerindeki P(3, −1) noktasından d1'e dikme: ayak P + 3·(−3, 4)/5 = (1,2; 1,4).
fig, ax = sekil(5, 4.2)
eksenler(ax, x=(-2.2, 6.4), y=(-4.2, 4.6), izgara=False)
ax.set_aspect("equal"); ax.set_xticks([]); ax.set_yticks([])
xs = np.array([-2.0, 5.0]); ax.plot(xs, 0.75 * xs + 0.5, color=MAVI)
xs2 = np.array([-1.0, 6.2]); ax.plot(xs2, 0.75 * xs2 - 3.25, color=YESIL)
P = np.array([3, -1]); Q = P + 3 * np.array([-3, 4]) / 5
ax.plot([P[0], Q[0]], [P[1], Q[1]], color=KIRMIZI)
u = np.array([4, 3]) / 5; w = np.array([3, -4]) / 5; s = 0.3
kare = [Q + s * u, Q + s * u + s * w, Q + s * w]
ax.plot([k[0] for k in kare], [k[1] for k in kare], color=KIRMIZI, lw=1.4)
nokta(ax, P[0], P[1], renk=YESIL); nokta(ax, Q[0], Q[1], renk=MAVI)
ax.text(3.2, -1.5, "P(3, −1)", fontsize=12, color=YESIL)
ax.text(2.45, 0.2, "h = 3", fontsize=13, color=KIRMIZI)
ax.text(5.0, 4.4, "d₁: 3x − 4y + 2 = 0", fontsize=12, color=MAVI, ha="right")
ax.text(6.3, -3.9, "d₂: 3x − 4y − 13 = 0", fontsize=12, color=YESIL, ha="right")
kaydet(fig, __file__)
