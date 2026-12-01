import sys; sys.path.insert(0, "tools")
from cizim import *

# Soru 8: aynı ayarlı osiloskopta K, L, M seslerinin görüntüsü.
# K: genlik 2 kare, 2 dalga; L: genlik 1 kare, 4 dalga; M: genlik 1 kare, 2 dalga.
fig, axs = plt.subplots(1, 3, figsize=(6.4, 2.6))
veri = [("K", 2, 2.0), ("L", 4, 1.0), ("M", 2, 1.0)]
x = np.linspace(0, 4, 800)
for ax, (ad, n, A) in zip(axs, veri):
    ax.set_xlim(0, 4); ax.set_ylim(-2.6, 2.6)
    ax.set_xticks(np.arange(0, 4.01, 1)); ax.set_yticks(np.arange(-2, 2.01, 1))
    ax.grid(True, color=CIZGI, lw=0.7)
    ax.tick_params(length=0, labelbottom=False, labelleft=False)
    for s in ax.spines.values(): s.set_color(SOLUK)
    ax.plot(x, A * np.sin(2 * np.pi * n * x / 4), color=MAVI, lw=2)
    ax.set_title(ad, fontsize=14, color=YAZI)
fig.subplots_adjust(wspace=0.12)
kaydet(fig, __file__)
