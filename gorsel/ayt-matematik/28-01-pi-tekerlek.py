import sys; sys.path.insert(0, "tools")
from cizim import *

# Çapı 1 birim olan tekerlek kaymadan bir tur döner: aldığı yol çevresidir, yani π ≈ 3,14 birim.
fig, ax = sekil(6.4, 2.4)
r = 0.5
ax.plot([-0.3, 3.75], [0, 0], color=SOLUK, lw=1.2)
for t in range(4):
    ax.plot([t, t], [-0.05, 0.05], color=SOLUK, lw=1.2)
    ax.text(t, -0.12, str(t), ha="center", va="top", color=SOLUK, fontsize=12)
for cx, renk in [(0, MAVI), (np.pi, MAVI)]:
    ax.add_patch(patches.Circle((cx, r), r, facecolor=MAVI_ACIK, edgecolor=renk, lw=2))
    ax.plot([cx, cx], [0, 2 * r], color=SOLUK, lw=1, ls="--")
    ax.plot(cx, 0, "o", color=KIRMIZI, markersize=7, zorder=5)
ax.text(-0.6, 0.5, "çap = 1", ha="right", va="center", fontsize=12, color=SOLUK)
ax.plot([0, np.pi], [0, 0], color=KIRMIZI, lw=3.5, solid_capstyle="butt")
ax.annotate("", xy=(np.pi, -0.55), xytext=(0, -0.55), arrowprops=dict(arrowstyle="<->", color=KIRMIZI, lw=1.4))
ax.text(np.pi / 2, -0.62, "bir tur = π ≈ 3,14", ha="center", va="top", color=KIRMIZI, fontsize=13)
ax.annotate("", xy=(2.2, 1.0), xytext=(0.9, 1.0), arrowprops=dict(arrowstyle="->", color=SOLUK, lw=1.4))
ax.text(1.55, 1.08, "yuvarlanır", ha="center", va="bottom", color=SOLUK, fontsize=12)
ax.set_xlim(-1.7, 3.9); ax.set_ylim(-1.0, 1.35); ax.set_aspect("equal"); ax.axis("off")
kaydet(fig, __file__)
