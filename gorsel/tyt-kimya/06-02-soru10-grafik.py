import sys; sys.path.insert(0, "tools")
from cizim import *

# Kütle – mol sayısı grafiği: X için 1 mol = 44 g, Y için 1 mol = 16 g
fig, ax = sekil(5.4, 3.9)
n = np.array([0, 1.0])
ax.plot(n, 44 * n, color=MAVI); ax.plot(n, 16 * n, color=YESIL)
for (x, y) in [(0.5, 22), (0.5, 8)]:
    ax.plot(x, y, "o", color=YAZI, markersize=6, zorder=5)
    ax.plot([x, x], [0, y], ls="--", color=CIZGI, lw=1); ax.plot([0, x], [y, y], ls="--", color=CIZGI, lw=1)
ax.text(0.9, 41.5, "X", color=MAVI, fontsize=14, fontweight="bold")
ax.text(0.92, 17.5, "Y", color=YESIL, fontsize=14, fontweight="bold")
ax.set_xlim(0, 1.05); ax.set_ylim(0, 48)
ax.set_xticks([0, 0.5, 1.0]); ax.set_xticklabels(["0", "0,5", "1,0"])
ax.set_yticks([0, 8, 22, 44])
ax.set_xlabel("Mol sayısı"); ax.set_ylabel("Kütle (g)")
for s in ("top", "right"): ax.spines[s].set_visible(False)
kaydet(fig, __file__)
