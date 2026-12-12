import sys; sys.path.insert(0, "tools")
from cizim import *

# d: A(−3, 0), B(0, 2), eğim 2/3. l: B'den geçer, d'ye dik, eğim −3/2, x eksenini C(4/3, 0)'da keser.
fig, ax = sekil(5.2, 3.6)
eksenler(ax, x=(-4.6, 3.4), y=(-1.0, 3.6), izgara=False)
ax.set_aspect("equal"); ax.set_xticks([]); ax.set_yticks([])
xs = np.array([-4.3, 1.3]); ax.plot(xs, 2 / 3 * xs + 2, color=MAVI)
xs2 = np.array([-0.6, 2.2]); ax.plot(xs2, -1.5 * xs2 + 2, color=YESIL)
u = np.array([3, 2]) / np.sqrt(13); v = np.array([2, -3]) / np.sqrt(13); s = 0.28; P = np.array([0, 2])
kare = [P - s * u, P - s * u + s * v, P + s * v]
ax.plot([k[0] for k in kare], [k[1] for k in kare], color=KIRMIZI, lw=1.5)
nokta(ax, -3, 0, renk=MAVI); nokta(ax, 0, 2, renk=YAZI); nokta(ax, 4 / 3, 0, renk=YESIL)
ax.text(-3.2, 0.2, "A(−3, 0)", fontsize=12, color=MAVI, ha="right", va="bottom")
ax.text(0.2, 2.25, "B(0, 2)", fontsize=12, color=YAZI)
ax.text(1.45, 0.2, "C", fontsize=12, color=YESIL)
ax.text(1.4, 2.75, "d", fontsize=13, color=MAVI)
ax.text(-0.75, 2.9, "l", fontsize=13, color=YESIL, ha="right")
ax.text(-0.15, -0.2, "O", ha="right", va="top", fontsize=12)
kaydet(fig, __file__)
