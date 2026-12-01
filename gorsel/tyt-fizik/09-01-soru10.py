import sys; sys.path.insert(0, "tools")
from cizim import *

# Soru 10: aynı gergin ipte oluşturulan K ve L dalgaları, kareli zeminde.
# K: dalga boyu 2 kare, genlik 2 kare. L: dalga boyu 4 kare, genlik 1 kare.
fig, axs = plt.subplots(2, 1, figsize=(5.0, 3.6))
for ax, ad, lam, A in ((axs[0], "K", 2, 2), (axs[1], "L", 4, 1)):
    ax.set_aspect("equal"); ax.axis("off")
    for gx in range(0, 9): ax.plot([gx, gx], [-2.5, 2.5], color=CIZGI, lw=0.7)
    for gy in (-2, -1, 0, 1, 2): ax.plot([0, 8], [gy, gy], color=CIZGI, lw=0.7)
    x = np.linspace(0, 8, 400)
    ax.plot(x, A * np.sin(2 * np.pi * x / lam), color=MAVI if ad == "K" else KIRMIZI)
    ax.text(-0.5, 0, ad, ha="right", va="center", fontsize=15, fontweight="bold")
    ax.set_xlim(-1.2, 8.3); ax.set_ylim(-2.4, 2.4)
fig.subplots_adjust(hspace=0.15)
kaydet(fig, __file__)
