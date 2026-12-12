import sys; sys.path.insert(0, "tools")
from cizim import *

# Kuru havadaki gazların hacimce oranı (%): azot 78,08; oksijen 20,95; argon ve diğerleri 0,97.
oran = [78.08, 20.95, 0.97]
fig, ax = sekil(6, 3.4)
dilimler, _ = ax.pie(oran, colors=[MAVI_ACIK, YESIL_ACIK, SARI_ACIK], startangle=90, counterclock=False,
                     wedgeprops=dict(edgecolor="white", linewidth=2))
for d, r in zip(dilimler, [MAVI, YESIL, SARI]): d.set_edgecolor(r); d.set_linewidth(1.4)
ax.text(-0.15, -0.35, "Azot\n%78,08", ha="center", va="center", fontsize=14, color=MAVI, weight="bold")
ax.text(-0.42, 0.45, "Oksijen\n%20,95", ha="center", va="center", fontsize=12, color=YESIL, weight="bold")
ax.annotate("Argon ve diğer\ngazlar %0,97", xy=(-0.03, 1.0), xytext=(0.45, 1.25),
            ha="left", va="center", fontsize=12, color=SARI,
            arrowprops=dict(arrowstyle="-", color=SARI, lw=1))
ax.set_aspect("equal"); ax.set_xlim(-1.15, 2.0); ax.set_ylim(-1.1, 1.5)
kaydet(fig, __file__)
