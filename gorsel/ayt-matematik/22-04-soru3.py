import sys; sys.path.insert(0, "tools")
from cizim import *

# d doğrusu y eksenini (0, 2), x eksenini (2√3, 0) noktasında keser. m = −2/(2√3) = −√3/3, α = 150°.
r3 = 2 * np.sqrt(3)
fig, ax = sekil(5.2, 3.2)
eksenler(ax, x=(-1.2, 5.4), y=(-1.0, 3.2), izgara=False)
ax.set_aspect("equal"); ax.set_xticks([]); ax.set_yticks([])
m = -2 / r3
xs = np.array([-0.9, 5.0]); ax.plot(xs, m * xs + 2, color=MAVI)
nokta(ax, 0, 2, renk=MAVI); nokta(ax, r3, 0, renk=MAVI)
ax.text(-0.2, 2.0, "2", ha="right", va="center", fontsize=13)
ax.text(r3 - 0.15, -0.25, "2√3", ha="right", va="top", fontsize=13)
ax.text(-0.15, -0.2, "O", ha="right", va="top", fontsize=12)
aci(ax, (r3, 0), (r3 + 1, 0), (r3 - 1, -m * 1), r=0.5, ad="α", renk=KIRMIZI)
ax.text(1.2, 1.75, "d", color=MAVI, fontsize=15, fontweight="bold")
kaydet(fig, __file__)
