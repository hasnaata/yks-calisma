import sys; sys.path.insert(0, "tools")
from cizim import *

# Tepe T(2, −3) ve A(0, 5) verilmiş: f(x) = 2(x − 2)² − 3
fig, ax = sekil(5.0, 4.8)
eksenler(ax, x=(-1.5, 5), y=(-4.5, 7.5))
ax.set_xticks(range(-1, 5)); ax.set_yticks(range(-4, 7))
ax.set_xticklabels(["−1", "", "1", "2", "3", "4"]); ax.set_yticklabels(["−4", "−3", "−2", "−1", "", "1", "2", "3", "4", "5", "6"])
ax.tick_params(labelsize=10)
xs = np.linspace(-0.25, 4.25, 200); ax.plot(xs, 2 * (xs - 2)**2 - 3, color=MAVI)
kutu = dict(facecolor="white", edgecolor="none", pad=1.2, alpha=0.9)
ax.plot([2, 2], [-3, 0], "--", color=SARI, lw=1.3); ax.plot([0, 2], [-3, -3], "--", color=SARI, lw=1.3)
nokta(ax, 2, -3, renk=KIRMIZI); ax.text(2.2, -3.6, "T(2, −3)", color=KIRMIZI, fontsize=12, bbox=kutu)
nokta(ax, 0, 5, renk=YESIL); ax.text(-0.15, 5.3, "A(0, 5)", color=YESIL, fontsize=12, ha="right", bbox=kutu)
ax.text(4.3, 6.2, "f", color=MAVI, fontsize=15, fontweight="bold")
kaydet(fig, __file__)
