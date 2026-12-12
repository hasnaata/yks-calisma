import sys; sys.path.insert(0, "tools")
from cizim import *

# Deneme 10, Soru 4: K ülkesinin nüfus piramidi (temsilî, çan tipi).
# Taban (0-4, 5-9) üstündeki 10-24 gruplarından geniş; orta yaşlar geniş; üst kısım yavaş daralıyor.
gruplar = ["0-4", "5-9", "10-14", "15-19", "20-24", "25-29", "30-34", "35-39",
           "40-44", "45-49", "50-54", "55-59", "60-64", "65-69", "70-74", "75+"]
v = np.array([3.4, 3.3, 2.7, 2.5, 2.6, 3.1, 3.5, 3.6, 3.6, 3.5, 3.3, 3.1, 2.8, 2.4, 1.9, 2.0])
fig, ax = plt.subplots(figsize=(5.6, 4.6))
y = np.arange(len(gruplar))
ax.barh(y, -v, height=0.86, color=MAVI_ACIK, edgecolor=MAVI, lw=0.8)
ax.barh(y, v, height=0.86, color=KIRMIZI_ACIK, edgecolor=KIRMIZI, lw=0.8)
for i, g in enumerate(gruplar):
    ax.text(0, i, g, ha="center", va="center", fontsize=9.5, color=YAZI,
            bbox=dict(boxstyle="round,pad=0.1", fc="white", ec="none", alpha=0.85))
ax.set_xlim(-4.6, 4.6); ax.set_ylim(-0.7, len(gruplar) + 0.8)
ax.set_xticks([-4, -3, -2, -1, 0, 1, 2, 3, 4])
ax.set_xticklabels(["4", "3", "2", "1", "0", "1", "2", "3", "4"], fontsize=10)
ax.set_yticks([])
for s in ("top", "right", "left"): ax.spines[s].set_visible(False)
ax.set_title("K ülkesi", fontsize=13, color=YAZI, pad=4)
ax.text(-4.5, len(gruplar) - 0.1, "Erkek", fontsize=11, color=MAVI)
ax.text(4.5, len(gruplar) - 0.1, "Kadın", fontsize=11, color=KIRMIZI, ha="right")
ax.set_xlabel("Nüfusun yüzdesi (%)", fontsize=11, color=SOLUK)
fig.tight_layout()
kaydet(fig, __file__)
