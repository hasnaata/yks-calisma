import sys; sys.path.insert(0, "tools")
from cizim import *

# Üç sesin osiloskop görüntüsü: K temel ses, L daha tiz (frekans 2 katı), M daha şiddetli (genlik 2 katı).
fig, axs = plt.subplots(1, 3, figsize=(6.4, 2.6))
veri = [("K", 2, 1.0, MAVI), ("L", 4, 1.0, YESIL), ("M", 2, 2.0, KIRMIZI)]
x = np.linspace(0, 4, 800)
for ax, (ad, n, A, r) in zip(axs, veri):
    ax.set_xlim(0, 4); ax.set_ylim(-2.6, 2.6)
    ax.set_xticks(np.arange(0, 4.01, 1)); ax.set_yticks(np.arange(-2, 2.01, 1))
    ax.grid(True, color=CIZGI, lw=0.7)
    ax.tick_params(length=0, labelbottom=False, labelleft=False)
    for s in ax.spines.values(): s.set_color(SOLUK)
    ax.plot(x, A * np.sin(2 * np.pi * n * x / 4), color=r, lw=2)
    ax.set_title(ad, fontsize=14, color=YAZI)
fig.subplots_adjust(wspace=0.12)
kaydet(fig, __file__)
