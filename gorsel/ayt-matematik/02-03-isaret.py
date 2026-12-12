import sys; sys.path.insert(0, "tools")
from cizim import *

# f(x) = x² + 2x − 3: a > 0, tepe y ekseninin solunda (r < 0 → b > 0), f(0) < 0 → c < 0, iki kök → Δ > 0
fig, ax = sekil(5.4, 4.6)
eksenler(ax, x=(-4.5, 3), y=(-5, 5), izgara=False)
ax.set_xticks([]); ax.set_yticks([])
xs = np.linspace(-4.2, 2.2, 200); ax.plot(xs, xs**2 + 2 * xs - 3, color=MAVI)
kutu = dict(facecolor="white", edgecolor="none", pad=1.2, alpha=0.9)
ax.plot([-1, -1], [-4, 0], "--", color=SARI, lw=1.4)
nokta(ax, -1, -4, renk=KIRMIZI); ax.text(-1.2, -4.6, "T(r, k)", color=KIRMIZI, fontsize=12, ha="center", bbox=kutu)
ax.text(-1, 0.3, "r < 0", color=SARI, fontsize=12, ha="center", bbox=kutu)
nokta(ax, 0, -3, renk=YESIL); ax.text(0.2, -3.3, "(0, c),  c < 0", color=YESIL, fontsize=12, va="top", bbox=kutu)
nokta(ax, -3, 0, renk=MAVI); nokta(ax, 1, 0, renk=MAVI)
ax.text(1.62, 1.2, "kollar yukarı\na > 0", color=MAVI, fontsize=12, bbox=kutu)
ax.text(-3.3, 3.8, "iki kök\nΔ > 0", color=MAVI, fontsize=12, bbox=kutu)
kaydet(fig, __file__)
