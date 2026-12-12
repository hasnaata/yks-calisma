import sys; sys.path.insert(0, "tools")
from cizim import *

# y = x² ile üç doğru: y = x − 1 (Δ = −3), y = 2x − 1 (Δ = 0, teğet (1, 1)), y = x + 2 (Δ = 9, (−1, 1) ve (2, 4)).
fig, eks = plt.subplots(1, 3, figsize=(6.4, 3.0))
xs = np.linspace(-2.3, 2.3, 200)
dogrular = [(lambda x: x - 1, "Δ < 0\nortak nokta yok", []),
            (lambda x: 2 * x - 1, "Δ = 0\nteğet", [(1, 1)]),
            (lambda x: x + 2, "Δ > 0\niki nokta", [(-1, 1), (2, 4)])]
for ax, (d, baslik, nok) in zip(eks, dogrular):
    eksenler(ax, x=(-2.5, 2.6), y=(-3.2, 5.2), izgara=False)
    ax.set_xticks([]); ax.set_yticks([])
    ax.plot(xs, xs**2, color=MAVI)
    ls = np.linspace(-2.5, 2.6, 50); ax.plot(ls, d(ls), color=KIRMIZI)
    for p in nok: nokta(ax, *p, renk=YESIL)
    ax.set_title(baslik, fontsize=12, color=YAZI, pad=22)
fig.tight_layout(w_pad=1.2)
kaydet(fig, __file__)
