import sys; sys.path.insert(0, "tools")
from cizim import *

# Deneme 5, Soru 26: f(x) = (x + 3)(x − 3)²/4, tanım kümesi (−5, 5). Tepe (−1, 8), x = 3'te eksene teğet.
f = lambda x: (x + 3) * (x - 3) ** 2 / 4
fig, ax = sekil(6, 4.8)
eksenler(ax, x=(-5.8, 5.9), y=(-34, 11))
ax.set_xticks(range(-5, 6)); ax.set_xticklabels([str(t).replace("-", "−") if t else "" for t in range(-5, 6)])
ax.set_yticks([-32, -24, -16, -8, 8]); ax.set_yticklabels(["−32", "−24", "−16", "−8", ""])
xs = np.linspace(-5, 5, 400); ax.plot(xs, f(xs), color=MAVI)
nokta(ax, -5, f(-5), renk=MAVI, dolu=False); nokta(ax, 5, f(5), renk=MAVI, dolu=False)
nokta(ax, -1, 8, renk=MAVI); ax.text(-1.9, 9.3, "(−1, 8)", color=MAVI, fontsize=12); ax.plot([-1, -1], [0, 8], ":", color=SOLUK, lw=1.1)
nokta(ax, -3, 0, renk=MAVI); nokta(ax, 3, 0, renk=MAVI)
ax.text(4.0, -6.5, "y = f(x)", color=MAVI, fontsize=13)
kaydet(fig, __file__)
