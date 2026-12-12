import sys; sys.path.insert(0, "tools")
from cizim import *

# Deneme 7, Soru 32: göz yüksekliği 1,5 m; ayna gözün 1,2 m önünde; ağaç aynadan 9,6 m uzakta (boyu 12 m).
E = np.array([0.0, 1.5]); Y = np.array([0.0, 0.0]); M = np.array([1.2, 0.0]); T = np.array([10.8, 12.0]); K = np.array([10.8, 0.0])
fig, ax = sekil(5.6, 5.6)
ax.set_aspect("equal"); ax.axis("off")
ax.plot([-1.2, 12.2], [0, 0], color=SOLUK, lw=1.4)
ax.plot(*zip(Y, E), color=YAZI, lw=2.6)
ax.add_patch(patches.Circle(E + (0, 0.35), 0.35, fill=False, color=YAZI, lw=1.8))
ax.plot(*zip(K, T), color=YESIL, lw=4)
ax.add_patch(patches.Ellipse(T + (0, -0.6), 2.6, 2.4, color=YESIL_ACIK, ec=YESIL, lw=1.4, zorder=0))
ax.add_patch(patches.Rectangle((0.85, -0.12), 0.7, 0.12, color=MAVI))
ax.plot(*zip(T, M, E), color=SARI, lw=1.6, ls="--")
ax.text(1.4, -0.3, "ayna", color=MAVI, ha="center", va="top", fontsize=11)
ax.text(-0.25, 0.75, "1,5 m", ha="right", va="center", fontsize=12)
ax.text(0.6, -1.45, "1,2 m", ha="center", va="top", fontsize=12)
ax.text(6.0, -1.45, "9,6 m", ha="center", va="top", fontsize=12)
for x0, x1 in ((0, 1.2), (1.2, 10.8)):
    ax.annotate("", xy=(x1, -1.25), xytext=(x0, -1.25), arrowprops=dict(arrowstyle="<->", color=SOLUK, lw=1.1))
ax.text(11.2, 6.0, "?", color=KIRMIZI, fontsize=16, ha="left", va="center")
ax.set_xlim(-2.2, 12.6); ax.set_ylim(-2.3, 13.4)
kaydet(fig, __file__)
