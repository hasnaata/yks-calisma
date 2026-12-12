import sys; sys.path.insert(0, "tools")
from cizim import *

# x² + y² − 2x + 4y + k = 0: merkez (1, −2), r² = 5 − k.
fig, ax = sekil(5.6, 4.8)
eksenler(ax, x=(-3.2, 7.4), y=(-5.9, 1.6))
ax.set_aspect("equal")
ax.set_xticks([]); ax.set_yticks([])
t = np.linspace(0, 2 * np.pi, 400)
kutu = dict(facecolor="white", edgecolor="none", pad=1.2, alpha=0.95)
for k, renk, yy in [(-4, MAVI, 0.3), (1, YESIL, -0.7), (4, SARI, -1.7)]:
    r = np.sqrt(5 - k)
    ax.plot(1 + r * np.cos(t), -2 + r * np.sin(t), color=renk)
nokta(ax, 1, -2, renk=KIRMIZI)
ax.annotate("k = 5: tek nokta (1, −2)", xy=(1.05, -2.05), xytext=(1.6, -5.4), color=KIRMIZI, fontsize=11.5,
            arrowprops=dict(arrowstyle="->", color=KIRMIZI, lw=1.2), bbox=kutu)
ax.text(4.3, -1.0, "k = −4: r = 3", color=MAVI, fontsize=11.5, bbox=kutu)
ax.text(4.3, -2.0, "k = 1: r = 2", color=YESIL, fontsize=11.5, bbox=kutu)
ax.text(4.3, -3.0, "k = 4: r = 1", color=SARI, fontsize=11.5, bbox=kutu)
ax.text(4.3, -4.0, "k = 6: boş küme", color=SOLUK, fontsize=11.5, bbox=kutu)
kaydet(fig, __file__)
