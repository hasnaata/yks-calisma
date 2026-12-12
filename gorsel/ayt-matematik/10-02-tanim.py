import sys; sys.path.insert(0, "tools")
from cizim import *

# Birim çemberde α = 55°: P(cos α, sin α); OA = cos α, PA = sin α, OP = 1.
fig, ax = sekil(5.2, 5.0)
eksenler(ax, x=(-1.45, 1.6), y=(-1.4, 1.45), izgara=False)
ax.set_aspect("equal"); ax.set_xticks([]); ax.set_yticks([])
t = np.linspace(0, 2 * np.pi, 400)
ax.plot(np.cos(t), np.sin(t), color=MAVI)
kutu = dict(facecolor="white", edgecolor="none", pad=1.0, alpha=0.9)
for (px, py, ad, dx, dy, ha) in ((1, 0, "1", 0.05, -0.17, "left"), (0, 1, "1", -0.06, 0.06, "right"),
                                 (-1, 0, "−1", -0.05, -0.17, "right"), (0, -1, "−1", -0.06, -0.17, "right")):
    nokta(ax, px, py, renk=YAZI)
    ax.text(px + dx, py + dy, ad, ha=ha, fontsize=12)
a = np.radians(55); px, py = np.cos(a), np.sin(a)
ax.plot([0, px], [0, py], color=KIRMIZI)
ax.plot([px, px], [0, py], color=YESIL, lw=3)
ax.plot([0, px], [0, 0], color=SARI, lw=3.4)
nokta(ax, px, py, renk=KIRMIZI)
ax.text(px + 0.06, py + 0.07, "P(cos α, sin α)", color=KIRMIZI, fontsize=12, bbox=kutu)
ax.text(px / 2 - 0.08, py / 2 + 0.08, "1", color=KIRMIZI, fontsize=13, ha="right")
ax.text(px + 0.06, py / 2, "sin α", color=YESIL, fontsize=12, fontweight="bold")
ax.text(px / 2, -0.17, "cos α", color=SARI, fontsize=12, ha="center", fontweight="bold")
s = 0.07
ax.plot([px - s, px - s, px], [0, s, s], color=YESIL, lw=1.2)
aci(ax, (0, 0), (1, 0), (px, py), r=0.22, ad="α", renk=MAVI)
ax.text(px + 0.02, 0.05, "A", fontsize=12)
ax.text(-0.06, -0.17, "O", fontsize=12, ha="right")
kaydet(fig, __file__)
