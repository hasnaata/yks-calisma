import sys; sys.path.insert(0, "tools")
from cizim import *

# Deniz seviyesinde saf su ve tuzlu suyun ısıtılması (üst) ve soğutulması (alt). Şematik.
fig, ax = sekil(6.2, 4.6)
t1 = 4
ax.plot([0, t1, 10], [25, 100, 100], color=MAVI, lw=2.6, label="saf su")
ax.plot([0, t1, 10], [25, 0, 0], color=MAVI, lw=2.6)
ax.plot([0, 5.0, 10], [25, 106, 116], color=KIRMIZI, lw=2.6, ls="--", label="tuzlu su")
ax.plot([0, 5.0, 10], [25, -6, -16], color=KIRMIZI, lw=2.6, ls="--")
ax.axhline(100, color=CIZGI, lw=0.8, ls=":"); ax.axhline(0, color=CIZGI, lw=0.8, ls=":")
ax.set_xlim(0, 10.5); ax.set_ylim(-35, 140)
for s in ("top", "right"): ax.spines[s].set_visible(False)
ax.set_xticks([]); ax.set_yticks([0, 25, 100]); ax.set_yticklabels(["0", "25", "100"])
ax.set_ylabel("Sıcaklık (°C)"); ax.set_xlabel("Zaman")
ax.text(7.2, 92, "saf su kaynar: sabit 100 °C", fontsize=10.5, color=MAVI, ha="center", va="top")
ax.text(7.2, 124, "tuzlu su kaynarken ısınmaya devam eder", fontsize=10.5, color=KIRMIZI, ha="center")
ax.text(7.2, 8, "saf su donar: sabit 0 °C", fontsize=10.5, color=MAVI, ha="center", va="bottom")
ax.text(7.2, -27, "tuzlu su 0 °C altında donar", fontsize=10.5, color=KIRMIZI, ha="center")
ax.text(1.0, 75, "ısıtma", fontsize=11, color=SOLUK, rotation=0)
ax.text(1.0, -18, "soğutma", fontsize=11, color=SOLUK)
ax.legend(loc="upper left", bbox_to_anchor=(0, -0.08), ncol=2, frameon=False, fontsize=11)
kaydet(fig, __file__)
