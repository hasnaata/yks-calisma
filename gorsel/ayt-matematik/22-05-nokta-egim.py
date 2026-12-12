import sys; sys.path.insert(0, "tools")
from cizim import *

# Eğimi m olan doğru A(x₁, y₁) noktasından geçer; P(x, y) doğru üzerinde herhangi bir nokta.
# Çizim için A(1.5, 1.5), P(5, 4): Δx = x − x₁, Δy = y − y₁.
fig, ax = sekil(5.6, 4.0)
eksenler(ax, x=(-0.8, 7.0), y=(-0.8, 5.4), izgara=False)
ax.set_aspect("equal"); ax.set_xticks([]); ax.set_yticks([])
m = 2.5 / 3.5
xs = np.array([-0.4, 6.6]); ax.plot(xs, m * (xs - 1.5) + 1.5, color=MAVI)
kutu = dict(facecolor="white", edgecolor="none", pad=1.2, alpha=0.9)
ax.fill([1.5, 5, 5], [1.5, 1.5, 4], color=SARI_ACIK, zorder=1)
ax.plot([1.5, 5], [1.5, 1.5], color=SARI, lw=1.8, ls="--"); ax.plot([5, 5], [1.5, 4], color=SARI, lw=1.8, ls="--")
nokta(ax, 1.5, 1.5, renk=MAVI); nokta(ax, 5, 4, renk=KIRMIZI)
ax.text(1.4, 1.85, "A(x₁, y₁)", color=MAVI, fontsize=12, ha="right", bbox=kutu)
ax.text(4.85, 4.35, "P(x, y)", color=KIRMIZI, fontsize=12, ha="right", bbox=kutu)
ax.text(3.25, 1.3, "x − x₁", color=SARI, fontsize=12, ha="center", va="top")
ax.text(5.15, 2.75, "y − y₁", color=SARI, fontsize=12, ha="left", va="center")
ax.text(6.2, 5.0, "d", color=MAVI, fontsize=15, fontweight="bold")
ax.text(-0.15, -0.2, "O", ha="right", va="top", fontsize=12)
kaydet(fig, __file__)
