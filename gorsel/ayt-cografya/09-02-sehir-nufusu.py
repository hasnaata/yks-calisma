import sys; sys.path.insert(0, "tools")
from cizim import *

# Dünyada şehirde yaşayan nüfusun oranı (%), MEBİ konu özeti. 2050 öngörüdür.
yil = ["1960", "2020", "2050\n(öngörü)"]
oran = [44, 66, 70]
fig, ax = sekil(5.2, 3.4)
x = np.arange(3)
ax.bar(x[:2], [100 - o for o in oran[:2]], bottom=oran[:2], color="none", edgecolor=CIZGI, width=0.64, lw=1.2, hatch="")
ax.bar(x, oran, color=[YESIL, YESIL, YESIL_ACIK], edgecolor=YESIL, width=0.64, lw=1.4)
ax.bar(x[2], 30, bottom=70, color="none", edgecolor=CIZGI, width=0.64, lw=1.2)
for i, o in enumerate(oran):
    ax.text(i, o / 2, f"%{o}" if i < 2 else f"yaklaşık\n%{o}", ha="center", va="center", fontsize=11,
            color="white" if i < 2 else YESIL, fontweight="bold")
ax.text(0, 72, "kırsal", ha="center", va="center", fontsize=11, color=SOLUK)
ax.set_xticks(x); ax.set_xticklabels(yil, fontsize=11)
ax.set_ylim(0, 100); ax.set_yticks([0, 25, 50, 75, 100]); ax.set_ylabel("Nüfusun yüzdesi")
ax.set_yticklabels(["%0", "%25", "%50", "%75", "%100"])
for s in ("top", "right"): ax.spines[s].set_visible(False)
kaydet(fig, __file__)
