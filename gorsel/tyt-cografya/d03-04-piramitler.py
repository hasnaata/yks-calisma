import sys; sys.path.insert(0, "tools")
from cizim import *

# Deneme 3, Soru 4: K ve L ülkelerinin nüfus piramitleri (temsilî). K düzgün üçgen, L arı kovanı.
gruplar = ["0-9", "10-19", "20-29", "30-39", "40-49", "50-59", "60-69", "70+"]
veri = {
    "K ülkesi": np.array([14, 12, 9.5, 6.5, 4.5, 2, 1, 0.5]),
    "L ülkesi": np.array([5, 5.5, 6, 6.5, 7, 7, 6.5, 6.5]),
}
fig, eks = plt.subplots(1, 2, figsize=(6.5, 3.9), sharey=True)
y = np.arange(len(gruplar))
for ax, (ad, v) in zip(eks, veri.items()):
    ax.barh(y, -v, height=0.86, color=MAVI_ACIK, edgecolor=MAVI, lw=0.8)
    ax.barh(y, v, height=0.86, color=KIRMIZI_ACIK, edgecolor=KIRMIZI, lw=0.8)
    for i, g in enumerate(gruplar):
        ax.text(0, i, g, ha="center", va="center", fontsize=10, color=YAZI,
                bbox=dict(boxstyle="round,pad=0.12", fc="white", ec="none", alpha=0.85))
    ax.set_xlim(-16, 16); ax.set_ylim(-0.7, len(gruplar) + 0.6)
    ax.set_xticks([-15, -10, -5, 0, 5, 10, 15])
    ax.set_xticklabels(["15", "10", "5", "0", "5", "10", "15"], fontsize=10)
    ax.set_yticks([])
    for s in ("top", "right", "left"): ax.spines[s].set_visible(False)
    ax.set_title(ad, fontsize=13, color=YAZI, pad=4)
    ax.text(-15.5, len(gruplar) - 0.2, "Erkek", fontsize=11, color=MAVI)
    ax.text(15.5, len(gruplar) - 0.2, "Kadın", fontsize=11, color=KIRMIZI, ha="right")
fig.supxlabel("Nüfusun yüzdesi (%)", fontsize=11, color=SOLUK)
fig.tight_layout()
kaydet(fig, __file__)
