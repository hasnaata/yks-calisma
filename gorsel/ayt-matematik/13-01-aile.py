import sys; sys.path.insert(0, "tools")
from cizim import *

# Solda 2^x, 3^x, 5^x; sağda (1/2)^x, (1/3)^x, (1/5)^x
fig, axs = plt.subplots(1, 2, figsize=(6.5, 3.4))
gruplar = (((2, 3, 5), ("2ˣ", "3ˣ", "5ˣ")), ((1/2, 1/3, 1/5), ("(1/2)ˣ", "(1/3)ˣ", "(1/5)ˣ")))
renkler = (SARI, MAVI, KIRMIZI)
for ax, (tabanlar, adlar) in zip(axs, gruplar):
    eksenler(ax, x=(-2.6, 2.6), y=(-0.5, 5.2), izgara=False)
    for a, ad, renk in zip(tabanlar, adlar, renkler):
        xs = np.linspace(-2.5, 2.5, 400); ys = a ** xs; m = ys <= 5.0
        ax.plot(xs[m], ys[m], color=renk, label="y = " + ad)
    ax.legend(loc="upper left" if tabanlar[0] > 1 else "upper right", fontsize=11, frameon=False)
    nokta(ax, 0, 1, renk=YAZI)
    ax.set_xticks([]); ax.set_yticks([1]); ax.set_yticklabels(["1"])
fig.subplots_adjust(wspace=0.3)
kaydet(fig, __file__)
