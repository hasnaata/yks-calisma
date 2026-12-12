import sys; sys.path.insert(0, "tools")
from cizim import *

# Soru 8: bir ülkenin nüfus piramidi (temsilî). Taban, üstündeki gruplardan dar: doğumlar son yıllarda azalmış.
gruplar = ["0-4", "5-9", "10-14", "15-19", "20-24", "25-29", "30-34", "35-39", "40-44", "45-49", "50-54", "55-59", "60-64", "65-69", "70-74", "75+"]
v = np.array([3.0, 3.4, 3.9, 4.3, 4.6, 4.5, 4.2, 3.8, 3.3, 2.8, 2.3, 1.8, 1.4, 1.0, 0.7, 0.6])
fig, ax = sekil(6.0, 4.4)
y = np.arange(len(v))
ax.barh(y, -v, height=0.88, color=MAVI_ACIK, edgecolor=MAVI, lw=0.8)
ax.barh(y, v * 0.98, height=0.88, color=KIRMIZI_ACIK, edgecolor=KIRMIZI, lw=0.8)
for i, g in enumerate(gruplar):
    ax.text(0, i, g, ha="center", va="center", fontsize=8.5, color=YAZI,
            bbox=dict(boxstyle="round,pad=0.12", fc="white", ec="none", alpha=0.85))
ax.set_xlim(-5.5, 5.5); ax.set_ylim(-0.8, len(v) - 0.2)
ax.set_xticks([-4, -2, 0, 2, 4]); ax.set_xticklabels(["4", "2", "0", "2", "4"])
ax.set_xlabel("Nüfusun yüzdesi (%)", fontsize=11, color=SOLUK)
ax.set_yticks([])
for s in ("top", "right", "left"): ax.spines[s].set_visible(False)
ax.text(-5.3, len(v) - 1, "Erkek", fontsize=12, color=MAVI)
ax.text(5.3, len(v) - 1, "Kadın", fontsize=12, color=KIRMIZI, ha="right")
kaydet(fig, __file__)
