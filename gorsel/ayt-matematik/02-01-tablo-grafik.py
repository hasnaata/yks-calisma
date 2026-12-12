import sys; sys.path.insert(0, "tools")
from cizim import *

# f(x) = x² − 2x − 3; tablo noktaları x = −2..4: 5, 0, −3, −4, −3, 0, 5
fig, ax = sekil(5.2, 5.0)
eksenler(ax, x=(-3.2, 5.2), y=(-5.2, 6.2)); ax.set_aspect(0.75)
ax.set_xticks(range(-3, 6)); ax.set_yticks(range(-5, 7))
ax.set_xticklabels([str(t).replace("-", "−") if t in (1, 2) else "" for t in range(-3, 6)])
ax.set_yticklabels([str(t).replace("-", "−") if t in (-4, -3) else "" for t in range(-5, 7)])
xs = np.linspace(-2.25, 4.25, 300); ax.plot(xs, xs**2 - 2*xs - 3, color=MAVI)
for x in range(-2, 5):
    nokta(ax, x, x*x - 2*x - 3, renk=KIRMIZI if x == 1 else MAVI)
kutu = dict(facecolor="white", edgecolor="none", pad=1.0, alpha=0.9)
ax.text(1.2, -4.6, "(1, −4)", color=KIRMIZI, fontsize=12, bbox=kutu)
ax.text(0.15, -2.75, "(0, −3)", color=MAVI, fontsize=12, bbox=kutu)
ax.text(-1.15, -0.3, "(−1, 0)", color=MAVI, fontsize=12, ha="right", va="top", bbox=kutu)
ax.text(3.15, -0.3, "(3, 0)", color=MAVI, fontsize=12, ha="left", va="top", bbox=kutu)
ax.text(-1.8, 5, "(−2, 5)", color=MAVI, fontsize=12, ha="left", va="center", bbox=kutu)
ax.text(3.8, 5, "(4, 5)", color=MAVI, fontsize=12, ha="right", va="center", bbox=kutu)
ax.text(1, 3, "y = x² − 2x − 3", color=MAVI, fontsize=12, ha="center", va="center", bbox=kutu)
kaydet(fig, __file__)
