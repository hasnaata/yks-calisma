import sys; sys.path.insert(0, "tools")
from cizim import *

# Sol: 1, 2, 4, 8, 16 (r = 2).  Orta: 16, 8, 4, 2, 1 (r = 1/2).  Sağ: 1, −2, 4, −8, 16 (r = −2).
fig, eks = plt.subplots(1, 3, figsize=(6.4, 3.3))
diziler = [([1, 2, 4, 8, 16], "r = 2", MAVI), ([16, 8, 4, 2, 1], "r = 1/2", YESIL), ([1, -2, 4, -8, 16], "r = −2", KIRMIZI)]
for ax, (t, ad, renk) in zip(eks, diziler):
    alt = -10 if min(t) < 0 else -1.5
    eksenler(ax, x=(0, 5.8), y=(alt, 18), izgara=True)
    for s in list(ax.texts): s.remove()
    ax.set_xticks(range(1, 6)); ax.set_xticklabels([str(i) for i in range(1, 6)], fontsize=10)
    ax.set_yticks([-8, -4, 4, 8, 12, 16] if alt < -2 else [4, 8, 12, 16])
    ax.set_yticklabels([str(v).replace("-", "−") for v in ax.get_yticks()], fontsize=10)
    for n, v in enumerate(t, 1): nokta(ax, n, v, renk=renk)
    if alt < -2:  # sıra numarasını noktanın öbür tarafına yaz
        ax.set_xticklabels([])
        for n, v in enumerate(t, 1): ax.text(n, 0.7 if v < 0 else -0.9, str(n), ha="center", va="bottom" if v < 0 else "top", fontsize=10, color=SOLUK)
    if ad != "r = −2": ax.plot(range(1, 6), t, ":", color=renk, lw=1.2)
    ax.set_title(ad, color=renk, fontsize=13)
    ax.text(5.9, 0, "n", va="center", fontsize=11, color=SOLUK)
fig.tight_layout(w_pad=1.2)
kaydet(fig, __file__)
