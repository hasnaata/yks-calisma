import sys; sys.path.insert(0, "tools")
from cizim import *

# f(x) = x³ − 3x. Kökler −√3, 0, √3; yerel maks (−1, 2), yerel min (1, −2).
fig, ax = sekil(5.4, 4.4)
eksenler(ax, x=(-2.6, 2.6), y=(-3.4, 3.4))
ax.set_xticks([-2, -1, 1, 2]); ax.set_xticklabels(["−2", "−1", "1", "2"])
ax.set_yticks([-2, -1, 1, 2]); ax.set_yticklabels(["−2", "−1", "1", "2"])
xs = np.linspace(-2.25, 2.25, 300)
ax.plot(xs, xs**3 - 3*xs, color=MAVI)
ax.plot([-1, -1], [0, 2], ":", color=SOLUK, lw=1.2); ax.plot([1, 1], [0, -2], ":", color=SOLUK, lw=1.2)
nokta(ax, -1, 2, renk=YESIL); nokta(ax, 1, -2, renk=KIRMIZI)
kutu = dict(facecolor="white", edgecolor="none", pad=1.2, alpha=0.9)
ax.text(-1, 2.45, "yerel maks (−1, 2)", color=YESIL, fontsize=12, ha="center", bbox=kutu)
ax.text(1, -2.75, "yerel min (1, −2)", color=KIRMIZI, fontsize=12, ha="center", bbox=kutu)
r = 3 ** 0.5
for k in (-r, 0, r): nokta(ax, k, 0, renk=SARI)
ax.text(-r - 0.08, 0.3, "−√3", color=SARI, fontsize=12, ha="right", bbox=kutu)
ax.text(r + 0.1, -0.5, "√3", color=SARI, fontsize=12, bbox=kutu)
ax.text(2.25, 3.0, "f", color=MAVI, fontsize=14)
kaydet(fig, __file__)
