import sys; sys.path.insert(0, "tools")
from cizim import *

# f(x) = x(x − 3)². 0 tek katlı kök (keser), 3 çift katlı kök (teğet). Yerel maks (1, 4), yerel min (3, 0).
fig, ax = sekil(5.4, 4.2)
eksenler(ax, x=(-1.0, 4.6), y=(-2.6, 5.6))
ax.set_xticks([1, 2, 3, 4]); ax.set_xticklabels(["1", "2", "3", "4"])
ax.set_yticks([1, 2, 3, 4, 5]); ax.set_yticklabels(["", "", "", "4", ""])
xs = np.linspace(-0.45, 4.25, 300)
ax.plot(xs, xs * (xs - 3)**2, color=MAVI)
ax.plot([1, 1], [0, 4], ":", color=SOLUK, lw=1.2); ax.plot([0, 1], [4, 4], ":", color=SOLUK, lw=1.2)
nokta(ax, 1, 4, renk=YESIL); nokta(ax, 3, 0, renk=KIRMIZI); nokta(ax, 0, 0, renk=SARI)
kutu = dict(facecolor="white", edgecolor="none", pad=1.2, alpha=0.9)
ax.text(1.2, 4.5, "yerel maks (1, 4)", color=YESIL, fontsize=12, bbox=kutu)
ax.text(3.0, -0.95, "teğet: çift katlı kök", color=KIRMIZI, fontsize=12, ha="center", bbox=kutu)
ax.text(0.2, -1.7, "keser: tek katlı kök", color=SARI, fontsize=12, bbox=kutu)
ax.text(4.2, 4.9, "f", color=MAVI, fontsize=14)
kaydet(fig, __file__)
