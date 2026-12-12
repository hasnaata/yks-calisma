import sys; sys.path.insert(0, "tools")
from cizim import *

# 1, 2, 4, 8, 16 terimlerinin birikimli toplamı (S_n) ve bir sonraki terim 2^n.
fig, ax = sekil(6, 4.2)
eksenler(ax, x=(0, 6), y=(0, 37), izgara=False)
for t in list(ax.texts): t.remove()
renkler = [MAVI, YESIL, SARI, KIRMIZI, "#5b3fa3"]
acik = [MAVI_ACIK, YESIL_ACIK, SARI_ACIK, KIRMIZI_ACIK, "#ece6f7"]
for n in range(1, 6):
    alt = 0
    for i in range(n):
        h = 2 ** i
        ax.add_patch(patches.Rectangle((n - 0.32, alt), 0.64, h, facecolor=acik[i], edgecolor=renkler[i], lw=1.3))
        if h >= 2:
            ax.text(n, alt + h / 2, str(h), ha="center", va="center", fontsize=10, color=renkler[i])
        alt += h
    ax.plot([n - 0.42, n + 0.42], [2 ** n, 2 ** n], "--", color=YAZI, lw=1.3)
    ax.text(n, 2 ** n + 0.6, f"$S_{n} = {alt}$", ha="center", va="bottom", fontsize=11, color=YAZI,
            bbox=dict(facecolor="white", edgecolor="none", pad=1, alpha=0.9))
ax.set_xticks(range(1, 6)); ax.set_yticks([0, 8, 16, 24, 32])
ax.text(6.25, 0, "n", va="center", fontsize=12, color=SOLUK)
ax.plot([0.25, 0.75], [34, 34], "--", color=YAZI, lw=1.3)
ax.text(0.85, 34, "kesikli çizgi: $2^n$", va="center", fontsize=11, color=YAZI)
kaydet(fig, __file__)
