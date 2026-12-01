import sys; sys.path.insert(0, "tools")
from cizim import *

# Serbest hareketli pistonlu kapta gaz, alttan ısıtılıyor
rng = np.random.default_rng(3)
fig, ax = sekil(3.4, 4.0)
ax.set_xlim(-0.6, 3.6); ax.set_ylim(-1.0, 4.4); ax.set_aspect("equal"); ax.axis("off")
ax.plot([0.3, 0.3, 2.7, 2.7], [4.2, 0.2, 0.2, 4.2], color=SOLUK, lw=1.8)
ax.add_patch(patches.Rectangle((0.32, 2.4), 2.36, 0.25, facecolor=CIZGI, edgecolor=SOLUK, lw=1.2))
ax.text(1.5, 2.52, "piston", ha="center", va="center", fontsize=10, color=YAZI)
ax.text(1.5, 3.5, "dış basınç\nsabit", ha="center", va="center", fontsize=10, color=SOLUK)
pts = []
while len(pts) < 7:
    p = (rng.uniform(0.6, 2.4), rng.uniform(0.5, 1.75))
    if all((p[0]-q[0])**2 + (p[1]-q[1])**2 > 0.45**2 for q in pts): pts.append(p)
for x, y in pts:
    ax.add_patch(patches.Circle((x, y), 0.13, facecolor=MAVI_ACIK, edgecolor=MAVI, lw=1.1))
ax.text(1.5, 2.12, "gaz", ha="center", va="center", fontsize=11, color=MAVI, fontweight="bold",
        bbox=dict(facecolor="white", edgecolor="none", pad=1))
# alev
for dx in (-0.4, 0, 0.4):
    ax.add_patch(patches.Ellipse((1.5 + dx, -0.35), 0.28, 0.6, facecolor=KIRMIZI_ACIK, edgecolor=KIRMIZI, lw=1.2))
ax.text(1.5, -0.95, "ısıtıcı", ha="center", fontsize=10.5, color=KIRMIZI)
kaydet(fig, __file__)
