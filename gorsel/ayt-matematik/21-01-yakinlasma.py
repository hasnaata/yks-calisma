import sys; sys.path.insert(0, "tools")
from cizim import *

# f(x) = x², [0, 2]. Mavi: alt toplam dikdörtgenleri. Kırmızı şerit: üst toplamın fazlası.
# n = 4: alt 1,75, üst 3,75, fark 2. n = 16: alt 2,421875, üst 2,921875, fark 0,5.
fig, axs = plt.subplots(1, 2, figsize=(6.4, 3.3))
t = np.linspace(0, 2.08, 200)
for ax, n, baslik in ((axs[0], 4, "n = 4: fark 2"), (axs[1], 16, "n = 16: fark 0,5")):
    eksenler(ax, x=(0, 2.35), y=(0, 4.6))
    ax.set_xticks([1, 2]); ax.set_xticklabels(["1", "2"])
    ax.set_yticks([1, 2, 3, 4]); ax.set_yticklabels(["1", "2", "3", "4"])
    d = 2 / n
    for k in range(n):
        l = d * k; r = l + d
        ax.add_patch(patches.Rectangle((l, l * l), d, r * r - l * l, facecolor=KIRMIZI_ACIK, edgecolor=KIRMIZI, lw=0.9))
        ax.add_patch(patches.Rectangle((l, 0), d, l * l, facecolor=MAVI_ACIK, edgecolor=MAVI, lw=0.9))
    ax.plot(t, t * t, color=YAZI)
    ax.set_title(baslik, fontsize=13)
fig.tight_layout(w_pad=2)
kaydet(fig, __file__)
