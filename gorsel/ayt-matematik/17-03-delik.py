import sys; sys.path.insert(0, "tools")
from cizim import *

# Sol: f(x) = (x^3 - 4x^2 + x + 6)/(x - 2), x = 2'de tanımsız (boş nokta).
# Sağ: g(x) = x^2 - 2x - 3, her yerde tanımlı; g(2) = -3 (dolu nokta).
fig, (a1, a2) = plt.subplots(1, 2, figsize=(6.4, 4.2))
xs = np.linspace(-1.55, 3.55, 300)
for ax, renk in ((a1, KIRMIZI), (a2, MAVI)):
    eksenler(ax, x=(-2, 4.2), y=(-5, 3))
    ax.set_xticks([-1, 1, 2, 3]); ax.set_yticks([-4, -3, -2, -1, 1, 2])
    ax.set_xticklabels([]); ax.set_yticklabels([])
    for t, s in ((-1, "−1"), (1, "1"), (2, "2"), (3, "3")):
        if t in (-1, 3):
            ax.text(t + (-0.35 if t == -1 else 0.35), -0.2, s, ha="center", va="top", color=YAZI, fontsize=12)
        else:
            ax.text(t, 0.25, s, ha="center", va="bottom", color=YAZI, fontsize=12)
    for t, s in ((-3, "−3"), (-4, "−4")):
        ax.text(-0.15, t, s, ha="right", va="center", color=YAZI, fontsize=12)
    ax.plot(xs, xs**2 - 2 * xs - 3, color=renk)
    ax.plot([2, 2], [0, -3], ls="--", color=SOLUK, lw=1.2)
    ax.plot([0, 2], [-3, -3], ls="--", color=SOLUK, lw=1.2)
nokta(a1, 2, -3, renk=KIRMIZI, dolu=False)
nokta(a2, 2, -3, renk=MAVI, dolu=True)
a1.text(4.1, -4.6, "f(2) tanımsız", color=KIRMIZI, fontsize=12, ha="right")
a2.text(4.1, -4.6, "g(2) = −3", color=MAVI, fontsize=12, ha="right")
a1.set_title("f(x) = (x³ − 4x² + x + 6) / (x − 2)", color=KIRMIZI, fontsize=10.5, y=-0.12)
a2.set_title("g(x) = x² − 2x − 3", color=MAVI, fontsize=12, y=-0.12)
fig.tight_layout(w_pad=2)
kaydet(fig, __file__)
