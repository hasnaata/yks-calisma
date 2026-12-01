import sys; sys.path.insert(0, "tools")
from cizim import *

# Soy gazların normal kaynama noktası – elektron sayısı (1 atm). Veriler: He −268,9; Ne −246,0; Ar −185,8; Kr −153,4; Xe −108,1 °C
ad = ["He", "Ne", "Ar", "Kr", "Xe"]
e = [2, 10, 18, 36, 54]
kn = [-268.9, -246.0, -185.8, -153.4, -108.1]
fig, ax = sekil(6, 4.2)
for s in ("top", "right"): ax.spines[s].set_visible(False)
ax.plot(e, kn, color=MAVI, marker="o", markersize=8, zorder=3)
for x, y, a in zip(e, kn, ad):
    ax.text(x + 1.2, y - 12, f"{a}  {str(round(y)).replace('-', '−')} °C", fontsize=12, color=YAZI, va="top")
ax.set_xlim(0, 64); ax.set_ylim(-290, -80)
ax.set_xticks(e)
ax.set_yticks([-275, -250, -225, -200, -175, -150, -125, -100])
ax.set_yticklabels([str(t).replace("-", "−") for t in [-275, -250, -225, -200, -175, -150, -125, -100]])
ax.grid(True, color=CIZGI, linewidth=0.6, alpha=0.7); ax.set_axisbelow(True)
ax.set_xlabel("Atomdaki elektron sayısı")
ax.set_ylabel("Kaynama noktası (°C)")
kaydet(fig, __file__)
