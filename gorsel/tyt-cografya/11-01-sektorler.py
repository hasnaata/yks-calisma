import sys; sys.path.insert(0, "tools")
from cizim import *

# Temsilî iki ülkede çalışan nüfusun iş kollarına dağılımı (yüzde). Örnek değerlerdir.
fig, ax = sekil(6.4, 3.2)
kollar = ["Tarım", "Sanayi", "Hizmet"]
az = [65, 10, 25]; gel = [3, 25, 72]
x = np.arange(3); g = 0.36
b1 = ax.bar(x - g / 2, az, g, color=SARI_ACIK, edgecolor=SARI, lw=1.2, label="Az gelişmiş ülke")
b2 = ax.bar(x + g / 2, gel, g, color=MAVI_ACIK, edgecolor=MAVI, lw=1.2, label="Gelişmiş ülke")
for bars, renk in ((b1, SARI), (b2, MAVI)):
    for b in bars:
        ax.text(b.get_x() + b.get_width() / 2, b.get_height() + 1.5, f"%{int(b.get_height())}", ha="center", va="bottom", fontsize=11, color=renk)
ax.set_xticks(x); ax.set_xticklabels(kollar)
ax.set_ylim(0, 85); ax.set_yticks([])
for s in ("top", "right", "left"): ax.spines[s].set_visible(False)
ax.legend(frameon=False, fontsize=11, loc="upper center", ncol=2, bbox_to_anchor=(0.5, 1.12))
kaydet(fig, __file__)
