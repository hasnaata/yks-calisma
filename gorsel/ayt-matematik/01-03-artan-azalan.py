import sys; sys.path.insert(0, "tools")
from cizim import *

# Üç panel: artan, azalan, sabit. Her panelde x1 < x2 ve f(x1), f(x2) karşılaştırılır.
fig, axs = plt.subplots(1, 3, figsize=(6.5, 2.9))
egriler = (
    (lambda t: 0.6 + 0.09 * t ** 2, "artan", "f(x₁) < f(x₂)", MAVI),
    (lambda t: 0.6 + 3.6 / (t + 0.6), "azalan", "f(x₁) > f(x₂)", YESIL),
    (lambda t: 1.8 + 0 * t, "sabit", "f(x₁) = f(x₂)", SARI),
)
for ax, (f, ad, ozet, renk) in zip(axs, egriler):
    eksenler(ax, x=(-0.6, 6.2), y=(-0.5, 4.6), izgara=False)
    ax.set_xticks([]); ax.set_yticks([])
    xs = np.linspace(0.6, 5.6, 200); ax.plot(xs, f(xs), color=renk)
    for x0, s in ((2.0, "x₁"), (4.4, "x₂")):
        y0 = f(np.array(x0))
        ax.plot([x0, x0], [0, y0], ":", color=SOLUK, lw=1.2); ax.plot([0, x0], [y0, y0], ":", color=SOLUK, lw=1.2)
        nokta(ax, x0, y0, renk=renk)
        ax.text(x0, -0.2, s, ha="center", va="top", fontsize=12)
    ax.text(3.1, 4.75, ad, ha="center", fontsize=14, fontweight="bold", color=renk)
    ax.text(3.1, -1.15, ozet, ha="center", va="top", fontsize=12, color=YAZI)
fig.subplots_adjust(wspace=0.25)
kaydet(fig, __file__)
