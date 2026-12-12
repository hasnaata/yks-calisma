import sys; sys.path.insert(0, "tools")
from cizim import *

# Dünya nüfusu (milyar), MEBİ konu özetindeki değerler. Son iki sütun öngörüdür.
etiket = ["10–12 bin\nyıl önce", "1650", "2024", "2050\n(öngörü)", "2100\n(öngörü)"]
deger = [0.08, 0.5, 8.0, 9.7, 10.9]
yazi_ = ["80 milyon", "500 milyon", "8 milyar+", "9,7 milyar", "10,9 milyar"]
fig, ax = sekil(6.2, 3.6)
x = np.arange(len(deger))
renk = [MAVI, MAVI, MAVI, MAVI_ACIK, MAVI_ACIK]
ax.bar(x, deger, color=renk, edgecolor=MAVI, width=0.62, lw=1.4)
for i, (d, t) in enumerate(zip(deger, yazi_)):
    ax.text(i, d + 0.25, t, ha="center", va="bottom", fontsize=11, color=YAZI)
ax.set_xticks(x); ax.set_xticklabels(etiket, fontsize=11)
ax.set_ylim(0, 12.5); ax.set_yticks([0, 2, 4, 6, 8, 10, 12]); ax.set_ylabel("Nüfus (milyar)")
for s in ("top", "right"): ax.spines[s].set_visible(False)
ax.grid(axis="y", color=CIZGI, lw=0.6); ax.set_axisbelow(True)
kaydet(fig, __file__)
