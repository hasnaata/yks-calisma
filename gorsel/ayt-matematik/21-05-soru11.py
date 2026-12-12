import sys; sys.path.insert(0, "tools")
from cizim import *

# y = √x ile y = x² arasındaki bölge (0 ≤ x ≤ 1), alan 1/3 br²
fig, ax = sekil(4.6, 4.4)
eksenler(ax, x=(-0.25, 1.45), y=(-0.25, 1.45))
ax.set_aspect("equal")
ax.set_xticks([1]); ax.set_yticks([1]); ax.set_xticklabels(["1"]); ax.set_yticklabels(["1"])
xs = np.linspace(0, 1.3, 300)
ax.plot(xs, np.sqrt(xs), color=MAVI)
xp = np.linspace(-0.1, 1.17, 200); ax.plot(xp, xp**2, color=YESIL)
xa = np.linspace(0, 1, 200)
ax.fill_between(xa, xa**2, np.sqrt(xa), color=SARI_ACIK, alpha=0.95)
nokta(ax, 1, 1, "(1, 1)", dx=0.06, dy=-0.12)
kutu = dict(facecolor="white", edgecolor="none", pad=1.0, alpha=0.85)
ax.text(0.15, 1.15, "y = √x", color=MAVI, fontsize=12, bbox=kutu)
ax.text(1.12, 0.45, "y = x²", color=YESIL, fontsize=12, bbox=kutu)
kaydet(fig, __file__)
