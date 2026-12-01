import sys; sys.path.insert(0, "tools")
from cizim import *
fig, ax = sekil(6.2, 2.6)
ax.barh(1, 800, height=0.5, color=CIZGI, edgecolor=SOLUK)
ax.text(400, 1, "Verilen elektrik enerjisi: 800 J", ha="center", va="center", fontsize=12)
ax.barh(0, 560, height=0.5, color=MAVI_ACIK, edgecolor=MAVI)
ax.barh(0, 200, left=560, height=0.5, color=KIRMIZI_ACIK, edgecolor=KIRMIZI)
ax.barh(0, 40, left=760, height=0.5, color=SARI_ACIK, edgecolor=SARI)
ax.text(280, 0, "Mekanik iş: 560 J", ha="center", va="center", fontsize=12, color=MAVI)
ax.text(660, 0, "Isı: 200 J", ha="center", va="center", fontsize=12, color=KIRMIZI)
ax.annotate("Ses: 40 J", xy=(780, -0.25), xytext=(780, -0.75), ha="center", va="center", fontsize=12, color=SARI,
            arrowprops=dict(arrowstyle="-", color=SARI, lw=1.2))
ax.set_xlim(0, 820); ax.set_ylim(-1.0, 1.4); ax.axis("off")
kaydet(fig, __file__)
