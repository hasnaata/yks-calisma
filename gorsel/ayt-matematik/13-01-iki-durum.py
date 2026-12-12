import sys; sys.path.insert(0, "tools")
from cizim import *

# Solda f(x) = 2^x (artan), sağda f(x) = (1/2)^x (azalan); (−1, 1/a), (0, 1), (1, a) noktaları
fig, axs = plt.subplots(1, 2, figsize=(6.5, 3.6))
paneller = ((2.0, "a = 2 > 1: artan", MAVI, "y = 2ˣ"), (0.5, "a = 1/2: azalan", YESIL, "y = (1/2)ˣ"))
for ax, (a, baslik, renk, ad) in zip(axs, paneller):
    eksenler(ax, x=(-3.0, 3.0), y=(-0.6, 5.0), izgara=False)
    xs = np.linspace(-2.9, 2.9, 300); ys = a ** xs
    m = ys <= 4.8
    ax.plot(xs[m], ys[m], color=renk)
    etiketler = {-1: ("(−1, 1/2)" if a > 1 else "(−1, 2)"), 0: "(0, 1)", 1: ("(1, 2)" if a > 1 else "(1, 1/2)")}
    for x0 in (-1, 0, 1):
        y0 = a ** x0
        nokta(ax, x0, y0, renk=renk)
        if a > 1:
            dx, dy, ha = {-1: (-0.1, 0.35, "right"), 0: (-0.15, 0.3, "right"), 1: (0.2, -0.1, "left")}[x0]
        else:
            dx, dy, ha = {-1: (-0.2, -0.1, "right"), 0: (0.15, 0.3, "left"), 1: (0.1, 0.35, "left")}[x0]
        ax.text(x0 + dx, y0 + dy, etiketler[x0], ha=ha, fontsize=11, color=YAZI)
    ax.set_xticks([]); ax.set_yticks([])
    ax.text(0, 5.45, baslik, ha="center", fontsize=13, fontweight="bold", color=renk)
    ax.text(-1.6 if a > 1 else 1.6, 2.6, ad, ha="center", fontsize=12, color=renk)
fig.subplots_adjust(wspace=0.3)
kaydet(fig, __file__)
