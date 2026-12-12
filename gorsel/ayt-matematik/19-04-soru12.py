import sys; sys.path.insert(0, "tools")
from cizim import *

# Yarıçapı 5 olan yarım çember, O merkez; dikdörtgenin alt kenarı çap üzerinde.
fig, ax = sekil(5.0, 3.0)
ax.axis("off"); ax.set_aspect("equal")
ax.set_xlim(-5.8, 5.8); ax.set_ylim(-1.0, 5.6)
t = np.linspace(0, np.pi, 300)
ax.plot(5*np.cos(t), 5*np.sin(t), color=MAVI)
ax.plot([-5, 5], [0, 0], color=MAVI)
a = 3.6; h = (25 - a*a) ** 0.5
ax.add_patch(patches.Rectangle((-a, 0), 2*a, h, facecolor=YESIL_ACIK, edgecolor=YESIL, lw=2))
ax.plot([0, a], [0, h], "--", color=KIRMIZI, lw=1.4)
nokta(ax, 0, 0, renk=YAZI); nokta(ax, a, h, renk=YAZI)
ax.text(0, -0.35, "O", ha="center", va="top", fontsize=13)
ax.text(1.45, 2.1, "5", color=KIRMIZI, fontsize=13)
ax.text(-5, -0.35, "A", ha="center", va="top", fontsize=13); ax.text(5, -0.35, "B", ha="center", va="top", fontsize=13)
kaydet(fig, __file__)
