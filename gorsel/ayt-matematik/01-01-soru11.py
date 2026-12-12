import sys; sys.path.insert(0, "tools")
from cizim import *

# A taksisi: (0, 50) ve (10, 250) → 50 + 20x.  B taksisi: (0, 100) ve (10, 250) → 100 + 15x.
fig, ax = sekil(5.4, 4.2)
eksenler(ax, x=(0, 13.5), y=(0, 330))
ax.set_xticks(range(1, 13)); ax.set_xticklabels(["", "", "", "", "", "", "", "", "", "10", "", ""])
ax.set_yticks(range(50, 330, 50)); ax.set_yticklabels(["50", "100", "", "", "250", "300"])
xs = np.array([0, 12.5]); ax.plot(xs, 50 + 20 * xs, color=MAVI); ax.plot(xs, 100 + 15 * xs, color=YESIL)
ax.plot([10, 10], [0, 250], ":", color=SOLUK, lw=1.2); ax.plot([0, 10], [250, 250], ":", color=SOLUK, lw=1.2)
nokta(ax, 0, 50, renk=MAVI); nokta(ax, 0, 100, renk=YESIL); nokta(ax, 10, 250, renk=YAZI)
ax.text(12.4, 318, "A", color=MAVI, fontsize=14, fontweight="bold", ha="right")
ax.text(12.9, 262, "B", color=YESIL, fontsize=14, fontweight="bold")
ax.text(13.4, 8, "km", ha="right", fontsize=12, color=SOLUK)
ax.text(0.3, 318, "ücret (TL)", fontsize=12, color=SOLUK)
kaydet(fig, __file__)
