import sys; sys.path.insert(0, "tools")
from cizim import *

# Üç panel: artan fonksiyonda kesen yükselir (> 0), azalanda alçalır (< 0), f(a) = f(b) ise kesen yataydır (= 0).
fig, axs = plt.subplots(1, 3, figsize=(6.5, 2.9))
paneller = (
    (lambda t: 0.6 + 0.09 * t ** 2, 0.9, 5.2, "artan", "ODH > 0", MAVI),
    (lambda t: 0.6 + 3.6 / (t + 0.6), 0.9, 5.2, "azalan", "ODH < 0", YESIL),
    (lambda t: 0.45 * (t - 3.05) ** 2 + 0.6, 1.1, 5.0, "f(a) = f(b)", "ODH = 0", SARI),
)
for ax, (f, a, b, ad, ozet, renk) in zip(axs, paneller):
    eksenler(ax, x=(-0.6, 6.2), y=(-0.5, 4.6), izgara=False)
    ax.set_xticks([]); ax.set_yticks([])
    xs = np.linspace(0.6, 5.6, 200); ax.plot(xs, f(xs), color=renk)
    fa, fb = f(np.array(a)), f(np.array(b))
    ax.plot([a, b], [fa, fb], "--", color=KIRMIZI, lw=1.6)
    for x0, y0, s in ((a, fa, "a"), (b, fb, "b")):
        ax.plot([x0, x0], [0, y0], ":", color=SOLUK, lw=1.2)
        nokta(ax, x0, y0, renk=KIRMIZI)
        ax.text(x0, -0.2, s, ha="center", va="top", fontsize=12)
    ax.text(3.1, 4.75, ad, ha="center", fontsize=13, fontweight="bold", color=renk)
    ax.text(3.1, -1.05, ozet, ha="center", va="top", fontsize=12, color=KIRMIZI)
fig.subplots_adjust(wspace=0.25)
kaydet(fig, __file__)
