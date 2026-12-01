import sys; sys.path.insert(0, "tools")
from cizim import *

# 100 g sudaki çözünürlük (g) – sıcaklık. Yaklaşık ders kitabı değerleri.
T = [0, 20, 40, 60, 80, 100]
kno3 = [13.3, 31.6, 63.9, 110, 169, 246]
nacl = [35.7, 36.0, 36.6, 37.3, 38.4, 39.2]
fig, ax = sekil(6.0, 4.2)
ax.plot(T, kno3, color=KIRMIZI, lw=2.6, marker="o", ms=5)
ax.plot(T, nacl, color=MAVI, lw=2.6, marker="o", ms=5)
ax.set_xlim(0, 105); ax.set_ylim(0, 260)
for s in ("top", "right"): ax.spines[s].set_visible(False)
ax.set_xticks(T); ax.set_yticks([0, 50, 100, 150, 200, 250])
ax.grid(True, color=CIZGI, lw=0.6, alpha=0.7); ax.set_axisbelow(True)
ax.set_xlabel("Sıcaklık (°C)"); ax.set_ylabel("Çözünürlük (g / 100 g su)", fontsize=11.5)
ax.text(66, 175, "$\\mathrm{KNO_3}$: sıcaklıkla\nhızla artar", color=KIRMIZI, fontsize=11, ha="right", linespacing=1.1)
ax.text(100, 50, "NaCl: neredeyse sabit", color=MAVI, fontsize=11, ha="right", va="bottom")
kaydet(fig, __file__)
