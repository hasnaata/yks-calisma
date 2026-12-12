import sys; sys.path.insert(0, "tools")
from cizim import *

# y = log2 x (artan) ve y = log_(1/2) x (azalan); tanım kümesi x > 0.
fig, ax = sekil(5.8, 4.2)
eksenler(ax, x=(-0.8, 8.8), y=(-3.6, 3.6))
ax.set_xticks([1, 2, 4, 8]); ax.set_yticks([-3, -2, -1, 1, 2, 3]); ax.set_yticklabels(["−3", "−2", "−1", "1", "2", "3"])
xs = np.linspace(0.09, 8.6, 400)
ax.plot(xs, np.log2(xs), color=MAVI); ax.plot(xs, -np.log2(xs), color=YESIL)
kutu = dict(facecolor="white", edgecolor="none", pad=1.2, alpha=0.9)
nokta(ax, 1, 0, renk=KIRMIZI); ax.text(1.15, 0.25, "(1, 0)", color=KIRMIZI, fontsize=12, bbox=kutu)
nokta(ax, 4, 2, renk=MAVI); nokta(ax, 4, -2, renk=YESIL)
ax.text(5.3, 2.75, "y = log₂ x  (artan)", color=MAVI, fontsize=12, bbox=kutu)
ax.text(4.3, -3.25, "y = log₁/₂ x  (azalan)", color=YESIL, fontsize=12, bbox=kutu)
kaydet(fig, __file__)
