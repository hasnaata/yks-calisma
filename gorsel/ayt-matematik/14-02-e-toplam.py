import sys; sys.path.insert(0, "tools")
from cizim import *
from math import factorial

# e = 1/0! + 1/1! + 1/2! + ... kısmi toplamları: 1, 2, 2,5, 2,667, 2,708, 2,717, 2,718
fig, ax = sekil(5.8, 3.4)
n = np.arange(0, 7); t = np.cumsum([1 / factorial(k) for k in n])
for s in ("top", "right"): ax.spines[s].set_visible(False)
ax.bar(n, t, width=0.6, color=MAVI_ACIK, edgecolor=MAVI)
ax.axhline(np.e, color=KIRMIZI, ls="--", lw=1.3)
ax.text(6.45, np.e + 0.08, "e ≈ 2,718", color=KIRMIZI, fontsize=12, ha="right", va="bottom")
etiket = ["1", "2", "2,5", "2,667", "2,708", "2,717", "2,718"]
for k, (y, s) in enumerate(zip(t, etiket)):
    ax.text(k, y / 2, s, ha="center", va="center", fontsize=10.5, color=YAZI, rotation=90 if k >= 3 else 0)
ax.set_xticks(n); ax.set_xticklabels([str(k) for k in n]); ax.set_yticks([0, 1, 2, 3]); ax.set_ylim(0, 3.3)
ax.set_xlabel("toplanan son terim: 1/n!  (n)", fontsize=11, color=SOLUK)
kaydet(fig, __file__)
