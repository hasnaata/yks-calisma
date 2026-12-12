import sys; sys.path.insert(0, "tools")
from cizim import *

# İki eksene de teğet, r = 2 olan dört çember; merkezleri (±2, ±2)
fig, ax = sekil(5.6, 5.6)
eksenler(ax, x=(-5.6, 5.6), y=(-5.6, 5.6))
ax.set_aspect("equal")
ax.set_xticks(range(-5, 6)); ax.set_xticklabels([""] * 11)
ax.set_yticks(range(-5, 6)); ax.set_yticklabels([""] * 11)
t = np.linspace(0, 2 * np.pi, 400)
kutu = dict(facecolor="white", edgecolor="none", pad=1.2, alpha=0.9)
veri = [((2, 2), MAVI, "I. bölge\nM(r, r)"), ((-2, 2), YESIL, "II. bölge\nM(−r, r)"),
        ((-2, -2), SARI, "III. bölge\nM(−r, −r)"), ((2, -2), KIRMIZI, "IV. bölge\nM(r, −r)")]
for (a, b), renk, ad in veri:
    ax.plot(a + 2 * np.cos(t), b + 2 * np.sin(t), color=renk)
    nokta(ax, a, b, renk=renk)
    ax.plot([a, a], [b, 0], color=renk, lw=1.2, ls="--"); ax.plot([a, 0], [b, b], color=renk, lw=1.2, ls="--")
    ax.text(a * 1.95, b * 2.45, ad, color=renk, ha="center", va="center", fontsize=11.5, bbox=kutu)
kaydet(fig, __file__)
