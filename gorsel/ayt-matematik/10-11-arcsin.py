import sys; sys.path.insert(0, "tools")
from cizim import *

# y = sin x (−π/2 ile π/2 arası) ve tersi y = arcsin x: y = x doğrusuna göre simetrik.
fig, ax = sekil(5.0, 5.0)
eksenler(ax, x=(-1.9, 1.9), y=(-1.9, 1.9), izgara=True)
ax.set_aspect("equal")
t = np.linspace(-np.pi / 2, np.pi / 2, 300)
ax.plot(t, np.sin(t), color=KIRMIZI, lw=2.0, ls="--", label="y = sin x")
u = np.linspace(-1, 1, 300)
ax.plot(u, np.arcsin(u), color=MAVI, lw=2.6, label="y = arcsin x")
ax.plot([-1.8, 1.8], [-1.8, 1.8], color=SOLUK, lw=1.1, ls=":")
ax.text(1.62, 1.3, "y = x", color=SOLUK, fontsize=11, ha="left", va="center")
nokta(ax, 1, np.pi / 2, renk=MAVI); nokta(ax, -1, -np.pi / 2, renk=MAVI)
nokta(ax, np.pi / 2, 1, renk=KIRMIZI); nokta(ax, -np.pi / 2, -1, renk=KIRMIZI)
ax.legend(loc="lower right", fontsize=11.5, framealpha=1, edgecolor=CIZGI)
ax.set_xticks([-np.pi / 2, -1, 1, np.pi / 2]); ax.set_xticklabels(["−π/2", "−1", "1", "π/2"], fontsize=10)
ax.set_yticks([-np.pi / 2, -1, 1, np.pi / 2]); ax.set_yticklabels(["−π/2", "−1", "1", "π/2"], fontsize=10)
kaydet(fig, __file__)
