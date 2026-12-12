import sys; sys.path.insert(0, "tools")
from cizim import *

# Birim çember: merkez O(0, 0), yarıçap 1. P(x, y) noktası 50° konumunda; POH dik üçgeni.
fig, ax = sekil(5.2, 5.0)
eksenler(ax, x=(-1.45, 1.55), y=(-1.4, 1.45), izgara=False)
ax.set_aspect("equal"); ax.set_xticks([]); ax.set_yticks([])
t = np.linspace(0, 2 * np.pi, 400)
ax.plot(np.cos(t), np.sin(t), color=MAVI)
kutu = dict(facecolor="white", edgecolor="none", pad=1.0, alpha=0.9)
for (px, py, ad, dx, dy, ha) in ((1, 0, "A(1, 0)", 0.05, 0.08, "left"), (0, 1, "B(0, 1)", 0.06, 0.08, "left"),
                                 (-1, 0, "C(−1, 0)", -0.05, 0.08, "right"), (0, -1, "D(0, −1)", 0.06, -0.16, "left")):
    nokta(ax, px, py, renk=YAZI)
    ax.text(px + dx, py + dy, ad, ha=ha, fontsize=12, bbox=kutu)
a = np.radians(50); px, py = np.cos(a), np.sin(a)
ax.plot([0, px], [0, py], color=KIRMIZI)
ax.plot([px, px], [0, py], "--", color=KIRMIZI, lw=1.6)
ax.plot([0, px], [0, 0], color=KIRMIZI, lw=2.6)
nokta(ax, px, py, renk=KIRMIZI)
ax.text(px + 0.06, py + 0.06, "P(x, y)", color=KIRMIZI, fontsize=12, bbox=kutu)
ax.text(px / 2 - 0.1, py / 2 + 0.06, "1", color=KIRMIZI, fontsize=13, ha="right")
ax.text(px + 0.05, py / 2, "y", color=KIRMIZI, fontsize=13)
ax.text(px / 2, -0.13, "x", color=KIRMIZI, fontsize=13, ha="center")
s = 0.07
ax.plot([px - s, px - s, px], [0, s, s], color=KIRMIZI, lw=1.2)
ax.text(px + 0.02, -0.13, "H", fontsize=12)
ax.text(-0.06, -0.13, "O", fontsize=12, ha="right")
kaydet(fig, __file__)
