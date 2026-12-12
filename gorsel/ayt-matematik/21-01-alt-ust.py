import sys; sys.path.insert(0, "tools")
from cizim import *

# f(x) = x², [0, 2], n = 4, Δx = 0,5. Alt toplam (sol uçlar) 1,75; üst toplam (sağ uçlar) 3,75.
fig, axs = plt.subplots(1, 2, figsize=(6.4, 3.3))
t = np.linspace(0, 2.08, 200)
for ax, mod, baslik, renk, acik in ((axs[0], 0, "Alt toplam = 1,75", MAVI, MAVI_ACIK), (axs[1], 1, "Üst toplam = 3,75", KIRMIZI, KIRMIZI_ACIK)):
    eksenler(ax, x=(0, 2.35), y=(0, 4.6))
    ax.set_xticks([0.5, 1, 1.5, 2]); ax.set_xticklabels(["0,5", "1", "1,5", "2"])
    ax.set_yticks([1, 2, 3, 4]); ax.set_yticklabels(["1", "2", "3", "4"])
    for k in range(4):
        l = 0.5 * k; c = l + 0.5 * mod
        ax.add_patch(patches.Rectangle((l, 0), 0.5, c * c, facecolor=acik, edgecolor=renk, lw=1.4))
    ax.plot(t, t * t, color=YAZI)
    ax.set_title(baslik, color=renk, fontsize=13)
axs[0].text(1.25, 3.4, "y = x²", fontsize=12)
axs[1].text(0.15, 3.4, "y = x²", fontsize=12)
fig.tight_layout(w_pad=2)
kaydet(fig, __file__)
