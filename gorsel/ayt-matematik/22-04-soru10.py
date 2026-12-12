import sys; sys.path.insert(0, "tools")
from cizim import *

# d doğrusu eksenleri A(a, 0) ve B(0, 6) noktalarında keser; eğim −3/4 olduğundan a = 8 (ölçekli çizim).
fig, ax = sekil(5.4, 3.8)
eksenler(ax, x=(-1.5, 10.0), y=(-1.2, 7.6), izgara=False)
ax.set_aspect("equal"); ax.set_xticks([]); ax.set_yticks([])
ax.fill([0, 8, 0], [0, 0, 6], color=SARI_ACIK)
xs = np.array([-1.0, 9.4]); ax.plot(xs, -0.75 * xs + 6, color=MAVI)
nokta(ax, 8, 0, renk=MAVI); nokta(ax, 0, 6, renk=MAVI)
ax.text(7.7, -0.4, "A(a, 0)", ha="right", va="top", fontsize=13, color=MAVI)
ax.text(0.4, 6.3, "B(0, 6)", fontsize=13, color=MAVI)
ax.text(-0.25, -0.3, "O", ha="right", va="top", fontsize=12)
ax.text(6.0, 2.0, "d", color=MAVI, fontsize=15, fontweight="bold")
kaydet(fig, __file__)
