import sys; sys.path.insert(0, "tools")
from cizim import *

# Alıştırma soru 10: K, L, M olaylarında kopan etkileşimlerin enerjisi (kJ/mol), ölçekli
ad = ["K", "L", "M"]; deger = [6, 25, 430]
fig, ax = sekil(6, 2.8)
y = np.arange(3)[::-1]
ax.barh(y, deger, height=0.55, color=MAVI_ACIK, edgecolor=MAVI, lw=1.4)
for yi, d in zip(y, deger): ax.text(d + 8, yi, f"{d}", va="center", fontsize=13, color=YAZI)
ax.set_yticks(y); ax.set_yticklabels([f"{a} olayı" for a in ad], fontsize=13, color=YAZI)
ax.set_xlim(0, 500); ax.set_xticks(range(0, 501, 100))
ax.set_xlabel("Kopan etkileşimin enerjisi (kJ/mol)", fontsize=12)
for s in ("top", "right"): ax.spines[s].set_visible(False)
ax.grid(axis="x", color=CIZGI, lw=0.6); ax.set_axisbelow(True)
kaydet(fig, __file__)
