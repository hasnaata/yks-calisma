import sys; sys.path.insert(0, "tools")
from cizim import *

# Soru 8: X ve Y sıvılarının deniz seviyesinde ısıtılması (biri saf su, öteki tuzlu su). Şematik.
fig, ax = sekil(5.8, 3.9)
ax.plot([0, 4, 10], [20, 100, 100], color=MAVI, lw=2.6)
ax.plot([0, 5, 10], [20, 104, 113], color=KIRMIZI, lw=2.6, ls="--")
ax.text(10.15, 100, "X", fontsize=14, fontweight="bold", color=MAVI, va="center")
ax.text(10.15, 113, "Y", fontsize=14, fontweight="bold", color=KIRMIZI, va="center")
ax.axhline(100, color=CIZGI, lw=0.8, ls=":")
ax.set_xlim(0, 10.8); ax.set_ylim(0, 130)
for s in ("top", "right"): ax.spines[s].set_visible(False)
ax.set_xticks([]); ax.set_yticks([20, 100]); ax.set_yticklabels(["20", "100"])
ax.set_ylabel("Sıcaklık (°C)"); ax.set_xlabel("Zaman")
kaydet(fig, __file__)
