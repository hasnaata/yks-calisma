import sys; sys.path.insert(0, "tools")
from cizim import *

# Türkiye'de orman alanı (hektar; MEBİ konu özeti d99e23525d)
yil = [1973, 1999, 2004, 2018, 2020, 2023]
alan = [20199296, 20763248, 21188747, 22343000, 22933000, 23363000]
fig, ax = sekil(6.2, 3.3)
m = [a / 1e6 for a in alan]
x = np.arange(len(yil))
ax.bar(x, m, color=YESIL_ACIK, edgecolor=YESIL, width=0.6)
for xx, y in zip(x, m):
    ax.text(xx, y + 0.3, f"{y:.1f}".replace(".", ","), ha="center", va="bottom", fontsize=11, color=YESIL, weight="bold")
ax.set_ylim(0, 26); ax.set_yticks([0, 5, 10, 15, 20, 25])
ax.set_xticks(x); ax.set_xticklabels([str(y) for y in yil], fontsize=11.5, color=YAZI)
ax.set_ylabel("Milyon hektar", fontsize=11)
ax.grid(True, axis="y", color=CIZGI, lw=0.6); ax.set_axisbelow(True)
for s_ in ("top", "right"): ax.spines[s_].set_visible(False)
kaydet(fig, __file__)
