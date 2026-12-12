import sys; sys.path.insert(0, "tools")
from cizim import *

# Tarımın Türkiye ekonomisindeki yeri (%; MEBİ konu özeti d99e23525d)
seriler = [
    ("Köy nüfusu", [1927, 1950, 1980, 2000, 2019, 2023], [75.8, 74.9, 56.0, 35.0, 7.2, 7.0], SARI),
    ("Tarımsal iş gücü", [1955, 1980, 2000, 2019, 2023], [77.3, 59.9, 35.2, 18.2, 13.4], KIRMIZI),
    ("GSMH'deki pay", [1927, 1950, 1980, 2000, 2019, 2023], [54.8, 47.1, 25.6, 9.8, 6.4, 6.2], YESIL),
    ("İhracattaki pay", [1975, 1985, 1995, 2000, 2019, 2022], [56.6, 21.6, 10.7, 7.2, 3.1, 3.1], MAVI),
]
fig, ax = sekil(6.4, 3.8)
for ad, x, y, renk in seriler:
    ax.plot(x, y, color=renk, marker="o", markersize=5, lw=2)
ax.set_xlim(1920, 2026); ax.set_ylim(0, 82)
ax.set_xticks([1927, 1950, 1975, 2000, 2023])
ax.set_ylabel("Oran (%)", fontsize=11)
ax.grid(True, color=CIZGI, lw=0.6); ax.set_axisbelow(True)
for s_ in ("top", "right"): ax.spines[s_].set_visible(False)
ax.legend(handles=[plt.Line2D([], [], color=r, marker="o", lw=2, label=a) for a, _, _, r in seriler],
          frameon=False, fontsize=11, loc="upper right")
kaydet(fig, __file__)
