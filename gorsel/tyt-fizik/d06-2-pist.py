import sys; sys.path.insert(0, "tools")
from cizim import *

# Yarıçapı 50 m olan dairesel pist; koşucu A'dan B'ye yarım tur.
fig, ax = sekil(4.2, 3.6); ax.set_aspect("equal"); ax.axis("off")
t = np.linspace(0, 2 * np.pi, 400)
ax.plot(np.cos(t), np.sin(t), color=CIZGI, lw=6)
u = np.linspace(np.pi, 0, 200)
ax.plot(np.cos(u), np.sin(u), color=MAVI, lw=2.2)
ax.annotate("", xy=(np.cos(0.25), np.sin(0.25)), xytext=(np.cos(0.35), np.sin(0.35)), arrowprops=dict(arrowstyle="-|>", color=MAVI, lw=2, mutation_scale=16))
nokta(ax, -1, 0); nokta(ax, 1, 0); nokta(ax, 0, 0, dolu=False, renk=SOLUK)
ax.text(-1.12, 0, "A", ha="right", va="center", fontsize=13)
ax.text(1.12, 0, "B", ha="left", va="center", fontsize=13)
ax.plot([0, 0.707 * 1], [0, -0.707], color=SOLUK, lw=1.2, ls="--")
ax.text(0.42, -0.25, "50 m", fontsize=11, color=SOLUK, rotation=-45, ha="center", va="center")
ax.set_xlim(-1.45, 1.45); ax.set_ylim(-1.2, 1.2)
kaydet(fig, __file__)
