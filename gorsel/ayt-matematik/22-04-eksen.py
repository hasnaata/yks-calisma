import sys; sys.path.insert(0, "tools")
from cizim import *

# Doğru eksenleri A(4, 0) ve B(0, 3) noktalarında keser. A'dan B'ye: Δx = −4, Δy = 3, m = −3/4.
fig, ax = sekil(5.2, 3.6)
eksenler(ax, x=(-1.2, 6.2), y=(-1.0, 4.4), izgara=False)
ax.set_aspect("equal"); ax.set_xticks([]); ax.set_yticks([])
ax.fill([0, 4, 0], [0, 0, 3], color=YESIL_ACIK)
xs = np.array([-0.8, 5.4]); ax.plot(xs, -0.75 * xs + 3, color=YESIL)
nokta(ax, 4, 0, renk=YESIL); nokta(ax, 0, 3, renk=YESIL)
ax.text(3.85, -0.3, "A(4, 0)", fontsize=12, color=YESIL, ha="right", va="top")
ax.text(0.2, 3.25, "B(0, 3)", fontsize=12, color=YESIL)
ax.text(1.4, -0.25, "4", ha="center", va="top", fontsize=12, color=YAZI)
ax.text(-0.2, 1.5, "3", ha="right", va="center", fontsize=12, color=YAZI)
ax.text(-0.15, -0.2, "O", ha="right", va="top", fontsize=12)
aci(ax, (4, 0), (5, 0), (3, 0.75), r=0.55, ad="α", renk=KIRMIZI)
ax.text(2.6, 2.6, "m = −3/4", fontsize=13, color=YESIL, bbox=dict(facecolor="white", edgecolor="none", pad=1))
kaydet(fig, __file__)
