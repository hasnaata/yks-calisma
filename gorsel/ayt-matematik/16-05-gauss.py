import sys; sys.path.insert(0, "tools")
from cizim import *

# 1 + 2 + 3 + 4 + 5 merdiveni (mavi) ve aynı merdiven ters çevrilmiş (yeşil): birlikte 5 x 6 dikdörtgen.
fig, ax = sekil(5.6, 4.6)
ax.axis("off"); ax.set_aspect("equal")
n = 5
for k in range(1, n + 1):
    x = k - 1
    for j in range(k):
        ax.add_patch(patches.Rectangle((x, j), 1, 1, facecolor=MAVI_ACIK, edgecolor=MAVI, lw=1.4))
    for j in range(k, n + 1):
        ax.add_patch(patches.Rectangle((x, j), 1, 1, facecolor=YESIL_ACIK, edgecolor=YESIL, lw=1.4))
    ax.text(x + 0.5, -0.45, f"{k}+{n + 1 - k}", ha="center", va="top", fontsize=11, color=YAZI)
    ax.text(x + 0.5, k - 0.5, str(k), ha="center", va="center", fontsize=12, color=MAVI, fontweight="bold")
    ax.text(x + 0.5, k + (n + 1 - k) / 2, str(n + 1 - k), ha="center", va="center", fontsize=12, color=YESIL, fontweight="bold")
# boyut etiketleri
ax.annotate("", xy=(n + 0.35, 0), xytext=(n + 0.35, n + 1), arrowprops=dict(arrowstyle="<->", color=SOLUK, lw=1.2))
ax.text(n + 0.55, (n + 1) / 2, "6 kare", va="center", ha="left", fontsize=12, color=SOLUK)
ax.annotate("", xy=(0, n + 1.35), xytext=(n, n + 1.35), arrowprops=dict(arrowstyle="<->", color=SOLUK, lw=1.2))
ax.text(n / 2, n + 1.55, "5 sütun", ha="center", va="bottom", fontsize=12, color=SOLUK)
ax.text(n / 2, -1.25, "Her sütunda 6 kare, toplam 5 · 6 = 30", ha="center", va="top", fontsize=12, color=YAZI)
ax.text(n / 2, -1.95, "Mavi kareler bunun yarısı: 15", ha="center", va="top", fontsize=12, color=MAVI)
ax.set_xlim(-0.3, n + 1.9); ax.set_ylim(-2.6, n + 2.3)
kaydet(fig, __file__)
