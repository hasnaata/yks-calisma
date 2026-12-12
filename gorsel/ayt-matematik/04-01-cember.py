import sys; sys.path.insert(0, "tools")
from cizim import *

# x² + y² = 25 (merkez O, yarıçap 5) ve x + y = 7; kesişim (3, 4) ve (4, 3).
fig, ax = sekil(5.0, 5.0)
eksenler(ax, x=(-6.2, 7.6), y=(-6.2, 7.6)); ax.set_aspect("equal")
ax.set_xticks(range(-5, 8)); ax.set_yticks(range(-5, 8))
lab = lambda v: str(v).replace("-", "−") if v in (-5, 5, 7) else ""
ax.set_xticklabels([lab(v) for v in range(-5, 8)]); ax.set_yticklabels([lab(v) for v in range(-5, 8)])
u = np.linspace(0, 2 * np.pi, 300); ax.plot(5 * np.cos(u), 5 * np.sin(u), color=MAVI)
xs = np.array([-0.4, 7.4]); ax.plot(xs, 7 - xs, color=KIRMIZI)
ax.plot([0, -3], [0, -4], "--", color=SARI, lw=1.6); ax.text(-2.4, -1.6, "5", color=SARI, fontsize=13)
nokta(ax, 3, 4, "(3, 4)", dx=0.25, dy=0.35, renk=YESIL); nokta(ax, 4, 3, "(4, 3)", dx=0.3, dy=0.2, renk=YESIL)
ax.text(-5.9, 5.4, "x² + y² = 25", color=MAVI, fontsize=12.5)
ax.text(2.6, 6.6, "x + y = 7", color=KIRMIZI, fontsize=12.5)
kaydet(fig, __file__)
